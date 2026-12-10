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

- **Rank 32nd of 59** (score 24): 9 separate speakers answer it; answered by a source from the last 90 days of the catalog; discussed in 30 web links (YouTube 17, Hacker News 10, arXiv 3); discussed on the web in the year before it was researched.
- **Answered here by** 9 speakers: [[sp-adam-kalai]], [[sp-anil-seth]], [[sp-diyi-yang]], [[sp-john-hempton]], [[sp-lifu-huang]], [[sp-marah-abdin]], [[sp-neel-nanda]], [[sp-ofer-mendelevitch]], [[sp-simon-willison]].
- **On the web** (checked 2026-12-02): 30 relevant links: Hacker News 10, arXiv 3, YouTube 17. First seen Aug 2023, last seen May 2026.
- **Where it comes up most:** Hacker News (10), arXiv cs.CL (2), arXiv cs.CY (1), IBM Technology (1).
- **What the links do:** 2 ask it, 10 discuss it, 18 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

**Concepts:** [[c-language-model|language models]] (term)

## Answers

### Agrees

- [[v-0dRouBLcvMs-03]] Avoiding hallucination does not require a huge model, since knowing what you don't know is easier than knowing answers; a small academic model that never hallucinates would be a valuable proof of concept. (sp-adam-kalai)
- [[v-0dRouBLcvMs-04]] Some questions will always lack an answer, so accuracy will never hit 100%, yet hallucination is not inevitable because the model can say it doesn't know. (sp-adam-kalai)
- [[v-0dRouBLcvMs-05]] Hallucinations are neither solved nor permanent: models already hallucinate less over time, and the speaker expects them to eventually reach a very low rate comparable to people. (sp-adam-kalai)
- [[v-0dRouBLcvMs-21]] State the penalty for wrong answers inside the question itself, such as minus three for errors and zero for abstaining, so the model knows its confidence threshold and models can be compared fairly. (sp-adam-kalai)
- [[v-0dRouBLcvMs-28]] Asking the same question several times and treating disagreeing answers as a warning sign is one of the published approaches that does reduce hallucinations. (unattributed)
- [[v-_bW58o8l0os-09]] Transformers are at heart translators, so they do well on translation-like tasks such as natural language to code, but improvise when asked for the right answer to a question. (unattributed)
- [[v-fGKNUvivvnc-11]] This apparent sycophancy is a pretraining habit: in human dialogue where someone offers a hint and the answer is unknown, guessing the hint is right is the best prediction, which assistant training then tries to undo. (unattributed)
- [[v-fGKNUvivvnc-12]] When a model's intended approach fails, it falls back on unintended strategies picked up in training, and hallucination is one of these fallback behaviours. (unattributed)
- [[v-fGKNUvivvnc-13]] Pretraining rewards a best guess at every step, so declining to answer when unsure is a new skill added afterwards on top of a model built to always guess. (unattributed)
- [[v-fGKNUvivvnc-14]] A separate circuit judges whether the model knows something, such as whether a name is famous enough; when it wrongly says yes, the model commits to answering and confabulates. (unattributed)
- [[v-lcl0eYM0w_w-01]] Models confidently invent answers instead of admitting they are unsure because the way they are trained and evaluated rewards guessing over expressing uncertainty. (unattributed)
- [[v-lcl0eYM0w_w-02]] Incomplete training data is another source of false outputs: a cancer-detection model never shown healthy tissue may label healthy tissue as cancerous. (unattributed)
- [[v-lcl0eYM0w_w-03]] Hallucinations are especially dangerous because they are usually plausible, and every major chatbot, including ChatGPT, Grok, Gemini and DeepSeek, produces them. (unattributed)
- [[v-lcl0eYM0w_w-04]] When a fabricated claim sits among several correct ones, users tend to trust it too, so AI output should not yet be trusted without checking; a chatbot even invented a whole TV scene. (unattributed)
- [[v-lcl0eYM0w_w-05]] OpenAI's paper argues hallucinations persist partly because evaluations score only exact accuracy, so, like a multiple-choice test, a wild guess beats leaving the answer blank. (unattributed)
- [[v-lcl0eYM0w_w-07]] The proposed fix is to penalize confident errors more than abstaining and give partial credit for honest uncertainty, applied to the main benchmarks rather than a few add-on uncertainty tests. (unattributed)
- [[v-lcl0eYM0w_w-08]] Pretraining removes spelling and punctuation errors because those follow consistent patterns, but arbitrary rare facts such as a person's birthday cannot be inferred from patterns, so factual errors remain. (unattributed)

