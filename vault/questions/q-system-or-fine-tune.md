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

- **Rank 20th of 59** (score 30.3): 12 separate speakers answer it; contested: 13 agree, 1 disagree; answered by a source from the last 90 days of the catalog; discussed in 9 web links (YouTube 8, Hacker News 1).
- **Answered here by** 12 speakers: [[sp-andrej-karpathy]], [[sp-chelsea-finn]], [[sp-fernando-rejon-barrera]], [[sp-ilija-lichkovski]], [[sp-jeff-huber]], [[sp-loubna-ben-allal]], [[sp-luke-alvoeiro]], [[sp-marah-abdin]], [[sp-ofir-press]], [[sp-pedram-razavi]], [[sp-richard-sutton]], [[sp-yann-lecun]].
- **On the web** (checked 2026-12-09): 9 relevant links: Hacker News 1, arXiv 0, YouTube 8. First seen Jun 2024, last seen Jun 2024.
- **Where it comes up most:** IBM Technology (4), YouTube (2), Hacker News (1), Tiny Technical Tutorials (1).
- **What the links do:** 1 ask it, 1 discuss it, 7 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-72Xj8k5WQX4-13]] LLMs can only be made safe through fine-tuning, which can always be jailbroken, whereas a system built to optimize guardrail objectives cannot be jailbroken. (sp-yann-lecun)
- [[v-AjmdDy7Rzx0-24]] Instead of fine-tuning a small model for extraction, structured generation can force its output to follow a JSON schema, for example turning a free-text complaint into a formatted GitHub issue in the browser. (sp-loubna-ben-allal)
- [[v-KhYifX22yhE-06]] Orchestrated multi-step generation pipelines, reserved for valuable data like educational content, let synthetic data go beyond what a single teacher model could produce on its own. (sp-marah-abdin)
- [[v-KhYifX22yhE-07]] When a generation task is too hard for the model it loses correctness and diversity, so breaking it into staged steps, like planning characters and plot before chapters, gives clearly better output. (sp-marah-abdin)
- [[v-NUd8fZvGC7A-04]] Models trained with end-to-end RL are general rather than built for one product; a scaffold, interface and prompt are what adapt the same base model into a vibe-coding or autonomous agent. (unattributed)
- [[v-NUd8fZvGC7A-05]] Much of the value in coding tools comes from the application layer's context engineering: packaging a representation of the whole codebase into the context window so the model does not start from zero each task. (unattributed)
- [[v-h2E5jDR5OsY-14]] A single pretrained robot generalist, given detailed prompts and no fine-tuning, matched and sometimes beat earlier task-specific models fine-tuned with RL or imitation learning on throughput and success. (sp-chelsea-finn)
- [[v-kwSVtQ7dziU-18]] Customising models mostly happens through the context window because it is cheap and just works, while fine-tuning without losing capabilities is still an immature science. (unattributed)
- [[v-kwSVtQ7dziU-19]] Changing a model's weights is riskier than changing its context because it alters the whole model and possibly its intelligence; continual learning and targeted fine-tuning remain under-developed. (sp-andrej-karpathy)
- [[v-loXZk5uYWLE-15]] A fact given in the prompt can be used in reverse, while training it into the weights by next-token prediction mostly cannot, so for small amounts of new knowledge in-context learning generalizes better. (unattributed)
- [[v-loXZk5uYWLE-18]] Given a dictionary in its context, a model learned to translate a language with only about 200 speakers, which next-token fine-tuning on that same dictionary would not achieve. (unattributed)
- [[v-ow1we5PzK-o-13]] Using a different provider for validation avoids sharing the builder's training biases, and a model-agnostic system escapes being limited by one model family's weakest skill. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-14]] Structure such as up-front validation contracts and milestone checkpoints can make up for models below the frontier, letting long missions succeed even with open-weight models. (sp-luke-alvoeiro)

### Disagrees

- [[v-AjmdDy7Rzx0-26]] The field cycles: fine-tuning BERT gave way to prompting large models, and as large models prove costly, practice is swinging back toward fine-tuning small specialised models over prompt engineering. (sp-loubna-ben-allal)

### Adds nuance

