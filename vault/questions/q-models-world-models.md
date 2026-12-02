---
id: q-models-world-models
question: Do language models build an inner model of the world, and do they need one?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on: []
asked_by:
  - {source: v-aI7XknJJC5Q, at: 3227}
search_terms: [do llms have world models, llm world model debate, language models understanding vs pattern matching]
visibility: public
---

# Do language models build an inner model of the world, and do they need one?

Some researchers say models already hold a working picture of how the world behaves; others point to their basic mistakes as signs they only match patterns. The answer bears on what bigger models can and cannot fix.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 22nd of 31** (score 4): 1 separate speaker answers it; contested: 9 agree, 1 disagree.
- **Answered here by** 1 speaker: [[sp-yann-lecun]].
- **On the web:** not researched yet. Run `/research-questions q-models-world-models`.

**Concepts:** [[c-language-model|language models]] (term)

## Answers

### Agrees

- [[v-72Xj8k5WQX4-04]] The speaker holds that intelligence requires grounding in the physical world, against philosophers and language researchers who think text alone can suffice. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-09]] Reaching human-level intelligence by scaling LLMs, adding synthetic data or post-training tricks such as reinforcement learning is impossible, in the speaker's view. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-10]] An LLM's training text is about 10^14 bytes, some 400,000 years of reading, roughly what a four-year-old takes in through vision, so training only on text will not yield humanlike intelligence. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-11]] A stronger design than fixed forward passes searches at inference time for an action sequence whose outcome, predicted by an internal world model, best meets a task objective; it needs a world model. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-20]] Learned world models are needed to control complex systems, such as chemical plants, patients or robots interacting with the real world, whose dynamics cannot be written down as a few equations. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-22]] A world model trained on DINO image features can drive a planner that reaches goal configurations in a simulated environment with complex dynamics in under 25 steps. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-23]] V-JEPA's internal prediction error jumps when it is shown physically impossible events, such as a thrown ball vanishing, showing a self-supervised system picked up some common sense. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-24]] A small head trained on V-JEPA representations estimates depth from one image very well, suggesting filling in masked video in representation space teaches a system that the world is three-dimensional. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-27]] LLMs are helpless on high-dimensional, continuous, noisy problems such as robotics and industrial process control, so physical AI needs approaches other than LLMs or generative models. (sp-yann-lecun)

### Disagrees

- [[v-72Xj8k5WQX4-16]] Video generators need only output one plausible clip rather than represent every possible future, and the evidence suggests they do not actually understand the world. (sp-yann-lecun)

### Adds nuance

- [[v-72Xj8k5WQX4-01]] Today's machine learning falls far short of humans and animals, who pick up new tasks from a handful of trials, handle unseen tasks zero-shot and have physical common sense. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-02]] Per Moravec's paradox, language is easy compared with the messy, continuous, high-dimensional, noisy data of the real world, which current AI techniques handle poorly. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-03]] Teenagers learn to drive in hours, yet millions of hours of human driving data have not let imitation-trained cars reach level 5; consumer cars sit at level 2 or 3 and robotaxis are heavily engineered. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-05]] Intelligence is neither a store of declarative knowledge, which is mainly what makes LLMs useful, nor a set of skills, since any one task can be cracked with enough resources. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-07]] Learning machines can already work out that the world is three-dimensional just by passively watching videos, much as infants infer depth from parallax. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-08]] Violation-of-expectation tests, used by psychologists on infants, can also check whether a machine learning system has acquired common sense about the physical world. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-12]] A planner that optimizes guardrail objectives alongside the task objective at every step can be intrinsically safe, which an LLM is not. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-15]] Predicting missing pieces works for text because the vocabulary is finite, but predicting video at the pixel level fails since countless futures are plausible, so the learned representations are poor. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-17]] A joint embedding predictive architecture predicts in representation space instead of reconstructing every detail, letting it discard unpredictable information and make more abstract predictions. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-18]] The best self-supervised image and video representation systems all use joint embedding; none relies on reconstructing the input. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-19]] World models should work in an abstract space, not act as simulators, digital twins or generative video systems; video generators labelled world models are not world models. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-21]] Action-conditioned world models trained with SIGReg on a single GPU already plan simple simulated robot tasks decently, though the method still needs scaling up. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-25]] Researchers, especially in academia, should drop generative models and LLM work in favor of joint embedding architectures and energy-based models if they care about intelligence. (sp-yann-lecun)

## Depended on by

_Nothing depends on this yet._
<!-- catalog:generated:end -->
