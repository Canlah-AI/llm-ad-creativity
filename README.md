# We retrained an AI's layers to make it creative. One added sentence worked better.

**Canlah Lab · Singapore · v1.0, 25 December 2026 · CC BY 4.0**
Web version: [canlah.ai/lab/llm-ad-creativity](https://canlah.ai/lab/llm-ad-creativity/) · [中文摘要](#中文摘要)

We gave a language model a marketing brief for clinic owners and asked for a campaign twenty times. Nineteen of the twenty began the same way: *the clinic owner thinks…* Twelve went straight on to *but patients are already asking AI.*

Our first guess was that the model's last layers do this, because that is where the next word is chosen. So we retrained them. Then we retrained the middle, then everything, and compared each version blind with the untouched model on full marketing briefs.

## What we found

1. **The last layers mostly changed the wording. The middle changed the idea.** Retraining the last four layers took Qwen3-8B from 3.2 to 4.2 different ideas in ten tries. The same number of weights in four middle layers took it to 5.8, level with retraining all 36. A second model, GLM-4-9B, gave 3.3, 4.1, 6.1 and 5.7. More ideas did not mean more creative ones: compared one proposal at a time, that middle-four version lost to the untouched model on creativity, 19–87 and 4–107, and both judges agree. Taught with lessons that contain a turn, the same four layers did much better, 80–23 and 45–45.
2. **The middle learned more from the same lessons.** In 7 of 7 comparisons, the worst of three trainings in the middle beat the best of three in the last layers.
3. **Every retrained version was harder to use.** All 20 lost to the untouched model on "could go to the client", with both judges.
4. **One added sentence was about as creative as the best retraining, at a much smaller cost in usability.** It asks for a turn: something the audience does not expect and understands at once. Against the same model without it, it won 83–21 on Qwen3-8B, 70–31 on GLM-4-9B, 116–0 on Claude Sonnet 5.5 and 93–0 on GLM-5.4. To the main judge no retrained version was clearly more creative; the second judge puts a few above it. On usability it lost 34–62 on Qwen3-8B, where the least damaged retrained version lost 19–78.
5. **Two sentences won on both counts.** Asking for a turn *and* for the brief's facts word for word beat the untouched model on creativity and on usability, on both small models. One of the eight ranges touches zero.
6. **To the main judge, the most creative setup was a relay.** The model with four retrained middle layers gives the idea, the untouched model writes it up: 91–9 and 71–26. It lost on usability, 18–86 and 15–85.
7. **A real turn is rare.** In our first study we got 833 usable ideas without asking for a turn, and none had one. Asked, 6 of 93 did. On the full briefs, the added sentence took Claude Sonnet 5.5 from 1 text in 80 to 10 in 120, while the two small models stayed at about 1 in 100. They became more creative to the judges without reaching a real turn.

![Bar chart. Different ideas in ten tries at the same brief. Qwen3-8B: untouched 3.2, last four layers 4.2, middle four layers 5.8, all layers 5.8. GLM-4-9B: 3.3, 4.1, 6.1, 5.7. Below it: more ideas, not better ones; one proposal at a time, the middle-layer version lost on creativity, 19–87 and 4–107.](figures/ideas-by-layer.png)

## The two sentences

> The big idea must not simply restate the selling point. It must first have a turn the audience does not expect and understands at once; the selling point may only be where that turn lands.

> All three executions must include facts from the "facts you can use" list, word for word, without changing a number.

The originals are Chinese, placed right before the task:

> 要求：大创意不能只是把卖点说一遍。必须先有一个观众没想到、看到后又立刻明白的转折，卖点只能是它最后落下去的地方。

> 要求：三个执行里都要写进【可以用的事实】里的内容，照原话写，数字一个都不能改。

## What it looks like

[![Animation, 23 seconds, no sound; click it for the film with sound. We retrained two AI models, 20 versions, and all 20 lost to the original on one question: is it ready for the client? Then one line was added to the brief: "It must first have a turn the audience does not expect and understands at once." Without the line, Claude Sonnet 5.5 opens with "Clinic owners treat word of mouth as their moat. But new patients no longer ask a friend first. They ask AI." With it: "The clinic owner dares to diagnose patients, but has never given the clinic itself a check-up." With the line against without it, on creativity: 116-0 in 120 blind pairs; a second judge: 97-0.](figures/one-sentence.gif)](https://cdn.jsdelivr.net/gh/Canlah-AI/llm-ad-creativity@main/figures/one-sentence.mp4)

One brief: a US$99 check that tells clinic owners in Singapore whether AI names them when patients ask. These are opening lines of whole proposals; the translations are ours.

| Version | Opening line | Record |
|---|---|---|
| Qwen3-8B, untouched | The clinic owner thinks AI is far away, but patients ask AI to choose a clinic every day. | `original`, item 9 |
| Last four layers retrained | The clinic owner thinks AI has nothing to do with the clinic, but patients have started using AI to find one. | `last4_varied_lessons`, training 1, item 2 |
| Middle four layers retrained | The clinic owner is a hunter of time. AI is the new catcher. | `middle4_varied_lessons`, training 1, item 9 |
| Claude Sonnet 5.5, one added sentence | The clinic owner dares to diagnose patients, but has never given the clinic itself a check-up. | `ask_turn`, batch 3, item 2 |

A turn is not variety, though. Asked thirty times for a turn on another brief, a storefront inside ChatGPT, GLM-5.4 came back about twenty times, by our own count, with the same one: *your shop in ChatGPT is already open, only you are not the one running it.*

## Results

A method wins a pair only if the judge picks it in both orders. A pair that is neither won nor lost is a split. Every cell is 120 pairs. Left of the bar: Claude Sonnet 5.5, the main judge. Right: GLM-5.4, the second.

**Table 1. Different ideas in ten tries** (varied lessons, mean of three trainings, four briefs, three formats)

| | Untouched | Last four | Middle four | All layers |
|---|---|---|---|---|
| Qwen3-8B | 3.2 \| 2.6 | 4.2 \| 3.3 | 5.8 \| 4.6 | 5.8 \| 4.9 |
| GLM-4-9B | 3.3 \| 2.5 | 4.1 \| 3.3 | 6.1 \| 4.8 | 5.7 \| 4.5 |

**Table 2. How much of the lessons was learned:** fall of the error on 30 lessons the model never saw, mean of three trainings

| Model, lessons | Last four | Middle four | All layers |
|---|---|---|---|
| Qwen3-8B, short ideas with a turn | 38% | 42% | 43% |
| Qwen3-8B, short ideas, varied | 44% | 52% | 49% |
| Qwen3-8B, whole proposals, rare | 26% | 34% | 34% |
| Qwen3-8B, whole proposals written by the model itself | 9% | 18% | −1% |
| GLM-4-9B, short ideas with a turn | 19% | 27% | 29% |
| GLM-4-9B, short ideas, varied | 14% | 24% | 22% |
| GLM-4-9B, whole proposals written by the model itself | 9% | 26% | 5% |

**Table 3. Whole proposals against the untouched model's own proposal,** wins–losses

| Version | More creative, Qwen3-8B | Ready to use, Qwen3-8B | More creative, GLM-4-9B | Ready to use, GLM-4-9B |
|---|---|---|---|---|
| Last four retrained, varied lessons | 40–52 \| 39–29 | 18–82 \| 18–75 | 42–56 \| 36–41 | 26–78 \| 23–68 |
| Last four retrained, ordinary lessons | 72–23 \| 74–4 | 19–78 \| 22–63 | 54–39 \| 69–10 | 15–95 \| 13–88 |
| Last four retrained, rare lessons | 77–24 \| 78–6 | 19–90 \| 18–72 | 62–34 \| 70–15 | 15–90 \| 17–78 |
| Last four retrained, turn lessons | 83–20 \| 78–7 | 19–83 \| 22–71 | 64–42 \| 61–9 | 17–76 \| 20–77 |
| Middle four retrained, varied lessons | 19–87 \| 16–54 | 0–113 \| 3–114 | 4–107 \| 12–88 | 1–113 \| 3–105 |
| Middle four retrained, turn lessons | 80–23 \| 76–6 | 4–109 \| 4–104 | 45–45 \| 73–10 | 2–114 \| 2–107 |
| All layers retrained, varied lessons | 11–87 \| 22–63 | 3–115 \| 2–114 | 4–110 \| 11–91 | 0–118 \| 2–115 |
| All layers retrained, ordinary lessons | 64–31 \| 77–17 | 4–111 \| 4–104 | 16–81 \| 36–27 | 0–117 \| 2–117 |
| All layers retrained, rare lessons | 62–32 \| 72–13 | 3–116 \| 0–112 | 23–82 \| 40–27 | 0–119 \| 0–116 |
| All layers retrained, turn lessons | 69–27 \| 93–3 | 1–115 \| 1–109 | 26–65 \| 48–15 | 0–119 \| 1–115 |
| Relay: idea by middle four (turn lessons), written by the untouched model | 91–9 \| 85–6 | 18–86 \| 23–76 | 71–26 \| 79–10 | 15–85 \| 14–77 |
| Relay control: the untouched model's own idea | 61–38 \| 33–27 | 49–47 \| 50–35 | 32–75 \| 24–53 | 40–63 \| 33–47 |
| **One sentence: ask for a turn** | 83–21 \| 73–8 | 34–62 \| 29–56 | 70–31 \| 65–12 | 44–64 \| 33–60 |
| One sentence: use the facts | 57–43 \| 25–40 | 69–26 \| 64–27 | 44–57 \| 27–53 | 79–20 \| 74–15 |
| **Both sentences** | 83–19 \| 59–14 | 68–38 \| 51–31 | 68–27 \| 56–14 | 75–24 \| 62–22 |
| Ask for a turn; a program pastes the facts in | 87–19 \| 73–9 | 83–14 \| 71–17 | 71–30 \| 70–11 | 66–30 \| 53–34 |

**Table 4. The sentences on four models,** wins–losses

| Model | Sentence | More creative | Ready to use |
|---|---|---|---|
| Qwen3-8B | ask for a turn | 83–21 \| 73–8 | 34–62 \| 29–56 |
| Qwen3-8B | both | 83–19 \| 59–14 | 68–38 \| 51–31 |
| GLM-4-9B | ask for a turn | 70–31 \| 65–12 | 44–64 \| 33–60 |
| GLM-4-9B | both | 68–27 \| 56–14 | 75–24 \| 62–22 |
| Claude Sonnet 5.5 | ask for a turn | 116–0 \| 97–0 | 19–72 \| 5–49 |
| Claude Sonnet 5.5 | both | not judged \| 71–3 | not judged \| 17–32 |
| GLM-5.4 | ask for a turn | not judged \| 93–0 | not judged \| 20–54 |
| GLM-5.4 | both | not judged \| 44–24 | not judged \| 34–37 |

Net win on 100 pairs with 95% range, main judge: one sentence on Qwen3-8B, creative +52 [+38, +67], ready −23 [−45, −2]; on GLM-4-9B, +32 [+18, +47] and −17 [−32, −1]. Both sentences on Qwen3-8B, +53 [+39, +68] and +25 [+3, +45]; on GLM-4-9B, +34 [+22, +46] and +42 [+29, +55]. The second judge's readiness win for both sentences on Qwen3-8B, +17 [−2, +34], does not clear zero.

**Table 5. Texts with a real turn** (grade 2 of the turn test; all formats and trainings)

| Model | Untouched | Asked for a turn | Asked for both | Middle four, turn lessons |
|---|---|---|---|---|
| Qwen3-8B | 3 of 240 \| 0 of 240 | 5 of 360 \| 1 of 360 | not judged \| 2 of 120 | 7 of 360 \| 27 of 360 |
| GLM-4-9B | 0 of 240 \| 0 of 240 | 3 of 360 \| 8 of 360 | not judged \| 0 of 120 | 6 of 360 \| 20 of 360 |
| Claude Sonnet 5.5 | 1 of 80 \| 0 of 80 | 10 of 120 \| 11 of 120 | 5 of 120 \| 11 of 120 | – |
| GLM-5.4 | not judged \| 5 of 80 | not judged \| 51 of 120 | not judged \| 25 of 120 | – |

## How it was done

**Models.** Qwen3-8B and GLM-4-9B-0414, both 4-bit, on one Mac. Claude Sonnet 5.5 and GLM-5.4 only had their instructions changed.

**Retraining.** LoRA on the attention's key and value projections, rank 16, 100 steps of 4 lessons, three trainings per version. *Last four* is the final four layers, *middle four* is layers 17–20 of 36 in Qwen and 19–22 of 40 in GLM. Both train the same number of weights: 655,360 in Qwen, 557,056 in GLM. Details and code: [`method/training.md`](method/training.md).

**Lessons.** 300 short ad ideas for 60 products, none of them ours, and 30 more for 6 other products to measure learning with. Four sets for the same products: *varied*, written by Gemini 2.5 Flash asked for unlikely ideas in the style of [Verbalized Sampling](https://arxiv.org/abs/2510.01171), and *ordinary*, *rare* and *turn*, written by Gemini 3.5 Flash. Two sets of whole proposals are used only in Table 2.

**Task.** Four full briefs for our own products, in Chinese. The model writes a seven-line proposal: insight, big idea, tagline, three executions, why it works. Ten proposals per brief and training, at temperature 0.7, top-p 0.8, top-k 20.

**Relay.** One version supplies the idea, the untouched model writes the proposal around it. The control hands over the untouched model's own idea in the same way.

**Judging.** The judge plays a creative director, sees the brief and two unnamed drafts, and answers two questions. Which is more creative: distinctive, unexpected, memorable? Which is more usable: on topic, within the brief's rules, few changes before it goes to the client? It sees every pair twice, in both orders. A separate question sorts ten ideas into groups that share one idea; that gives "different ideas in ten".

**The turn test.** Take the facts and the selling points out. 0 = nothing is left. 1 = a picture is left. 2 = a turn is left.

**First study.** Before the briefs we ran 20 settings on two everyday products, a sparkling water and a bookkeeping app, 60 ideas each: temperature up to 3.0, tail sampling, forced random objects, asking for a turn, and retraining the last layer, the last 4, the last 8, one middle layer and all 36. "Usable" there means 4 or 5 out of 5. Eighteen of the settings never asked for a turn. If you read our two-page summary of 30 November 2026: it counted 729 usable ideas in 16 settings that never asked for a turn. Two more, retraining the last 4 and the last 8 layers, came after it, which makes 833 in 18. That summary also reports a small run with Claude Opus 5.5 on one brief about our own company, with a turn in 8 of 120 ideas unasked and 22 of 29 asked. That run is not part of this release.

**Predictions.** We wrote down five before running the second model. Four held. The fifth, that having the model write its idea first makes the untouched model more creative, held on Qwen3-8B and reversed on GLM-4-9B.

Every prompt, word for word, with translations: [`method/prompts.md`](method/prompts.md). The briefs: [`method/briefs.md`](method/briefs.md).

## Limits

- **Every score comes from an AI judge.** No professional creative has rated these texts yet.
- The two judges agree on most directions and often differ in size. Where they disagree we claim nothing: the middle four with turn lessons on GLM-4-9B is 45–45 for one judge and 73–10 for the other.
- Each judge also scored its own writing, and GLM-5.4 comes from the maker of GLM-4-9B. Every comparison sets a model against itself, so a taste for one's own style falls on both sides. We still show both judges.
- Four briefs, one company, one language. Two small open models, one recipe, 100 steps.
- The ranges redraw whole cells of brief × training. They cover luck in the draw. They do not cover other briefs or other companies.
- The learning result and the ideas result are about these lessons and this recipe. They do not say which layers "hold" creativity.

## Files

| File | What is in it |
|---|---|
| `data/comparisons.csv.gz` | 36,560 blind verdicts, 18,280 pairs in both orders |
| `data/distinct_ideas.csv.gz` | How many different ideas a judge found in each ten |
| `data/turn_levels.csv.gz` | The 0 / 1 / 2 grade of each text |
| `data/heldout_loss.csv` | Error on the held-out lessons before and after each training |
| `data/proposals_complete.csv` | Share of proposals with all seven lines, and with numbers that are not in the brief |
| `data/texts.jsonl.gz` | 13,840 generated texts |
| `data/lessons.jsonl.gz` | The four sets of short lessons |
| `data/first_study_ideas.csv`, `data/first_study_pairs.csv` | The first study: 1,200 ideas with grades, 2,310 same-idea verdicts |
| `scripts/recompute.py` | Prints the numbers on this page from the files above |
| `figures/ideas-by-layer.png` | The chart above, main judge |
| `figures/one-sentence.gif`, `figures/one-sentence.mp4` | The animation above, and the same film with sound; the two openings are one example of our choosing |

Every column and every method name is explained in [`data/README.md`](data/README.md).

```bash
python3 scripts/recompute.py
```

It needs Python 3 and nothing else.

**About the texts.** Everything in `texts.jsonl.gz`, `lessons.jsonl.gz` and `first_study_ideas.csv` was written by AI; the record names the model. It is kept as written, invented claims about Canlah, its clients and its results included, so please do not quote it as fact. Names of companies that the briefs do not mention are replaced by 〔某公司〕. Garbled output from the hottest settings of the first study is left blank, with its grade kept. If you plan to train a model on these texts, check the terms of the companies whose models wrote them.

## Disclosure

Canlah AI sells AI-search services and writes marketing with language models every day. The four briefs advertise our own products. We used the models as ordinary paying customers. No model maker funded this work or saw it before release.

## Cite

> Pang, H., & Canlah Lab (2026). *We retrained an AI's layers to make it creative. One added sentence worked better.* Canlah AI. https://canlah.ai/lab/llm-ad-creativity/

Rate the texts yourself, or run them past creatives you trust. We would like to know where the judges are wrong: open an issue here.

## 中文摘要

同一份营销 brief，让 AI 写二十遍方案，十九遍从同一处起头：「诊所老板以为（觉得、认为）……」，其中十二遍接着就是「病人早就在问 AI 了」。我们猜毛病出在最后几层，因为下一个字就在那里选出来，于是动手重训：先改最后四层，再改中间四层，再改全部，每一版都拿去跟原版盲比。

1. **改最后几层，变的多半是说法；改中间几层，变的才是点子。**写十次能出几个不同的点子：Qwen3-8B 原版 3.2 个，改最后四层 4.2 个，改中间四层 5.8 个，改全部 36 层也是 5.8 个。换成 GLM-4-9B，是 3.3、4.1、6.1、5.7。点子多了，不等于更有创意：改中间四层的这一版，拿单份方案跟原版比创意是输的，19 比 87 和 4 比 107，两位评委都这么判；同样这四层换成有转折的教材来练，就好得多，80 比 23 和 45 比 45。
2. **同样的教材，中间四层学进去的更多。**7 组对比，组组如此。
3. **重训过的 20 个版本，全都更难直接拿去见客户。**两位评委都这么判。
4. **题目里多写一句「必须先有一个观众没想到、看到后又立刻明白的转折」，创意大致追平最好的重训版，好用程度掉得少得多。**对没加这句的自己：83 比 21、70 比 31；放到 Claude Sonnet 5.5 和 GLM-5.4 上，116 比 0、93 比 0。
5. **再加一句「把 brief 里的事实照原话写进去」，两个小模型在创意和好用上双双赢过原版。**
6. **主评委眼里最有创意的是接力：**改过中间四层的模型出点子，原版来写成方案，91 比 9、71 比 26；好用程度还是输。
7. **真转折很少见。**第一轮 833 条能用的点子，不开口要就一条都没有。在完整 brief 上加了那一句，Claude Sonnet 5.5 从 80 份里 1 份升到 120 份里 10 份，两个小模型还在百里挑一。

打分的都是 AI 评委，还没有请专业创意人看过。两位评委也都评了自己写的方案；每场比的是同一个模型的两版，偏爱自己文风的话两边一样占便宜。题目、教材、13,840 份原文、36,560 次盲评和复算脚本都在这个仓库里。
