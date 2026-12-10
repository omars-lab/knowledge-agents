---
id: q-model-made-training-data
question: Can models keep improving on data made by other models, or do they still need people to write it?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-scaling-continues, reason: the kind of data used matters because more data has been one of the main drivers of better models}
asked_by:
  - {source: v-loXZk5uYWLE, at: 5488}
  - {source: v--RXD4bTuFTo, at: 1218}
search_terms: [synthetic data model collapse, synthetic data llm training, expert human data ai training]
visibility: public
---

# Can models keep improving on data made by other models, or do they still need people to write it?

Labs train on data written by paid experts and, more and more, on data produced by other models. People ask whether model-made data keeps helping or slowly makes models worse, and whether expert human data still drives progress.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 56th of 59** (score 12): 3 separate speakers answer it; answered by a source from the last 90 days of the catalog; discussed in 20 web links (YouTube 11, Hacker News 9); discussed on the web in the year before it was researched.
- **Answered here by** 3 speakers: [[sp-joel-niklaus]], [[sp-loubna-ben-allal]], [[sp-marah-abdin]].
- **On the web** (checked 2026-12-09): 20 relevant links: Hacker News 9, arXiv 0, YouTube 11. First seen Mar 2024, last seen Feb 2026.
- **Where it comes up most:** Hacker News (9), YouTube (2), TrainEarnAi (2), Mutual Information (1).
- **What the links do:** 3 ask it, 13 discuss it, 4 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-AjmdDy7Rzx0-01]] Synthetic data started in post-training, where strong LLMs replaced human annotators for instruction data, and then spread to evaluation through LLMs acting as judges. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-02]] Generating pretraining data gives more control than filtering the web, because you can prompt a model to write what the ideal web pages would look like. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-03]] An LLM can now be built on an entirely synthetic pipeline: a 1B model pretrained on 150 billion fully synthetic tokens, then synthetic SFT and DPO, then judged by an LLM-based benchmark. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-04]] Model collapse need not happen if synthetic data is used and curated carefully, and it is popular because strong models make it far cheaper and faster than human annotation. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-06]] Models trained on newer Common Crawl snapshots, which likely contain more synthetic text, scored better on aggregate benchmarks than those trained on older ones, so web synthetic data has not made models worse. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-11]] A roughly 30-billion-token open synthetic textbook dataset trained models that beat ones trained on the FineWeb web corpus throughout training, reproducing Microsoft's result publicly. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-12]] Rephrasing web text into styles like Wikipedia passages or Q&A can use a small model, since restyling a page needs no broad knowledge, unlike writing new textbooks without grounding. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-13]] Rewriting web pages works better than training on the raw pages, and rewriting high-quality pages into several question formats lets the same information be reused without duplicate-data harm. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-14]] Fine-tuning Mistral 7B on Microsoft's synthetic AgentInstruct data beat Mistral's own instruct model, with diversity ensured by seeding generations on source code and raw documents. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-15]] Seeding generation with personas from a million-persona set keeps synthetic instruction data diverse, and a synthetic SFT set fine-tuned into Mistral 7B beat Mistral's instruct model, notably on maths and instruction following. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-16]] Synthetic data need not come from one model: routing prompts to several teacher models and keeping the reward model's top completion yields higher-quality, more diverse multilingual data. (sp-loubna-ben-allal)
- [[v-KhYifX22yhE-02]] Organic text hides much of what could teach a model; synthetic data pulls out implicit reasoning, planning and structure and presents it more usefully. (sp-marah-abdin)
- [[v-KhYifX22yhE-03]] Synthetic data made up 13% of the pre-training mix for their smaller open model, and their synthetic corpus has grown to about six trillion tokens. (sp-marah-abdin)
- [[v-KhYifX22yhE-04]] Favoring a small set of high-quality data worked at small scale, but larger training budgets forced repetition of that data, saturating the model early; rephrased synthetic versions eased the token-uniqueness problem. (sp-marah-abdin)
- [[v-bKdc0vpezw8-01]] Recent flagship models increasingly pre-train on LLM-rewritten versions of web pages mixed back with real web text; NVIDIA produced roughly two trillion tokens this way for Nemotron-CC. (unattributed)
- [[v-bKdc0vpezw8-06]] Synthetic data suits legal benchmarks because the tasks law firms care about involve client data that cannot be published; a legal agent benchmark was built entirely from generated data for this reason. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-09]] A growing share of compute now goes into creating and curating training data rather than training itself: synthetic generation in pre-training and RL rollouts in post-training. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-11]] Training a 1.7B model on their rephrased data mixed 70% synthetic to 30% high-quality web gave about 31% better benchmark scores, or matched the best baseline 3.2 times faster. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-16]] Rephrasing lets the whole web be reused in new structures and may upcycle low-quality pages, and starting from diverse real seed documents preserves the diversity that guards against collapse. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-20]] Rephrasing low-quality web text gave only slightly worse results than rephrasing high-quality text, and using bigger generator models did not improve the low-quality case. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-23]] Earlier work found about 30% rephrased data best, but here roughly 70% synthetic, depending on the prompt, gave the best results. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-25]] With a strong real dataset mixed in, the quality of the rephrased source barely matters, so even the worst web text becomes usable and the feared data wall looks less pressing. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-26]] Rephrasing the lowest-quality web pages and mixing them with good data reached nearly DCLM-level scores, opening a far larger pool than filtered sets that keep under 1% of the crawl. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-27]] Mixing synthetic data from many good prompts was only slightly better than the single best prompt, but it could almost stand in for the high-quality real source data. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-39]] In post-training, fine-tuning a small model on reasoning traces generated by bigger models reportedly let it match Gemini 3 on olympiad-level math, distilling knowledge downward. (sp-joel-niklaus)
- [[v-cb-5al2__wA-15]] A model could generate many GAIA-like tasks by visiting random websites and files and inventing questions, and training on them is a promising way to make agents more consistent at browsing and tool use. (unattributed)

