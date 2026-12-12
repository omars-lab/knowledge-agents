---
id: q-scaling-continues
question: Is making models bigger still the main way they get better?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on: []
asked_by: []
search_terms: [scaling laws, ai scaling wall, end of llm scaling]
visibility: public
---

# Is making models bigger still the main way they get better?

More data and compute drove the last few years. Is that still true, or has the gain moved elsewhere?

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 4th of 59** (score 65): 15 separate speakers answer it; 2 questions depend on it; contested: 13 agree, 13 disagree; answered by a source from the last 90 days of the catalog; discussed in 28 web links (YouTube 16, Hacker News 10, arXiv 2); discussed on the web in the year before it was researched.
- **Answered here by** 15 speakers: [[sp-alex-lebrun]], [[sp-chelsea-finn]], [[sp-gary-marcus]], [[sp-joel-niklaus]], [[sp-john-hempton]], [[sp-loubna-ben-allal]], [[sp-marah-abdin]], [[sp-mustafa-suleyman]], [[sp-nikita-namjoshi]], [[sp-ofir-press]], [[sp-percy-liang]], [[sp-richard-sutton]], [[sp-rohan-anil]], [[sp-ryan-greenblatt]], [[sp-sarah-wang]].
- **On the web** (checked 2026-11-28): 28 relevant links: Hacker News 10, arXiv 2, YouTube 16. First seen Jan 2023, last seen Jun 2026.
- **Where it comes up most:** Hacker News (10), Lex Clips (6), arXiv cs.CL (1), arXiv astro-ph.IM (1).
- **What the links do:** 1 ask it, 23 discuss it, 4 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-AQZF_jJeMJs-04]] The lesson of GPT-style scaling was that one giant multitask model trained on lots of data gives better returns across many tasks, which some optimization-focused researchers at Google initially underrated. (sp-rohan-anil)
- [[v-AQZF_jJeMJs-05]] Scaling showed you can simply get better returns on many tasks by training a very large multitask model on a lot of data, and Google researchers had trained near-GPT-3-scale models internally. (sp-rohan-anil)
- [[v-GY5YyPLfqp0-30]] Anthropic's S-1 shows the lab fully committed to scaling laws, believing a model costing trillions of dollars would outthink Einstein. (sp-john-hempton)
- [[v-Q15rhEWZPQ4-01]] Older NLP work, including machine translation studies, found system performance improved predictably as training data grew, suggesting collecting more data can beat spending on new algorithms. (unattributed)
- [[v-Q15rhEWZPQ4-02]] A 2017 study already implied that if models improve predictably with data, compute becomes central and faster systems turn directly into accuracy, while accuracy can jump abruptly even when loss falls smoothly. (unattributed)
- [[v-Q15rhEWZPQ4-03]] Test loss falls along a straight line on log-log plots against compute, dataset size and parameter count alike, so more of each resource reliably lowers loss. (unattributed)
- [[v-Q15rhEWZPQ4-07]] Even large changes such as switching from SGD to Adam usually shift a scaling curve up or down without changing its slope, so scale stays the main lever on loss. (unattributed)
- [[v-Q15rhEWZPQ4-09]] In mixture-of-experts models, adding more total parameters while keeping active parameters fixed still lowers loss, and this sparsity trade-off scales predictably. (unattributed)
- [[v-Q15rhEWZPQ4-12]] Pouring huge amounts of data into a tiny model wastes compute because its loss flattens early; the same compute spent on a larger model gets much further. (unattributed)
- [[v-bKdc0vpezw8-35]] Student size made a large difference to benchmark scores even after 20 billion tokens, much more than generator size or data choices did. (sp-joel-niklaus)
- [[v-m5pn6XH9rdM-08]] A loss publicly registered in advance on GitHub was hit closely by a run using 300 times more compute than the small models used to fit the scaling law, showing a good recipe extrapolates. (sp-percy-liang)
- [[v-m5pn6XH9rdM-09]] Predicted loss also carries over to downstream tasks: fitting a nonlinear mapping from loss to task scores let the team predict results like HumanEval pass rates reasonably well. (sp-percy-liang)
- [[v-xCRvOUykOX0-02]] For transformers, scaling laws have held so far: adding training compute, data and parameters has kept producing more fluent, more capable models. (sp-nikita-namjoshi)

### Disagrees