- [[v-21EYKqUsPfg-33]] Deep learning generalizes badly: training on something new often catastrophically interferes with what the network already knew. (sp-richard-sutton)
- [[v-72Xj8k5WQX4-28]] A constraint or task cost in a learned representation space can be added by training a tiny projection head on top, which needs only a few samples. (sp-yann-lecun)
- [[v-AQZF_jJeMJs-09]] Keeping a model current by post-training on each day's data plateaus, self-distillation plateaus too, and RL barely changes the base features, so naive repeated fine-tuning cannot give continual learning. (unattributed)
- [[v-AQZF_jJeMJs-15]] Models struggle with systems work because verifying numerical correctness is hard and hardware keeps changing; retraining for each new chip is wasteful, yet models cannot explore a new environment and fold lessons back into themselves. (unattributed)
- [[v-AjmdDy7Rzx0-25]] Companies often default to large models, but on many tasks a fine-tuned small model is already decent, so paying much more for a few points of accuracy is unnecessary. (sp-loubna-ben-allal)
- [[v-KhYifX22yhE-05]] In their ablations, swapping some repeated seed tokens for multi-style rephrasings consistently beat training on the repeated seeds, though cheap rephrasing pipelines depend heavily on seed quality. (sp-marah-abdin)
- [[v-NUd8fZvGC7A-06]] Labs that own both the model and its coding scaffold can gather trajectories from real user patterns and retrain end to end, which the speaker credits for much of the recent jump in coding models. (unattributed)
- [[v-RvkbPPZbPgc-04]] Following the bitter lesson, builders should give agents good tools and guidance and let them work it out, since context engineering itself will be absorbed into the models. (sp-jeff-huber)
- [[v-RvkbPPZbPgc-06]] Chroma's small open search sub-agent, Context One, returns documents for a big reasoning model and was 10x faster, 25x cheaper and as good or better at search than frontier models. (sp-jeff-huber)
- [[v-XcuGS5vcPdU-04]] Instead of a lossy LLM query-rewriting step, Sierra post-trained its embedding model to read the conversation directly; recall rose and dropping the rewrite saved about 800 milliseconds. (sp-pedram-razavi)
- [[v-a8-QsBHoH94-08]] A robot foundation model fine-tuned on data from another company's unfamiliar robot learned to make coffee with it, without the team knowing how that robot's actions were represented. (sp-chelsea-finn)
- [[v-a8-QsBHoH94-15]] Pairing a small model with an external knowledge store is hard in practice: deciding what to offload is unclear, models sometimes ignore retrieved content, and the model still needs real intelligence to use it. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-16]] Top robot performance on a given task still requires per-task fine-tuning, which means the model is not truly general purpose for what you want it to do. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-18]] A single pretrained generalist robot model, used out of the box, matched or beat earlier specialists fine-tuned with RL or imitation for coffee making and box building. (sp-chelsea-finn)
- [[v-cb-5al2__wA-12]] Training on GAIA's roughly 165 human step traces would be too small and narrow to teach general tool use; what models need is resilience to errors, timeouts and bad search results. (unattributed)
- [[v-h2E5jDR5OsY-13]] Top robot performance today still needs per-task fine-tuning, which means the model is not truly general and may lose earlier capabilities once adapted. (sp-chelsea-finn)
- [[v-k1t2xyWMUdY-20]] Agents do better when tasks are reshaped to suit them, for example through a command line rather than a browser, so building harnesses and interfaces closer to their training is a promising direction. (unattributed)
- [[v-kIvjiH8yJoU-14]] Beyond helping people look past the numbers, pairwise Elo judging can serve as an automatic signal for evolving and improving deep research agents. (sp-fernando-rejon-barrera)
- [[v-loXZk5uYWLE-13]] Research on narrow fine-tuning found that models trained on examples of bad behaviour meant as lessons still pick up that behaviour, so teaching by negative examples through the weights is risky. (unattributed)
- [[v-loXZk5uYWLE-14]] On current continual learning benchmarks every leading method learns in context or through an external memory harness, so a fair comparison with learning in the weights is still missing. (unattributed)
- [[v-loXZk5uYWLE-17]] Plain fine-tuning does poorly on reversals, syllogisms and rephrasings, but fine-tuning on augmented, rephrased training data can do better than in-context learning. (unattributed)
- [[v-loXZk5uYWLE-23]] Synthetic data does not make information from nothing; it uses a model to make latent information explicit, which plain fine-tuning misses unless data is augmented, replayed or reasoned over before distilling. (sp-ilija-lichkovski)
- [[v-ow1we5PzK-o-12]] Planning, implementation and validation each reward different strengths, and no single model or provider is best at all three, so each role should get a deliberately chosen model. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-16]] To avoid being made obsolete by the next model, they put almost all orchestration logic in prompts and skills instead of a hard-coded state machine, so the system improves as models do. (sp-luke-alvoeiro)
- [[v-pj4V994ub-Y-14]] Cursor's benchmarks held the model and harness fixed and only added semantic search, and every model performed better, showing that how the agent sees the code is a lever separate from the model. (unattributed)
- [[v-pj4V994ub-Y-22]] The gain from better retrieval depends on model and task: one Codex model used fewer tokens and less time, while another showed no improvement at all. (unattributed)
- [[v-ubwAgxjEV1A-01]] Progress on SWE-bench came in stages: first people tweaked the agent scaffolding and added tools, then they fine-tuned models for it, and finally they built pre-training and post-training data aimed at it. (sp-ofir-press)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-09 for: "compound ai systems vs fine-tuning", "fine-tuning vs rag and tools", "when to fine-tune an llm".

### Asked

- [Ask HN: Help me understand RAG vs. fine tuning for building a coding partner](https://news.ycombinator.com/item?id=40687491) (Hacker News, Jun 2024, 11 points)

### Discussed

- [Stanford Webinar - Large Language Models Get the Hype, but Compound Systems Are the Future of AI](https://www.youtube.com/watch?v=vRTcE19M-KE) (YouTube)

### Answered

- [Is RAG Still Needed? Choosing the Best Approach for LLMs](https://www.youtube.com/watch?v=UabBYexBD4k) (YouTube, IBM Technology, 1,160,708 views)
- [RAG vs Fine-Tuning vs Prompt Engineering: Optimizing AI Models](https://www.youtube.com/watch?v=zYGDpG-pTho) (YouTube, IBM Technology, 754,524 views)
- [RAG vs. Fine Tuning](https://www.youtube.com/watch?v=00Q0G84kq3M) (YouTube, IBM Technology, 473,754 views)
- [Is Fine-Tuning Still Needed? LLMs, RAG, & LoRA](https://www.youtube.com/watch?v=-W2JdSl1v48) (YouTube, IBM Technology, 192,938 views)
- [RAG vs Fine Tuning vs Prompt Engineering](https://www.youtube.com/watch?v=Q-_D_2NWECE) (YouTube, codebasics, 21,555 views)
- [Fine-Tuning vs. RAG Explained in 4 Minutes | AI for Beginners](https://www.youtube.com/watch?v=L7PfLk4a2oY) (YouTube, Tiny Technical Tutorials, 9,246 views)
- [Databricks RAG: Compound AI vs Single Models Explained](https://www.youtube.com/watch?v=YXyfQo1Ukgk) (YouTube)
<!-- catalog:generated:end -->