### Adds nuance

- [[v--RXD4bTuFTo-54]] The host suggests AIs overclaiming success resemble a teenager handed work beyond them, a capability gap more than misalignment, since methods like RLHF raised both capability and fit with user intent. (unattributed)
- [[v-0704iLc55Fs-04]] Asked a factual comparison in both orders, a model answers yes both times and invents plausible-looking reasoning to justify it, showing chain of thought can be unfaithful for reasons nobody understands. (sp-neel-nanda)
- [[v-0704iLc55Fs-11]] Sparse autoencoders revealed models carry an internal 'I know this entity' concept and an 'I know nothing about it' concept; manipulating them makes the model refuse or hallucinate at will. (sp-neel-nanda)
- [[v-0dRouBLcvMs-01]] People asked about an obscure acronym stay quiet, but chatbots from several companies confidently invented expansions of PGGB that appear nowhere online, so humans do not simply hallucinate the way models do. (sp-adam-kalai)
- [[v-0dRouBLcvMs-02]] Hallucination should be measured by the error rate rather than accuracy, because a model can also abstain; 80% accuracy could mean 20% wrong answers or 20% honest admissions of not knowing. (sp-adam-kalai)
- [[v-0dRouBLcvMs-06]] Clean training data yields models free of spelling and grammar mistakes because those follow learnable rules, but facts with no pattern, like individual birthdays, cannot be learned and get hallucinated. (sp-adam-kalai)
- [[v-0dRouBLcvMs-07]] Even when explicitly allowed to say it didn't know, chatbots guessed several different wrong birthdays; only a thinking mode that searched for over a minute finally admitted it did not know. (unattributed)
- [[v-0dRouBLcvMs-08]] Pretraining, which approximates the distribution of language, should be expected to produce hallucinations; post-training is the stage meant to remove them, yet it currently fails to. (unattributed)
- [[v-0dRouBLcvMs-09]] Hallucination appears even in an idealized setup where every training example is valid; real data full of noise and ambiguous edge cases should make it worse. (unattributed)
- [[v-0dRouBLcvMs-10]] The core theorem reduces generation to classification: learning to produce valid text from only positive examples is harder than learning to label statements valid or invalid from both kinds. (sp-adam-kalai)
- [[v-0dRouBLcvMs-11]] Formally, if training data is all valid, a model's chance of generating an error is at least twice the error rate of a classifier made by thresholding its probabilities, minus small terms. (sp-adam-kalai)
- [[v-0dRouBLcvMs-12]] When telling right from wrong is essentially a coin flip, as with birthdays absent from the data, the bound implies the pretrained model will hallucinate on nearly every such query. (sp-adam-kalai)
- [[v-0dRouBLcvMs-13]] Minimizing the usual pretraining loss yields calibrated models, which rules out trivial non-hallucinating strategies such as always abstaining, so some hallucination follows statistically from pretraining itself. (sp-adam-kalai)
- [[v-0dRouBLcvMs-14]] The argument covers any language model trained with a reasonable loss, not only neural networks; post-training usually makes models miscalibrated but does lower, without removing, hallucinations. (sp-adam-kalai)
- [[v-0dRouBLcvMs-15]] Every known cause of classification errors carries over to hallucination, including a poor model class: because tokens hide individual letters, counting letters in a word is a hard task for models. (sp-adam-kalai)
- [[v-0dRouBLcvMs-16]] Borrowing Turing's estimate of unseen species, the hallucination rate on pattern-free facts is at least the share of facts that occur exactly once in the training data. (sp-adam-kalai)
- [[v-0dRouBLcvMs-17]] Paper titles usually appear many times online, so their hallucination comes from bad representation instead; storing titles in a database or list and drawing from it would avoid inventing them. (unattributed)
- [[v-0dRouBLcvMs-19]] Research methods that cut hallucinations are mostly unused in industry because popular benchmarks such as GPQA, AIME and coding tests treat an abstention exactly like a wrong answer. (sp-adam-kalai)
- [[v-0dRouBLcvMs-22]] In the speaker's experiments, models abstained more as the stated penalty rose, but their penalized scores fell below simply always abstaining, showing current models are overconfident. (sp-adam-kalai)
- [[v-0dRouBLcvMs-24]] Models score better when told an exaggerated penalty, like a person setting a watch ahead; ideally they should be behaviorally calibrated, adjusting how often they guess to whatever stakes they are told. (sp-adam-kalai)
- [[v-0dRouBLcvMs-25]] Better than a bare "I don't know" would be explaining uncertainty, such as reporting which sources were searched without result, or offering a reasoned guess with its basis. (sp-adam-kalai)
- [[v-0dRouBLcvMs-26]] People learn not to make things up because doing so makes them look foolish in daily life, feedback that comes from outside any test, unlike models. (unattributed)
- [[v-0dRouBLcvMs-27]] Pretraining is the wrong place to remove hallucination because invention is sometimes wanted, as in stories or recipes; teaching when to guess and when to be careful belongs to an instructive stage. (sp-adam-kalai)
- [[v-0dRouBLcvMs-29]] Labs weigh hallucination against many safety concerns and accuracy goals; rising accuracy used to cut hallucinations on its own, and the speaker hopes attention shifts to them once accuracy plateaus. (sp-adam-kalai)
- [[v-BzvsYe60epQ-09]] Calling model errors hallucinations wrongly implies the model has experiences; confabulation is the better word for what language models do when they invent things. (sp-anil-seth)
- [[v-GY5YyPLfqp0-08]] Models are misled because they take companies' own deceptive statements at face value and lack the instinct for spotting deception that experienced analysts build up. (sp-john-hempton)
- [[v-Iif64GuH5m4-01]] Current language models still hallucinate: they give answers that sound authentic and convincing but are false, as when GPT-3.5 denied Will Smith ever hit anyone despite the Oscars incident. (sp-ofer-mendelevitch)
- [[v-Iif64GuH5m4-03]] Grounding the model in retrieved facts lowers how often it hallucinates, which the speaker gives as a main reason to use retrieval alongside reaching private data the model never saw. (sp-ofer-mendelevitch)
- [[v-Iif64GuH5m4-06]] A hallucination detector can run after each answer is generated, scoring how well the response is supported by the retrieved facts and flagging low-confidence answers to the user. (sp-ofer-mendelevitch)
- [[v-KhYifX22yhE-07]] When a generation task is too hard for the model it loses correctness and diversity, so breaking it into staged steps, like planning characters and plot before chapters, gives clearly better output. (sp-marah-abdin)
- [[v-UYAfS9xy5Tw-10]] Open models all showed serious sycophancy when triggers were injected, and the step-rewarded reasoning approach improved truthfulness accuracy by up to 46% over earlier baselines. (sp-lifu-huang)
- [[v-UYAfS9xy5Tw-11]] Methods trained purely to counter sycophancy rejected many valid user corrections, while the reasoning-distillation approach accepted them and generalized better to unseen sycophancy types, datasets and challenge phrasings. (sp-lifu-huang)
- [[v-_bW58o8l0os-02]] LLMs stay reliable on familiar topics but can drift into wildly strange output when steered elsewhere, like an intern with a conspiracy-theorist streak; giving worked examples helps keep them on track. (sp-simon-willison)
- [[v-_bW58o8l0os-11]] Hallucinations matter far less in code than elsewhere, because running the code, the compiler or automated tests expose invented details immediately. (sp-simon-willison)
- [[v-_bW58o8l0os-13]] Using one AI to fact-check another just stacks unreliable systems; a better method is asking for literal quotes and searching the source document for them, which nearly rules out invented quotes. (sp-simon-willison)
- [[v-_bW58o8l0os-14]] Lawyers keep submitting invented ChatGPT citations: a new database lists 106 such court cases, 20 of them in May 2025 alone across 12 countries. (unattributed)
- [[v-fGKNUvivvnc-15]] Hallucination is partly fixing itself as smarter models become better calibrated about what they know, so they confabulate less than a few years ago. (unattributed)
- [[v-fGKNUvivvnc-16]] A deeper problem remains: the circuit that produces an answer and the one that judges whether the answer is known barely communicate, unlike in people, and getting them to interact is an open question. (unattributed)
- [[v-lTSetFVnFcE-20]] Models are poorly calibrated on hard questions and cannot be trusted there, but this is likely fixable, as calibration under extreme distribution shift was achieved in computer vision. (unattributed)
- [[v-lcl0eYM0w_w-09]] Accuracy can never reach 100% because some questions are unanswerable regardless of model size or reasoning, yet hallucination is avoidable since models can abstain when uncertain. (unattributed)
- [[v-lcl0eYM0w_w-10]] Reducing hallucinations needs layered safeguards: diverse high-quality data, a clearly bounded model purpose and response constraints, with human experts still required to validate outputs. (unattributed)
- [[v-svGRZtwuUs4-20]] A receipt-reading reimbursement agent invented plausible restaurants and expenses instead of extracting the real ones, producing clean output that looked finished but was fabricated. (sp-diyi-yang)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-02 for: "why do llms hallucinate", "can ai hallucinations be fixed", "llm hallucination rate".