- [[v--RXD4bTuFTo-21]] Labs keep models smaller than expected, trading some final performance for faster iteration, because several big runs like GPT-4.5 disappointed and algorithmic progress is so fast. (sp-ryan-greenblatt)
- [[v-AQZF_jJeMJs-07]] Reasoning-model work like OpenAI's Strawberry kept AI progress going; with pretraining alone we would have only RLHF-tuned chatbots and no agentic capability. (unattributed)
- [[v-AjmdDy7Rzx0-20]] Training small models far longer pays off: Llama 3 8B saw 15 trillion tokens versus 1 trillion for the first Llama, worth it because training is paid once while inference costs continue. (sp-loubna-ben-allal)
- [[v-Q15rhEWZPQ4-15]] Production models are deliberately trained on far more tokens than compute-optimal because most lab compute goes to research and serving, so small capable models that are cheap to run beat bigger ones. (unattributed)
- [[v-aI7XknJJC5Q-03]] Projecting scaling laws forward to reach intelligence is naive, like assuming a baby that doubled its weight in a month will keep doubling until it weighs a trillion pounds. (sp-gary-marcus)
- [[v-aI7XknJJC5Q-08]] Each GPT generation up to GPT-4 was obviously better after brief use, but GPT-5's gain over GPT-4 is subtle enough to need measurement, which is what diminishing returns looks like. (unattributed)
- [[v-aI7XknJJC5Q-10]] GPT-5, sold as a leap toward AGI, was genuinely better with fewer errors, but still hallucinated and fell well short of the jump GPT-4 made over GPT-3. (sp-gary-marcus)
- [[v-aI7XknJJC5Q-11]] Much of the recent improvement in frontier systems comes from quietly adding symbolic tools such as code interpreters, which run on CPUs, rather than from the language model itself. (sp-gary-marcus)
- [[v-aI7XknJJC5Q-20]] Language models try to skip explicit world models and let everything emerge from data, which is why they hallucinate facts like a birthplace that ordinary software would simply look up. (unattributed)
- [[v-aI7XknJJC5Q-21]] Despite training on countless chess games and the written rules, language models still make illegal moves, showing they never abstract a model of how the game works. (sp-gary-marcus)
- [[v-aI7XknJJC5Q-22]] Simply making models bigger will not fix their core problems; foundational research is needed, a view Ilya Sutskever has now come to share. (sp-gary-marcus)
- [[v-bKdc0vpezw8-19]] A 1B generator produced rephrased data at least as good as a model nearly 30 times larger, though this was measured with a small 1.7B student model. (sp-joel-niklaus)
- [[v-k2ZLQC8P7dc-09]] Recent models have become more useful in particular domains without becoming smarter, much as a person can learn new skills without gaining intelligence. (unattributed)

### Adds nuance

