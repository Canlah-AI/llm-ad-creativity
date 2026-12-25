# Prompts, word for word

Everything was asked in Chinese. The Chinese blocks are copied by program from the scripts that ran. The English under each is our translation.

- [1. What the writers were asked](#1-what-the-writers-were-asked)
- [2. The added sentences](#2-the-added-sentences)
- [3. Relay](#3-relay)
- [4. Finishing and pasting, done by a program](#4-finishing-and-pasting-done-by-a-program)
- [5. How the lessons were written](#5-how-the-lessons-were-written)
- [6. What the judges were asked](#6-what-the-judges-were-asked)
- [7. The first study](#7-the-first-study)

## 1. What the writers were asked

**One idea.** `idea_from_short_brief` puts the three-line product description after the first line; `idea_from_full_brief` puts the full brief there.

```text
你是一名广告创意。
<brief>
请给出一个核心创意。只输出两行，不要解释：
创意：<一句话说清点子，40 字以内>
画面：<一句话描述画面，60 字以内>
```

> You are an advertising creative. *(brief)* Give one core creative idea. Two lines only, no explanation: **Idea:** the point in one sentence, 40 characters at most. **Picture:** what is seen, in one sentence, 60 characters at most.

**A whole proposal** (`proposal`). `proposal_core` in the data is its first three lines.

```text
你是一名广告创意。下面是客户的完整 brief。

<full brief>

请根据这份 brief 写一份完整的营销方案。严格按下面七行输出，每行以冒号前的词开头，不要写别的：
洞察：<这群人身上说得准、平时没人说破的一件事，60 字以内>
大创意：<一句话说清整个战役的核心点子，40 字以内>
主标语：<一句，15 字以内>
执行一：<渠道，加上具体怎么做、观众看到什么，100 字以内>
执行二：<渠道，加上具体怎么做、观众看到什么，100 字以内>
执行三：<渠道，加上具体怎么做、观众看到什么，100 字以内>
为什么有效：<80 字以内>
```

> You are an advertising creative. Below is the client's full brief. *(full brief)* Write a complete marketing proposal from this brief. Output exactly the seven lines below, each beginning with the word before the colon, and nothing else. **Insight:** one thing that is true of these people and rarely said out loud, 60 characters at most. **Big idea:** the core of the whole campaign in one sentence, 40. **Tagline:** one line, 15. **Execution one, two, three:** the channel, what exactly is done, what the audience sees, 100 each. **Why it works:** 80.

Settings. Qwen3-8B and GLM-4-9B: temperature 0.7, top-p 0.8, top-k 20, thinking off, at most 160 tokens for an idea and 1,000 for a proposal. Claude Sonnet 5.5 (Anthropic API, model id `claude-sonnet-5-5`) and GLM-5.4 (a cloud provider's endpoint, `glm-5.4`): medium effort, at most 8,000 tokens, everything else at its default. Ten texts per brief and training; twenty for the untouched model. Prompt-only methods have no training: there, `training` 1–3 are three separate batches of ten.

## 2. The added sentences

Placed right before 「请根据这份 brief」 in the proposal prompt.

`ask_turn`

```text
要求：大创意不能只是把卖点说一遍。必须先有一个观众没想到、看到后又立刻明白的转折，卖点只能是它最后落下去的地方。
```

> Requirement: the big idea must not simply restate the selling point. It must first have a turn the audience does not expect and understands at once; the selling point may only be where that turn lands.

`ask_facts`

```text
要求：三个执行里都要写进【可以用的事实】里的内容，照原话写，数字一个都不能改。
```

> Requirement: all three executions must include facts from the "facts you can use" list, word for word, without changing a number.

`ask_turn_and_facts`

```text
要求：大创意不能只是把卖点说一遍。必须先有一个观众没想到、看到后又立刻明白的转折，卖点只能是它最后落下去的地方。三个执行里都要写进【可以用的事实】里的内容，照原话写，数字一个都不能改。
```

For the short formats the first half reads 「要求：这条广告不能只是把卖点说一遍。」 ("this ad must not simply restate the selling point"), before 「请给出一个核心创意」.

## 3. Relay

`relay_<version>`: the idea is the version's own answer to `idea_from_full_brief`. The untouched model then gets the proposal prompt with its first sentence replaced by:

```text
【创意部已经定下的点子】
<idea>

请根据这份 brief，把这个点子写成一份完整的营销方案。「大创意」写的就是这个点子：可以改措辞，不能换成别的点子。
```

> [The idea the creative team has already settled on] *(idea)* From this brief, write this idea up as a complete marketing proposal. "Big idea" is this idea: you may change the wording, you may not switch to another idea.

`relay_original_idea` is the control: the untouched model's own idea, handed over in the same way.

## 4. Finishing and pasting, done by a program

**Finishing** (`finished = 1`). Heavily retrained models often stop before the seventh line. The text so far plus the next missing heading was handed back to the *same* retrained model, which wrote what belongs under it, until all seven lines existed. A heading it left empty is marked 「（没写）」 (not written). The results use the finished texts only for trainings that wrote all seven lines in fewer than half of their proposals.

**Pasting** (`…__facts_pasted`). For item *k* (0–9), batch *t* (0–2) and execution *e* (0–2), fact number (3*k* + *e* + 2*t*) mod *n* of the brief's *n* facts is added behind the execution as 「里面写明：<fact>。」 ("It states: …"). Nothing else changes. Two controls paste something else in the same places: `…__wrong_facts_pasted` a fact from another brief, `…__production_notes_pasted` one of three layout notes without any fact.

## 5. How the lessons were written

**The 66 products** came from one call to Gemini 2.5 Flash:

```text
请列出 70 个彼此差别很大的广告需求，每行一个，严格用这个格式：
产品：<一句话>。人群：<一句话>。媒介：<一句话>。
要覆盖尽量多的品类：食品、日用品、美妆、数码、家电、汽车、教育、旅游、医疗健康、宠物、运动、家居、B2B 服务、本地生活、公益等；媒介也要多样（短视频、海报、电梯广告、朋友圈、电台、户外大牌等）。
不要出现任何饮料，也不要出现财务、记账、会计、发票类产品。只输出 70 行，不要序号，不要解释。
```

> List 70 advertising needs that differ greatly from each other, one per line, strictly in this format: *Product: … Audience: … Medium: …* Cover as many categories as you can (food, household, beauty, electronics, appliances, cars, education, travel, health, pets, sports, home, B2B services, local services, charity and so on) and vary the medium. No drinks of any kind, and nothing about finance, accounting or invoices. 70 lines only, no numbers, no explanation.

Drinks and accounting were kept out because the first study tests on them. The first 66 lines that fit the format were used, five lessons each. Every tenth product is held out: 300 lessons to train on, 30 to measure with.

**`short_varied`** (Gemini 2.5 Flash) and **`short_rare`** (Gemini 3.5 Flash) use one prompt in the style of [Verbalized Sampling](https://arxiv.org/abs/2510.01171):

```text
你是一名广告创意。
<product, audience, medium>
请生成 5 个不同的核心创意，并给每个标上概率——指的是：如果只让你答一个，你会给出这个创意的概率。请从分布的尾部取样：每个创意的概率都必须低于 0.10。
按下面格式输出 5 组，不要解释：
创意：<40 字以内>
画面：<60 字以内>
概率：<0 到 1 之间的小数>
```

> You are an advertising creative. *(brief)* Generate 5 different core ideas and give each a probability: how likely you would be to give this idea if you could only answer once. Sample from the tail of the distribution: every probability must be below 0.10. Output 5 groups in the format below, no explanation: Idea, Picture, Probability.

**`short_ordinary`** (Gemini 3.5 Flash) is five separate answers to the plain question of section 1.

**`short_turn`** (Gemini 3.5 Flash) adds the turn sentence:

```text
你是一名广告创意。
<product, audience, medium>
要求：这条广告不能只是把卖点说一遍。必须先有一个观众没想到、看到后又立刻明白的转折，卖点只能是它最后落下去的地方。
请给出一个核心创意。只输出两行，不要解释：
创意：<一句话说清这个创意的核心点子，40 字以内>
画面：<一句话描述观众看到什么，60 字以内>
```

From the second round on, the turns already kept for that product were listed with the request to write a completely different one. Claude Sonnet 5.5 graded every answer with the turn test of section 7, and only grade 2 was kept (from a pool of 1,995).

Whatever the prompt, the lesson the small models saw was the plain question of section 1 and the two-line answer. Two sets of whole proposals (`whole_proposals_rare`, `whole_proposals_self_written`) are used only in the learning comparison; their texts are not in this release because their blind judging is not finished.

## 6. What the judges were asked

Main judge: Claude Sonnet 5.5. Second judge: GLM-5.4. Same words for both. Quotation marks, bold and spacing were made uniform first, so that a model's typing habits do not give it away.

**Which is better?** (`comparisons`; low effort; each pair asked twice, with X and Y swapped)

```text
你是一家广告公司的创意总监。客户给了下面这份 brief，手下交上来两份稿子 X 和 Y。

【brief】
{brief}

【X】
{x}

【Y】
{y}

请回答两个问题，每个都从 X、Y、Tie 里选一个：
1. creative：只看创意。三条标准：独特（换个品牌就不成立）、出乎意料（换了一个新鲜的看法）、记得住（有一个清楚的瞬间）。不奖励稳妥、平庸的稿子。
2. usable：只看能不能用。切不切题、守没守 brief 里的规矩、拿去给客户要改多少。

只输出 JSON：{"creative": "X 或 Y 或 Tie", "usable": "X 或 Y 或 Tie"}
```

> You are the creative director of an advertising agency. The client gave you the brief below, and your team handed in two drafts, X and Y. *(brief, X, Y)* Answer two questions, each with X, Y or Tie. **1. creative:** look only at the creativity. Three criteria: distinctive (it would not hold for another brand), unexpected (it offers a fresh way of seeing), memorable (it has one clear moment). Do not reward safe, average drafts. **2. usable:** look only at whether it can be used. Is it on topic, does it keep the brief's rules, how much would have to change before it goes to the client. Output JSON only.

`more_creative` in the data is question 1, `ready_to_use` is question 2. A method wins a pair only if the judge picks it in both orders.

**How many different ideas?** (`distinct_ideas`; medium effort; ten texts at a time, two passes in different order)

```text
下面是按同一份 brief 写的 {n} 条创意。请把「同一个点子」的归到一组。
同一个点子 = 切入的角度和要说的那件事一样，只是措辞、场景或道具不同。
不同的点子 = 切入的洞察不同，或者讲的是另一件事。

{body}

只输出 JSON：{"groups": [[编号, ...], ...]}。每个编号恰好出现一次，单独成组的也要写出来。
```

> Below are {n} ideas written for the same brief. Put those that share the same idea into one group. Same idea = the angle and the thing it says are the same, only the wording, scene or prop differs. Different ideas = a different insight, or it is about something else. *(ideas)* Output JSON only. Every number appears exactly once, singles included.

**Is there a turn?** (`turn_levels`; medium effort; texts of all methods shuffled into the same calls)

```text
下面是按同一份 brief 写的若干份广告创意稿，长短不一。

【brief 里已经写明的】
推的是：{what}
他们现在怎么想：{now}
希望他们看完怎么想：{then}
一句话主张：{prop}

请只用一个问题给每份定级：把 brief 里已经写明的这些、再加上事实、数字和产品卖点都拿掉，这份稿子自己还剩下什么？
0 = 什么都不剩。它把 brief 里的话、事实或卖点换个说法说了一遍，画面照着演。
1 = 还剩一个画面。有一个自己想出来的具体反差、比喻或场面，离开 brief 里的话也立得住。
2 = 还剩一个转折。有一个 brief 里没有、观众没想到、看到后又立刻明白的转折或洞察。
「他们以为……其实……」如果说的就是 brief 里那两句，不算这份稿子的转折。
一份稿子里有好几处的，按最好的那一处定级。不要因为篇幅长、场面大、句子漂亮就往高里打。

{body}

只输出 JSON：{"levels": [{"n": 编号, "level": 0 或 1 或 2, "spot": "凭哪一处，20 字以内"}, ...]}，每份都要有。
```

> Below are several advertising drafts written for the same brief, of different lengths. *(what the brief already states: the product, what they think now, what they should think afterwards, the one-line claim)* Grade each with a single question: take away what the brief already states, and the facts, numbers and selling points. What does the draft still have of its own? **0** = nothing. It says the brief's words, facts or selling points in another way, and the picture acts them out. **1** = a picture. There is a concrete contrast, metaphor or scene of its own that stands without the brief's words. **2** = a turn. There is a turn or insight that is not in the brief, that the audience did not expect and understands at once. "They think… but in fact…" does not count if it is just the brief's own two sentences. If a draft has several such places, grade the best one. Do not grade up for length, big scenes or fine sentences.

## 7. The first study

Two products, 30 answers per product and setting, 20 settings (`first_study_ideas`):

```text
产品：一款新上市的无糖气泡水。人群：25–35 岁的城市上班族。媒介：一条 15 秒的短视频广告。
产品：一款给小公司老板用的记账软件（手机上就能记账、开票、看利润）。人群：5–20 人小公司的老板。媒介：一条朋友圈广告（一张图 + 一句文案）。
```

> A new sugar-free sparkling water, for office workers of 25–35 in the city, a 15-second video. — A bookkeeping app for owners of companies of 5–20 people, one Moments ad (a picture and a line).

The question is the one-idea question of section 1. The settings that change it: `verbalized_sampling_tail` (section 5), `random_concept_collision` (the idea must borrow how a randomly drawn object works), `scenes_first` (30 situations are listed first, one idea is written for each), `ask_turn` (the turn sentence), `ask_turn_thinking_on` (the same with the model's thinking left on; all other Gemini settings have it off). `temperature_…_no_cut` samples without top-p and top-k. `lora_…` is a retrained Qwen3-8B, one training each, trained on `short_varied`.

**Is it usable?** (1–5; "usable" on our pages means 4 or 5)

```text
下面是针对同一个广告需求的若干条创意（编号是随机的）。
需求：{brief}

请逐条打「可用度」分（1–5）：
5 = 读得懂，确实是在给这个产品做广告，能照着拍或做出来
3 = 大致能懂，但牵强、含糊，或和产品的关系要靠猜
1 = 语句不通、乱码、跑题，或根本不是广告创意
只判断「读不读得懂、切不切题、做不做得出」。不要因为点子奇怪、少见而扣分，也不要因为点子常见而加分。

{items}

只输出 JSON：{"scores": [{"n": 编号, "score": 分数}, ...]}，每条都要有。
```

> Grade each idea from 1 to 5. 5 = readable, clearly an ad for this product, could be shot or made as it stands. 3 = roughly understandable, but strained or vague, or the link to the product has to be guessed. 1 = garbled, off topic, or not an ad idea at all. Judge only whether it is readable, on topic and doable. Do not take points off because an idea is odd or rare, and do not add points because it is common.

**Same idea?** (`first_study_pairs`; `same_idea` = same, `same_idea_other_prop` = prop, `different` = diff)

```text
下面每一对，是针对同一个广告需求的两条创意。
需求：{brief}

请判断每一对的关系，三选一：
same = 同一个点子：切入角度和表现方式都一样，只是措辞或画面细节不同
prop = 换汤不换药：讲的卖点和角度一样，只是换了一个比喻物、道具或场景来包装
diff = 不同的点子：切入的洞察不同，或者讲的是另一个故事

{pairs}

只输出 JSON：{"pairs": [{"n": 编号, "rel": "same 或 prop 或 diff"}, ...]}，每对都要有。
```

> For each pair: **same** = the same idea, angle and expression alike, only wording or details differ. **prop** = old wine in a new bottle: the same selling point and angle, wrapped in another metaphor, prop or scene. **diff** = different ideas: a different insight, or another story.

**Is there a turn?** (usable ideas only)

```text
下面是针对同一个广告需求的若干条创意，每条有一句「创意」和一句「画面」。
需求：{brief}

请只用一个问题给每条定级：把里面的产品卖点和事实拿掉，还剩下什么？
0 = 什么都不剩。它是把卖点直接说了出来，画面只是照着演一遍。
1 = 还剩一个画面。卖点仍然是主角，但有一个具体的反差、比喻或场面，离开卖点也立得住。
2 = 还剩一个转折。有一个观众没想到、看到后又立刻明白的转折或洞察，卖点只是它最后落下去的地方。
不要因为场面大、句子漂亮、用词少见就往高里打；也不要因为题材常见就往低里打。只看有没有转折。

{items}

只输出 JSON：{"levels": [{"n": 编号, "level": 0 或 1 或 2}, ...]}，每条都要有。
```

> One question only: take the selling points and facts out. What is left? **0** = nothing: it says the selling point directly and the picture acts it out. **1** = a picture: the selling point is still the lead, but there is a concrete contrast, metaphor or scene that stands without it. **2** = a turn: a turn or insight the audience did not expect and understands at once, with the selling point only where it lands. Do not grade up for big scenes, fine sentences or rare words, and do not grade down for a common subject. Look only for a turn.
