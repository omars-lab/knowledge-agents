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

- **Rank 59th of 59** (score 4): 2 separate speakers answer it.
- **Answered here by** 2 speakers: [[sp-loubna-ben-allal]], [[sp-marah-abdin]].
- **On the web:** not researched yet. Run `/research-questions q-model-made-training-data`.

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

### Adds nuance

- [[v-AjmdDy7Rzx0-05]] Telltale ChatGPT phrases such as 'delve' rose sharply in Common Crawl snapshots after ChatGPT's release, a proxy suggesting the web holds growing amounts of model-written text. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-07]] Model-collapse studies used small models retrained iteratively on their own outputs, where decline is expected, unlike distilling a large model's knowledge into a smaller one. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-08]] Microsoft's small models trained on LLM-written textbooks beat much larger models, but doubts about contamination persisted because the training data was never released. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-09]] Diversity is the key to good synthetic data: repeating one prompt yields near-identical outputs even with higher temperature, so prompts are seeded with varied web page extracts to scale to millions of samples. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-10]] The target audience of generated textbooks matters: college-level ones helped on MMLU while middle-school ones helped on benchmarks like OpenBookQA. (sp-loubna-ben-allal)
- [[v-KhYifX22yhE-01]] At this lab synthetic data is treated as a complement to human-written data rather than a replacement for it, at least for now. (sp-marah-abdin)

## Depended on by

_Nothing depends on this yet._
<!-- catalog:generated:end -->