- [[v--IHgoWzVN2U-07]] Nothing technical constrains improvement soon: another thousandfold of training compute is in view, synthetic data from RL environments replaces scarce data, and models now learn from rewards that cannot be verified. (sp-mustafa-suleyman)
- [[v--RXD4bTuFTo-13]] The host credits much recent model improvement to a multi-billion-dollar industry that turns expert human judgment into RL environments and fine-tuning traces, not just to bigger compute. (unattributed)
- [[v--RXD4bTuFTo-19]] Most gains in pre-training data came from better curation, filtering and scraping, which is effectively algorithmic progress, rather than from paying human experts to write data. (sp-ryan-greenblatt)
- [[v-21EYKqUsPfg-14]] LLMs both scale with compute and pack in human knowledge, so whether they fit the bitter lesson is open; they may hit the limits of internet data and be overtaken by systems that learn from experience. (unattributed)
- [[v-21EYKqUsPfg-17]] Starting from human knowledge and adding scalable methods later is fine in principle, but historically researchers get stuck in the human-knowledge approach and lose out. (sp-richard-sutton)
- [[v-21EYKqUsPfg-18]] The scalable method is learning from experience toward a goal, trying things and seeing what works; LLMs try to do without a goal or sense of better and worse, which starts in the wrong place. (unattributed)
- [[v-21EYKqUsPfg-32]] Where deep models generalize well, researchers shaped that by hand; gradient descent only finds a solution to the training problems and does nothing to make generalization good. (unattributed)
- [[v-36OBX5lQjGc-06]] The speaker expects a major change in LLM training algorithms built on reflection and review, and thinks several more such breakthroughs are still needed. (unattributed)
- [[v-AQZF_jJeMJs-06]] Gemini Flash packed second-order optimizers, distillation and on-policy distillation into a small package that surprised leadership; such efficient flash-size models are now standard at every lab. (sp-rohan-anil)
- [[v-AQZF_jJeMJs-21]] Recent studies suggest RL has a limit and cannot simply be done more, so new methods are needed for scaling to continue beyond adding one more task. (unattributed)
- [[v-AQZF_jJeMJs-24]] Past a certain batch size training leaves the noise-dominated regime for the curvature-dominated one, so using millions of GPUs in one run is blocked first by optimization methods, then by money and power. (sp-rohan-anil)
- [[v-AjmdDy7Rzx0-19]] Scaling laws do make bigger models better, but inference cost and time grow with size, so the focus should shift from building the largest models to building efficient ones. (sp-loubna-ben-allal)
- [[v-KhYifX22yhE-04]] Favoring a small set of high-quality data worked at small scale, but larger training budgets forced repetition of that data, saturating the model early; rephrased synthetic versions eased the token-uniqueness problem. (sp-marah-abdin)
- [[v-MKNbDYlFCFA-13]] Old ideas can suddenly work once given enough data and compute, as deep learning did in 2012, and world models are argued to be at that same turning point. (sp-alex-lebrun)
- [[v-MKNbDYlFCFA-15]] Scaling world models mainly means collecting more real-world data, which is harder than for LLMs because internet text cannot simply be reused. (sp-alex-lebrun)
- [[v-NUd8fZvGC7A-16]] The SWE-bench gains came from two sources: better models, as labs now prioritise coding, and much better scaffolds and tools that let the agent run an end-to-end loop. (unattributed)
- [[v-NUd8fZvGC7A-32]] Instruction-following slips in long context should be fixed soon, as models already err less than a year ago; deeper capability gaps will close last, through larger models and end-to-end RL. (unattributed)
- [[v-Q15rhEWZPQ4-04]] Neural language models improve with data at exponents around -0.1 to -0.3, far slower than the 1/n rate of classical estimators, so gains from scale are steady but costly. (unattributed)
- [[v-Q15rhEWZPQ4-05]] Compute keeps growing but usable text does not; repeating data up to about four epochs costs little, but beyond that the realized scaling curve falls well short of fresh-data projections. (unattributed)
- [[v-Q15rhEWZPQ4-06]] Given unlimited compute but fixed data, endlessly repeating passes and enlarging models both hit diminishing returns, pushing researchers toward tricks like ensembling and regularization. (unattributed)
- [[v-Q15rhEWZPQ4-08]] Predictable scaling is not automatic: it only appears when the right axes, parameter counts and hyperparameters are chosen, so researchers engineer the conditions for it. (unattributed)
- [[v-Q15rhEWZPQ4-10]] Perplexity tracks parameter count very cleanly, but the model with the best perplexity is not always best on downstream tasks, so transfer from scaling-law gains to real ability is uncertain. (unattributed)
- [[v-Q15rhEWZPQ4-13]] Kaplan's laws drove the GPT-3 era toward giant models, but DeepMind's Chinchilla work showed those models were far too big for their compute and that roughly 20 training tokens per parameter is optimal. (unattributed)
- [[v-Q15rhEWZPQ4-14]] The gap between Kaplan's and Chinchilla's prescriptions came from small choices: excluding output-layer parameters, poor learning-rate warm-up for small models and one fixed batch size; fixing them reproduces Chinchilla. (unattributed)
- [[v-a8-QsBHoH94-02]] Scale alone is not the recipe for robots: industrial automation data is huge but lacks diverse behaviours, and watching human videos is not how skills are learned. (sp-chelsea-finn)
- [[v-bKdc0vpezw8-33]] Larger student models can tell good generated data from bad: with 2.9B and 6.2B students, bigger generators like 12B helped, whereas small students squash the differences between generators. (sp-joel-niklaus)
- [[v-h_aA1-R70E8-13]] Whether each new model can need less compute rather than more is unresolved; training compute keeps rising and some argue each increment of intelligence is getting less efficient. (sp-sarah-wang)
- [[v-m5pn6XH9rdM-02]] Model quality comes from algorithmic efficiency multiplied by resources, so better results can come from smarter learning algorithms rather than only from more compute. (sp-percy-liang)
- [[v-m5pn6XH9rdM-03]] Algorithmic progress is real and underrated: image classifiers became about 44 times more efficient without extra compute, and language models need half the compute for the same result roughly every eight months. (sp-percy-liang)
- [[v-m5pn6XH9rdM-04]] Training choices matter enormously: in one experiment a merely suboptimal learning rate cost about a twofold difference in training speed. (sp-percy-liang)
- [[v-m5pn6XH9rdM-05]] Emergent abilities can sometimes be predicted from smooth metrics like loss, but optimizer gains shrink with size, from about 1.4x to 1.1x speedups, so small-scale academic results can overstate benefits. (sp-percy-liang)
- [[v-m5pn6XH9rdM-06]] Scaling laws are not physical laws; a smooth trend only appears when the training recipe is carefully built so that settings scale correctly, otherwise larger runs diverge. (sp-percy-liang)
- [[v-m5pn6XH9rdM-07]] Keeping weight norms fixed by projecting updates onto a sphere made the Muon optimizer about 20 percent faster and made its best hyperparameters stable across sizes, so recipes transfer more predictably. (sp-percy-liang)
- [[v-m5pn6XH9rdM-10]] Successful prediction over a 300x jump does not mean scaling continues forever; further out, numeric precision and instability are known to become problems. (sp-percy-liang)
- [[v-m5pn6XH9rdM-11]] Fitting the same compute-optimal curves for mixture-of-experts models showed about a fourfold efficiency gain over dense models at equal compute. (sp-percy-liang)
- [[v-m5pn6XH9rdM-13]] Scaling laws matter, but data is the main factor deciding whether a model is any good, and it is well suited to decentralized work by the open community. (sp-percy-liang)
- [[v-m5pn6XH9rdM-15]] Choosing the data mixture by fitting small-model results and optimizing it beats weighting domains by their token counts, so mixture choice has a significant effect on quality. (sp-percy-liang)
- [[v-m5pn6XH9rdM-17]] Good scaling laws are less about scaling up than scaling down: they let researchers test ideas cheaply at small scale and trust that results will hold for big models. (sp-percy-liang)
- [[v-ubwAgxjEV1A-16]] Building coding benchmarks has never been harder, because models now program better than almost any human and nobody knows what the next frontier to push them toward is. (sp-ofir-press)
- [[v-xCRvOUykOX0-03]] Training scale is only half the story; researchers began asking whether spending more compute at answer time, called test-time compute, could also make models better. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-13]] Earlier scaling laws imply that letting a model think longer, meaning more compute at answer time, should improve its correctness on complex tasks. (sp-nikita-namjoshi)

