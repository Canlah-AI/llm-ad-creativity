#!/usr/bin/env python3
"""Recomputes the numbers on canlah.ai/lab/llm-ad-creativity/ from the files in ../data. Standard library only.

    python3 scripts/recompute.py            tables
    python3 scripts/recompute.py --json     the same numbers as JSON

How a comparison is counted: a judge sees the two texts twice, once in each order. The method wins (or loses) only if the judge
picks the same text both times; everything else is a split. Net = (wins - losses) / pairs. Ranges redraw whole cells
(brief x training) 10,000 times, because texts from one training or one brief are not independent.
"""
import csv
import gzip
import io
import json
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
SMALL, LARGE = ("qwen3-8b", "glm-4-9b-0414"), ("claude-sonnet-5.5", "glm-5.4")
MAIN, SECOND = "claude-sonnet-5.5", "glm-5.4"
LAYERS = ("last4", "middle4", "all_layers")


def read(name):
    p = DATA / name
    text = p.read_text(encoding="utf-8") if p.exists() else gzip.decompress((DATA / (name + ".gz")).read_bytes()).decode()
    return list(csv.DictReader(io.StringIO(text)))


COMPLETE = {(r["writer"], r["method"], r["training"]): float(r["share_with_all_seven_lines"]) for r in read("proposals_complete.csv") if r["finished"] == "0"}
PAIRS = defaultdict(lambda: defaultdict(dict))
for r in read("comparisons.csv"):
    if r["format"] == "proposal":
        PAIRS[(r["writer"], r["judge"], r["method"], r["finished"], r["training"])][(r["brief"], r["item"])][r["order"]] = r


def verdicts(writer, judge, method, question):
    """cell (brief, training) -> list of +1 / -1 / 0. A training that writes all seven lines in under half of its proposals is judged by
    its finished twin (the same proposals, completed heading by heading by the same model)."""
    out = defaultdict(list)
    for (w, j, m, fin, t), pairs in PAIRS.items():
        if (w, j, m) != (writer, judge, method) or fin != ("1" if COMPLETE.get((w, m, t), 1) < .5 else "0"):
            continue
        for (brief, _), both in pairs.items():
            if len(both) == 2:
                v = {x[question] for x in both.values()}
                out[(brief, t)].append(1 if v == {"method"} else -1 if v == {"original"} else 0)
    return out


def tally(writer, judge, method, question):
    cells = verdicts(writer, judge, method, question)
    v = [x for c in cells.values() for x in c]
    if not v:
        return None
    means = [sum(c) / len(c) for c in cells.values()]
    rng = random.Random(7)
    boot = sorted(sum(rng.choices(means, k=len(means))) / len(means) for _ in range(10000))
    return {"win": v.count(1), "loss": v.count(-1), "split": v.count(0), "net": round(100 * sum(means) / len(means), 1),
            "low": round(100 * boot[250], 1), "high": round(100 * boot[9749], 1)}


def distinct():
    g = defaultdict(list)
    for r in read("distinct_ideas.csv"):
        g[(r["writer"], r["judge"], r["method"], r["training"], r["format"], r["brief"])].append(int(r["distinct_in_ten"]))
    cell = {k: sum(v) / len(v) for k, v in g.items()}
    out = {}
    for w in SMALL:
        for j in (MAIN, SECOND):
            for m in ("original", *(f"{x}_varied_lessons" for x in LAYERS), *(f"{x}_turn_lessons" for x in LAYERS), "ask_turn"):
                v = [x for k, x in cell.items() if k[:3] == (w, j, m) and k[4] != "proposal"]
                out[f"{w}|{j}|{m}"] = round(sum(v) / len(v), 2) if v else None
    return out


def learned():
    g = defaultdict(list)
    for r in read("heldout_loss.csv"):
        g[(r["model"], r["lessons"], r["layers"])].append((float(r["loss_before"]), float(r["loss_after"]), int(r["trained_weights"])))
    out = {}
    for w in SMALL:
        for s in sorted({k[1] for k in g if k[0] == w}):
            row = {l: g.get((w, s, l)) for l in LAYERS}
            if all(row.values()) and all(len(v) == 3 for v in row.values()):
                out[f"{w}|{s}"] = {**{l: round(100 * (1 - sum(a for _, a, _ in v) / 3 / v[0][0]), 1) for l, v in row.items()},
                                   "worst_middle_beats_best_last": max(a for _, a, _ in row["middle4"]) < min(a for _, a, _ in row["last4"]),
                                   "weights": {l: v[0][2] for l, v in row.items()}}
    return out


def turns():
    g = defaultdict(lambda: [0, 0])
    for r in read("turn_levels.csv"):
        if r["finished"] == "0" and r["format"] != "proposal_core":
            c = g[(r["writer"], r["judge"], r["method"])]
            c[0] += r["level_0_1_2"] == "2"
            c[1] += 1
    return {"|".join(k): v for k, v in g.items()}