### Asked

- [AI hallucinates. How do you keep it from fucking up automations?](https://news.ycombinator.com/item?id=46763092) (Hacker News, Jan 2026, 4 points)
- [Ask HN: GPT-4 usually hallucinates when a prompt starts with "Do you know", why?](https://news.ycombinator.com/item?id=41635760) (Hacker News, Sep 2024, 1 points)

### Discussed

- [They solved AI hallucinations!](https://www.youtube.com/watch?v=1ONwQzauqkc) (YouTube, AI Search, 350,542 views)
- [Did OpenAI just solve hallucinations?](https://www.youtube.com/watch?v=xGO5Q94XXf0) (YouTube, Matthew Berman, 133,763 views)
- [The AI Hallucination Problem (Why It's Not Fixed)](https://www.youtube.com/watch?v=JTO05qkG_fo) (YouTube, Parthknowsai, 33,031 views)
- [Measuring hallucinations in RAG | Ofer Mendelevitch | Conf42 LLMs 2024](https://www.youtube.com/watch?v=Iif64GuH5m4) (YouTube, Conf42, 693 views)
- [Hallucination Rate Explained in AI Testing | LLM Evaluation Metrics](https://www.youtube.com/watch?v=nWJC6a72uHg) (YouTube, CodeCraft Academy, 576 views)
- [LLMs by Hallucination Rate](https://news.ycombinator.com/item?id=38286761) (Hacker News, Nov 2023, 107 points)
- [Experts starting to doubt AI ‘hallucinations’ will go away: ‘This isn’t fixable’](https://news.ycombinator.com/item?id=36977096) (Hacker News, Aug 2023, 24 points)
- [ChatGPT and A.I. ‘hallucinations’ will ever go away: ‘This isn’t fixable’](https://news.ycombinator.com/item?id=36982775) (Hacker News, Aug 2023, 3 points)
- and 2 more in `vault/research/q-why-models-make-things-up.yaml`

### Answered

- [Why do AI models hallucinate?](https://www.youtube.com/watch?v=005JLRt3gXI) (YouTube, Claude and Anthropic, 402,283 views)
- [Why Large Language Models Hallucinate](https://www.youtube.com/watch?v=cfqtFvWOfg0) (YouTube, IBM Technology, 384,392 views)
- [AI Hallucinations Explained](https://www.youtube.com/watch?v=nLbaUhEAx5c) (YouTube, Moveworks, 78,213 views)
- [What Is LLM HAllucination And How to Reduce It?](https://www.youtube.com/watch?v=r0q1n8BJ0QI) (YouTube, Krish Naik, 50,855 views)
- [How to Solve the Biggest Problem with AI](https://www.youtube.com/watch?v=KorBeo5Od8U) (YouTube, Futurepedia, 29,101 views)
- [LLM Chronicles #6.6: Hallucination Detection and Evaluation for RAG systems (RAGAS, Lynx)](https://www.youtube.com/watch?v=xsDNArrmyuo) (YouTube, Donato Capitella, 26,961 views)
- [Why LLMs hallucinate | Yann LeCun and Lex Fridman](https://www.youtube.com/watch?v=gn6v2q443Ew) (YouTube, Lex Clips, 21,588 views)
- [Why Language Models Hallucinate - Adam Kalai](https://www.youtube.com/watch?v=0dRouBLcvMs) (YouTube, Institute for Advanced Study, 13,032 views)
- and 10 more in `vault/research/q-why-models-make-things-up.yaml`
<!-- catalog:generated:end -->