## Depended on by

- [[q-model-made-training-data]]
- [[q-reasoning-models]]

## Where it's discussed on the web

Searched 2026-11-28 for: "scaling laws", "ai scaling wall", "end of llm scaling".

### Asked

- [Ask HN: When will we hit a limit on LLM performance?](https://news.ycombinator.com/item?id=40680118) (Hacker News, Jun 2024, 5 points)

### Discussed

- [AI can't cross this line and we don't know why.](https://www.youtube.com/watch?v=5eqRuVp65eY) (YouTube, Welch Labs, 2,532,948 views)
- [MIT Just Found a Hard Limit in LLM Scaling, and Money Won't Fix It](https://www.youtube.com/watch?v=6xQ8LQfkBg4) (YouTube, Dan Grib, 1,792,900 views)
- [The AI Scaling Problem](https://www.youtube.com/watch?v=COOAssGkF6I) (YouTube, Edan Meyer, 1,008,469 views)
- [Why LLMs Will Hit a Wall (MIT Proved It)](https://www.youtube.com/watch?v=GFeGowKupMo) (YouTube, Parthknowsai, 658,147 views)
- [LLMs Were Supposed to Hit a Wall. Why Didn't They?](https://www.youtube.com/watch?v=b6EkiVFE0e8) (YouTube, The Next 1,000 Days, 575,901 views)
- [Gary Marcus on the Massive Problems Facing AI & LLM Scaling | The Real Eisman Playbook Episode 42](https://www.youtube.com/watch?v=aI7XknJJC5Q) (YouTube, Steve Eisman, 534,125 views)
- [GPT-5: Have We Finally Hit The AI Scaling Wall?](https://www.youtube.com/watch?v=mjB6HDot1Uk) (YouTube, Sabine Hossenfelder, 372,593 views)
- [The limits of AI scaling laws - NVIDIA CEO explains | Jensen Huang and Lex Fridman](https://www.youtube.com/watch?v=WoNSsBWFyEk) (YouTube, Lex Clips, 101,334 views)
- and 15 more in `vault/research/q-scaling-continues.yaml`

### Answered

- [Stanford CS336 Language Modeling from Scratch | Spring 2026 | Lecture 9: Scaling Laws](https://www.youtube.com/watch?v=Q15rhEWZPQ4) (YouTube, Stanford Online, 20,344 views)
- [Transcending Scaling Laws with 0.1% Extra Compute](https://news.ycombinator.com/item?id=34550191) (Hacker News, Jan 2023, 127 points)
- [Scaling Laws for Downstream Task Performance of Large Language Models](https://arxiv.org/abs/2402.04177v3) (arXiv, arXiv cs.CL, Feb 2024)
- [The AI Scaling Wall of Diminishing Returns: Of LLMs, Electric Dogs, and General Relativity](https://arxiv.org/abs/2512.20264v1) (arXiv, arXiv astro-ph.IM, Dec 2025)
<!-- catalog:generated:end -->
