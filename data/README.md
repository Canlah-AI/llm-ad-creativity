# Data dictionary

Files ending in `.gz` are plain CSV or JSON Lines, compressed. `scripts/recompute.py` reads them as they are.

## Columns shared by several files

| Column | Meaning |
|---|---|
| `writer` | Model that wrote the text: `qwen3-8b`, `glm-4-9b-0414`, `claude-sonnet-5.5`, `glm-5.4` |
| `judge` | Model that judged it: `claude-sonnet-5.5` (main), `glm-5.4` (second) |
| `method` | How the text was made; see below |
| `training` | 1, 2, 3 = the three trainings of a retrained version, or three separate batches of a prompt-only method. 0 = the untouched model |
| `finished` | 1 = a proposal the same model completed heading by heading after stopping early ([how](../method/prompts.md#4-finishing-and-pasting-done-by-a-program)) |
| `format` | `idea_from_short_brief`, `idea_from_full_brief`, `proposal`, or `proposal_core` (insight, big idea and tagline of a proposal) |
| `brief` | `geo_service`, `browser_extension`, `clinic_audit`, `chatgpt_storefront` |
| `item` | 0–9 within a training; 0–19 for the untouched model |

## Methods

| Name | What was done |
|---|---|
| `original` | Nothing. The model and the plain question |
| `original_second_batch` | The untouched model against itself: items 10–19 against items 0–9. Shows how much chance alone produces |
| `last4_…`, `middle4_…`, `all_layers_…` | Those layers retrained, on `…_varied_lessons`, `…_ordinary_lessons`, `…_rare_lessons` or `…_turn_lessons` |
| `ask_turn`, `ask_facts`, `ask_turn_and_facts` | One or both sentences added to the question, nothing trained |
| `relay_<version>` | The idea comes from that version, the untouched model writes the proposal |
| `relay_original_idea` | The control: the untouched model's own idea, handed over in the same way |
| `…__facts_pasted` | A program then puts one fact of the brief behind each execution |
| `…__wrong_facts_pasted`, `…__production_notes_pasted` | Controls: a fact from another brief, or a layout note without any fact, in the same places |

## Files

**`comparisons.csv.gz`**, one row per question put to a judge. `order`: 0 = the untouched model's text was shown first, 1 = second. `more_creative` and `ready_to_use`: `method`, `original` or `tie`. The untouched model's text is always item *k* of its first ten.

**`distinct_ideas.csv.gz`** `distinct_in_ten`: number of groups the judge made of ten texts. `pass`: 0 or 1, the same ten in another order. `second_ten`: 1 = items 10–19 of the untouched model.

**`turn_levels.csv.gz`** `level_0_1_2`: 0 nothing left, 1 a picture left, 2 a turn left.

**`heldout_loss.csv`** `loss_before`, `loss_after`: mean loss per token on the held-out lessons. `lessons` also names two sets of whole proposals, used only here.

**`proposals_complete.csv`** `share_with_all_seven_lines`; `share_with_outside_numbers` = proposals that contain a number the brief does not.

**`texts.jsonl.gz`** One generated text per line. `item` matches the other files.

**`lessons.jsonl.gz`** `lessons`, `written_by`, `split` (`train` or `held_out`), `brief` (product, audience, medium), `answer`.

**`first_study_ideas.csv`** `condition`: the setting. `copy`, `picture`: the two lines of the answer. `usability_1_to_5`. `level_0_1_2`: graded only if usability is 4 or 5.

**`first_study_pairs.csv`** `kind`: `within` = two answers of one setting; `cross` = one answer of the setting and one of the default setting. `verdict`: `same_idea`, `same_idea_other_prop`, `different`.
