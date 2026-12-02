---
id: q-why-models-make-things-up
question: Why do language models make things up, and can it be fixed?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on: []
asked_by:
  - {source: v-aI7XknJJC5Q, at: 901}
search_terms: [why do llms hallucinate, can ai hallucinations be fixed, llm hallucination rate]
visibility: public
---

# Why do language models make things up, and can it be fixed?

Models sometimes invent facts or sources and present them as true. People ask whether this is built into how the models work or something more training and better tools will remove.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 31st of 31** (score 0): 9 claims, none from a named speaker yet.
- **Answered here by** nobody yet: no claim in our sources answers it.
- **On the web:** not researched yet. Run `/research-questions q-why-models-make-things-up`.

**Concepts:** [[c-language-model|language models]] (term)

## Answers

### Agrees

- [[v-lcl0eYM0w_w-01]] Models confidently invent answers instead of admitting they are unsure because the way they are trained and evaluated rewards guessing over expressing uncertainty. (unattributed)
- [[v-lcl0eYM0w_w-02]] Incomplete training data is another source of false outputs: a cancer-detection model never shown healthy tissue may label healthy tissue as cancerous. (unattributed)
- [[v-lcl0eYM0w_w-03]] Hallucinations are especially dangerous because they are usually plausible, and every major chatbot, including ChatGPT, Grok, Gemini and DeepSeek, produces them. (unattributed)
- [[v-lcl0eYM0w_w-04]] When a fabricated claim sits among several correct ones, users tend to trust it too, so AI output should not yet be trusted without checking; a chatbot even invented a whole TV scene. (unattributed)
- [[v-lcl0eYM0w_w-05]] OpenAI's paper argues hallucinations persist partly because evaluations score only exact accuracy, so, like a multiple-choice test, a wild guess beats leaving the answer blank. (unattributed)
- [[v-lcl0eYM0w_w-07]] The proposed fix is to penalize confident errors more than abstaining and give partial credit for honest uncertainty, applied to the main benchmarks rather than a few add-on uncertainty tests. (unattributed)
- [[v-lcl0eYM0w_w-08]] Pretraining removes spelling and punctuation errors because those follow consistent patterns, but arbitrary rare facts such as a person's birthday cannot be inferred from patterns, so factual errors remain. (unattributed)

### Adds nuance

- [[v-lcl0eYM0w_w-09]] Accuracy can never reach 100% because some questions are unanswerable regardless of model size or reasoning, yet hallucination is avoidable since models can abstain when uncertain. (unattributed)
- [[v-lcl0eYM0w_w-10]] Reducing hallucinations needs layered safeguards: diverse high-quality data, a clearly bounded model purpose and response constraints, with human experts still required to validate outputs. (unattributed)

## Depended on by

_Nothing depends on this yet._
<!-- catalog:generated:end -->