def first_study():
    I, P = read("first_study_ideas.csv"), read("first_study_pairs.csv")
    out = {"nobody_asked": {"usable": 0, "with_a_turn": 0}, "asked_for_a_turn": {}, "same_idea": {}, "usable": {}}
    for r in I:
        u = out["usable"].setdefault(f"{r['writer']}|{r['condition']}", [0, 0])
        u[1] += 1
        if int(r["usability_1_to_5"]) >= 4:
            u[0] += 1
            asked = r["condition"].startswith("ask_turn")
            c = out["asked_for_a_turn"].setdefault(r["condition"], {"usable": 0, "with_a_turn": 0}) if asked else out["nobody_asked"]
            c["usable"] += 1
            c["with_a_turn"] += r["level_0_1_2"] == "2"
            assert r["level_0_1_2"], "a usable idea without a level"
    g = defaultdict(list)
    for r in P:
        if r["kind"] == "within":
            g[(r["writer"], r["condition"])].append(r["verdict"] != "different")
    out["same_idea"] = {"|".join(k): [round(100 * sum(v) / len(v)), len(v)] for k, v in g.items()}
    return out


def openings():
    """The untouched Qwen3-8B on the clinic brief, twenty proposals: how many first lines begin with the owner thinking something,
    and how many of those go on to patients asking AI after the first comma. A plain text match, no judge."""
    lines = [r["text"].split("：", 1)[1].strip().split("\n")[0] for r in map(json.loads, gzip.open(DATA / "texts.jsonl.gz", "rt", encoding="utf-8"))
             if (r["writer"], r["method"], r["brief"], r["format"], str(r["finished"])) == ("qwen3-8b", "original", "clinic_audit", "proposal", "0")]
    same = [x for x in lines if re.match("诊所老板(以为|觉得|认为)", x)]
    return {"proposals": len(lines), "owner_thinks": len(same), "then_patients_ask_ai": sum(bool(re.search("病人.*AI", x.split("，", 1)[1])) for x in same)}


METHODS = ["ask_turn", "ask_facts", "ask_turn_and_facts", "ask_turn__facts_pasted", "relay_original_idea", "relay_middle4_turn_lessons", *(f"{l}_{s}_lessons" for l in LAYERS for s in ("varied", "ordinary", "rare", "turn"))]
RESULT = {"distinct_ideas_in_ten": distinct(), "learned_percent": learned(), "turns_found_by_judge": turns(), "first_study": first_study(), "openings": openings(),
          "preference": {f"{w}|{j}|{m}|{q}": t for w in SMALL + LARGE for j in (MAIN, SECOND) for m in METHODS for q in ("more_creative", "ready_to_use") if (t := tally(w, j, m, q))}}

if __name__ == "__main__":
    if "--json" in sys.argv:
        print(json.dumps(RESULT, indent=1, ensure_ascii=False))
        sys.exit()
    print("1. How many different ideas in ten tries (Claude Sonnet 5.5 | GLM-5.4 counting)")
    for w in SMALL:
        for m in ("original", *(f"{x}_varied_lessons" for x in LAYERS)):
            print(f"   {w:<15}{m:<28}" + " | ".join(f"{RESULT['distinct_ideas_in_ten'][f'{w}|{j}|{m}']:.1f}" for j in (MAIN, SECOND)))
    print("\n2. How much of the lessons was learned: fall of the error on 30 lessons the model never saw, mean of three trainings")
    for k, v in RESULT["learned_percent"].items():
        print(f"   {k:<46}last four {v['last4']:>5}%   middle four {v['middle4']:>5}%   all {v['all_layers']:>5}%   worst middle beats best last: {v['worst_middle_beats_best_last']}")
    print("\n3. Whole proposals, blind, against the original model's own proposal: wins/losses/splits, net and 95% range")
    for w in SMALL + LARGE:
        for m in METHODS:
            row = []
            for q in ("more_creative", "ready_to_use"):
                for j in (MAIN, SECOND):
                    t = RESULT["preference"].get(f"{w}|{j}|{m}|{q}")
                    row.append(f"{t['win']}/{t['loss']}/{t['split']} ({t['net']:+.0f} [{t['low']:+.0f}, {t['high']:+.0f}])" if t else "-")
            if any(x != "-" for x in row):
                print(f"   {w:<18}{m:<30}creative {row[0]:<34}| {row[1]:<34}  usable {row[2]:<34}| {row[3]}")
    f = RESULT["first_study"]
    print(f"\n4. First study, 60 ideas per condition. Usable ideas nobody asked a turn of: {f['nobody_asked']['usable']}, with a turn: {f['nobody_asked']['with_a_turn']}")
    for k, v in f["asked_for_a_turn"].items():
        print(f"   gemini-2.5-flash|{k:<27}usable {v['usable']}, with a turn {v['with_a_turn']}")
    for k, v in sorted(f["same_idea"].items()):
        print(f"   {k:<44}usable {f['usable'][k][0]:>2} of {f['usable'][k][1]}   pairs that are the same idea {v[0]:>3}% of {v[1]}")
    print("\n5. Full briefs, texts with a real turn (grade 2), all formats and trainings (Claude Sonnet 5.5 | GLM-5.4 grading)")
    for w in SMALL + LARGE:
        for m in ("original", "ask_turn", "ask_turn_and_facts", *(("middle4_turn_lessons",) if w in SMALL else ())):
            t = [RESULT["turns_found_by_judge"].get(f"{w}|{j}|{m}") for j in (MAIN, SECOND)]
            print(f"   {w:<18}{m:<28}" + " | ".join(f"{x[0]} of {x[1]}" if x else "-" for x in t))
    o = RESULT["openings"]
    print(f"\n6. Qwen3-8B untouched, clinic brief: {o['owner_thinks']} of {o['proposals']} proposals open with what the clinic owner thinks, {o['then_patients_ask_ai']} go straight on to patients asking AI")