### Adds nuance

- [[v-AjmdDy7Rzx0-05]] Telltale ChatGPT phrases such as 'delve' rose sharply in Common Crawl snapshots after ChatGPT's release, a proxy suggesting the web holds growing amounts of model-written text. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-07]] Model-collapse studies used small models retrained iteratively on their own outputs, where decline is expected, unlike distilling a large model's knowledge into a smaller one. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-08]] Microsoft's small models trained on LLM-written textbooks beat much larger models, but doubts about contamination persisted because the training data was never released. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-09]] Diversity is the key to good synthetic data: repeating one prompt yields near-identical outputs even with higher temperature, so prompts are seeded with varied web page extracts to scale to millions of samples. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-10]] The target audience of generated textbooks matters: college-level ones helped on MMLU while middle-school ones helped on benchmarks like OpenBookQA. (sp-loubna-ben-allal)
- [[v-KhYifX22yhE-01]] At this lab synthetic data is treated as a complement to human-written data rather than a replacement for it, at least for now. (sp-marah-abdin)
- [[v-bKdc0vpezw8-02]] A large ablation of synthetic pre-training data found the rephrasing prompt is by far the biggest lever, while the generator model's size barely matters past about one billion parameters. (unattributed)
- [[v-bKdc0vpezw8-10]] The well-known model-collapse result came from a contrived closed loop with no human data; real pipelines start from seed documents and always mix in real data, and this project saw no degeneration. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-13]] Not all synthetic corpora help: in their comparison Cosmopedia and SYNTH did only slightly better than low-quality web data, while the filtered web set DCLM was the strongest baseline. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-14]] Data sources trade off by benchmark: real filtered web data helped common-sense tasks, while rephrased synthetic data helped knowledge and reading-comprehension tasks. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-15]] One guess for why synthetic data hurts common-sense scores: benchmarks like HellaSwag use human-written sentences, a different distribution from LLM-generated text, which throws the model off. (unattributed)
- [[v-bKdc0vpezw8-17]] Qwen produced math problems that looked better to a human, yet students trained on them scored worse, likely because Qwen's rephrasings were less diverse and too templated. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-18]] The gains appeared only when synthetic data was mixed with original high-quality web data, and restructuring prompts such as math problems or tutorials beat simply asking to rephrase. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-22]] Training on synthetic data by itself almost always did worse than synthetic data mixed with some original web data. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-24]] Prompt quality may decide whether synthetic data lifts or drags a mix: with weak prompts it may hurt and more real data is better, while good prompts pull scores up. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-31]] Standard quality classifiers are poor proxies for synthetic data: the best correlation with final benchmark scores was about 0.6, and the educational-value score showed none or even a negative link. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-32]] Diversity metrics predicted some benchmarks but not the aggregate, and combining them looked overfitted, so for now each synthetic dataset has to be trained on and evaluated to know its worth. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-36]] SmolLM's rephrasings were far more diverse than Qwen's, while Qwen followed instructions and wrote more accurate math; for early pre-training diversity mattered more than correctness. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-38]] An initial check at 100 billion training tokens kept the same ranking of recipes as the short runs, but whether it holds at a trillion tokens is unknown. (unattributed)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-09 for: "synthetic data model collapse", "synthetic data llm training", "expert human data ai training".

