---
id: q-system-or-fine-tune
question: When is building a system around a model better than fine-tuning the model itself?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on: []
asked_by:
  - {source: v-F8NKVhkZZWI, at: 180}
search_terms: [compound ai systems vs fine-tuning, fine-tuning vs rag and tools, when to fine-tune an llm]
visibility: public
---

# When is building a system around a model better than fine-tuning the model itself?

A team can improve results by retraining a model on its own data, or by wrapping a stock model with tools, answer checkers and search. Builders weigh which is faster, cheaper and easier to change later.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 23rd of 34** (score 8): 4 separate speakers answer it.
- **Answered here by** 4 speakers: [[sp-fernando-rejon-barrera]], [[sp-jeff-huber]], [[sp-richard-sutton]], [[sp-yann-lecun]].
- **On the web:** not researched yet. Run `/research-questions q-system-or-fine-tune`.

## Answers

### Agrees

- [[v-72Xj8k5WQX4-13]] LLMs can only be made safe through fine-tuning, which can always be jailbroken, whereas a system built to optimize guardrail objectives cannot be jailbroken. (sp-yann-lecun)

### Adds nuance

- [[v-21EYKqUsPfg-33]] Deep learning generalizes badly: training on something new often catastrophically interferes with what the network already knew. (sp-richard-sutton)
- [[v-72Xj8k5WQX4-28]] A constraint or task cost in a learned representation space can be added by training a tiny projection head on top, which needs only a few samples. (sp-yann-lecun)
- [[v-RvkbPPZbPgc-04]] Following the bitter lesson, builders should give agents good tools and guidance and let them work it out, since context engineering itself will be absorbed into the models. (sp-jeff-huber)
- [[v-RvkbPPZbPgc-06]] Chroma's small open search sub-agent, Context One, returns documents for a big reasoning model and was 10x faster, 25x cheaper and as good or better at search than frontier models. (sp-jeff-huber)
- [[v-kIvjiH8yJoU-14]] Beyond helping people look past the numbers, pairwise Elo judging can serve as an automatic signal for evolving and improving deep research agents. (sp-fernando-rejon-barrera)

## Depended on by

_Nothing depends on this yet._
<!-- catalog:generated:end -->