### Asked

- [Ask HN: Is synthetic data generation practical outside academia?](https://news.ycombinator.com/item?id=44206198) (Hacker News, Jun 2025, 5 points)
- [LLM Synthetic Conversations Unlock?](https://news.ycombinator.com/item?id=42387852) (Hacker News, Dec 2024, 1 points)
- [Ask HN: Is "Perfect" Synthetic Data the only way startups break the data moat?](https://news.ycombinator.com/item?id=46328046) (Hacker News, Dec 2025, 1 points)

### Discussed

- [‘This smells like model collapse’ | David Gerard](https://www.youtube.com/watch?v=03_BFv_7qd4) (YouTube, The Tech Report, 377,109 views)
- [What Happens When All Training Data is AI Generated?](https://www.youtube.com/watch?v=Bs_VjCqyDfU) (YouTube, Mutual Information, 52,003 views)
- [What Is AI Model Collapse? Why AI Could Forget Reality](https://www.youtube.com/watch?v=uhWFLmr7xao) (YouTube, IBM Technology, 19,325 views)
- [What is AI Model Collapse? (in about a minute)](https://www.youtube.com/watch?v=iHdMMVaMBj0) (YouTube, Eye on Tech, 14,094 views)
- [AI Model Collapse Explained By Andrej Karpathy](https://www.youtube.com/watch?v=OcjPr5Gyhs0) (YouTube, AI as is, 4,564 views)
- [Nemotron-4-340B](https://news.ycombinator.com/item?id=40682000) (Hacker News, Jun 2024, 137 points)
- [Mercor Co-Founder Explains Human Data, Experts and AI Labs (Adarsh Hiremath)](https://www.youtube.com/watch?v=5GbibtnIqyo) (YouTube, TrainEarnAi, 36 views)
- [Synthetic Data, Model Collapse & The Road to Singularity — Visual Explainer](https://www.youtube.com/watch?v=KwpJx1ZKeHo) (YouTube, Arc Genesis, 35 views)
- and 5 more in `vault/research/q-model-made-training-data.yaml`

### Answered

- [Stopping LLM Model Collapse on Synthetic Data Without Model Access: No Model Required | NeurIPS 2026](https://www.youtube.com/watch?v=MA4E-aO0j5o) (YouTube, Lewis Mitchell, 200 views)
- [Avoiding Model Collapse via Accumulating Real and Synthetic Data](https://news.ycombinator.com/item?id=41061085) (Hacker News, Jul 2024, 5 points)
- [Is Model Collapse Inevitable? Breaking the Curse with Real and Synthetic Data](https://news.ycombinator.com/item?id=39972589) (Hacker News, Apr 2024, 3 points)
- [Synthetic Data for LLM Training](https://news.ycombinator.com/item?id=39558702) (Hacker News, Mar 2024, 1 points)
<!-- catalog:generated:end -->
