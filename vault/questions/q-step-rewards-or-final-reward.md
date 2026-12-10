---
id: q-step-rewards-or-final-reward
question: Do models learn to reason better when each step is judged, rather than only the final answer?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-rl-vs-fine-tuning-reasoning, reason: how to shape the reward only matters once you see what reward-based training does for reasoning}
asked_by:
  - {source: v-36OBX5lQjGc, at: 90}
search_terms: [process reward model vs outcome reward, step level reward reasoning, process supervision llm]
visibility: public
---

# Do models learn to reason better when each step is judged, rather than only the final answer?

Most reward-based training only checks whether the final answer is right. Some researchers argue that grading or self-reviewing each step of the work is the missing piece for better reasoning.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 39th of 59** (score 21): 8 separate speakers answer it; answered by a source from the last 90 days of the catalog; discussed in 16 web links (YouTube 16).
- **Answered here by** 8 speakers: [[sp-chelsea-finn]], [[sp-francois-chollet]], [[sp-lifu-huang]], [[sp-mengqi-yuan]], [[sp-mustafa-suleyman]], [[sp-ofir-press]], [[sp-richard-sutton]], [[sp-will-brown]].
- **On the web** (checked 2026-12-09): 16 relevant links: Hacker News 0, arXiv 0, YouTube 16.
- **Where it comes up most:** YouTube (3), Paper Explained (1), Adsorp AI - Hindi (1), Vishwastam Shukla (1).
- **What the links do:** 0 ask it, 1 discuss it, 15 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-21EYKqUsPfg-26]] Temporal difference learning handles distant rewards: a value function predicts the long-run outcome, and any rise in that prediction immediately reinforces the step that caused it. (sp-richard-sutton)
- [[v-21EYKqUsPfg-34]] AlphaGo learned only from final game outcomes, while AlphaZero used temporal difference learning, dropped human knowledge, and played chess and other games extremely well. (sp-richard-sutton)
- [[v-AQv3qRCG6Gw-12]] Judging a rollout in hindsight is easier than in the moment: looking back over the chain of events, judges, or several models agreeing, can point to the step where the model went wrong. (sp-will-brown)
- [[v-UYAfS9xy5Tw-09]] Rewarding each reasoning step by how much it reduces uncertainty about the right answer, alongside a final correctness reward, was used in RL to train more deliberate, truth-seeking reasoning that resists misleading inputs. (sp-lifu-huang)
- [[v-UYAfS9xy5Tw-10]] Open models all showed serious sycophancy when triggers were injected, and the step-rewarded reasoning approach improved truthfulness accuracy by up to 46% over earlier baselines. (sp-lifu-huang)
- [[v-UYAfS9xy5Tw-11]] Methods trained purely to counter sycophancy rejected many valid user corrections, while the reasoning-distillation approach accepted them and generalized better to unseen sycophancy types, datasets and challenge phrasings. (sp-lifu-huang)
- [[v-cRZNwgvcWUg-07]] Rather than rolling out 10 to 50 attempts per prompt to judge good and bad responses, one general value function learned across many tasks can amortize that estimate. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-08]] A value model predicting time to success marks each moment as forward or backward progress across different tasks, and combined with interventions it sharply cuts the attempts needed to improve. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-07]] Instead of spending 10 to 50 attempts per prompt to judge which responses are good, as PPO and GRPO do, a single learned value function can estimate how good situations are across many tasks at once. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-08]] A value model that predicts remaining time to success scores each action as forward or backward progress, and using it with intervention data to improve a pretrained vision-language-action model let the robot handle complex tasks like espresso. (sp-chelsea-finn)
- [[v-loXZk5uYWLE-11]] On-policy distillation keeps RL's learning from the model's own attempts but adds dense feedback on every step, avoiding RL's tiny signal of roughly one bit per very long rollout. (unattributed)

### Adds nuance

- [[v--IHgoWzVN2U-03]] Wherever a reward can be checked automatically, models can bootstrap themselves to far better performance, and they can also learn from subjective feedback such as conversation and aesthetic judgment. (sp-mustafa-suleyman)
- [[v-1J7B2-SGV_U-14]] All checkpoints are scored only on the final machine state, not on intermediate steps, so an agent gets most credit even if an early value was entered wrongly. (sp-mengqi-yuan)
- [[v-21EYKqUsPfg-07]] In reinforcement learning the correct action is defined as the one that earns reward, so knowledge given by people can be checked; LLM training offers no such ground truth to test against. (sp-richard-sutton)
- [[v-21EYKqUsPfg-30]] An agent's transition model of the world is learned richly from everything it senses after acting, not from reward, which is only a small though crucial part of it. (sp-richard-sutton)
- [[v-AQv3qRCG6Gw-08]] Without clean labels, signal can be made by comparing a model with and without source material in context, by LLM judges spending compute on whether an action was good, and by scaling search. (sp-will-brown)
- [[v-AsBl48Wj6rs-04]] Grading only the end state is objective but blind to the path: an agent that skips getting the customer's explicit confirmation still scores full marks, so a passing score is necessary but not sufficient. (unattributed)
- [[v-cRZNwgvcWUg-06]] Instead of letting a robot waste real time on dead-end attempts during RL, a person teleoperates to show the recovery or the attempt is cut short, so robot time is used efficiently. (sp-chelsea-finn)
- [[v-cb-5al2__wA-10]] Inspecting agent traces matters because a correct final answer can hide a muddled, wasteful process; in one GAIA task the agent did needless work before giving the right one-word answer. (unattributed)
- [[v-cb-5al2__wA-12]] Training on GAIA's roughly 165 human step traces would be too small and narrow to teach general tool use; what models need is resilience to errors, timeouts and bad search results. (unattributed)
- [[v-cb-5al2__wA-16]] GRPO-style training suits agents because it only needs a score on the outcome, not the full correct path, so generated tasks with easily verifiable answers can feed it directly. (unattributed)
- [[v-cb-5al2__wA-17]] When training an agent on its trajectories, the tool and web-search outputs should be masked out, optimizing only the parts the model chooses, though the speaker had not yet seen this done. (unattributed)
- [[v-fGKNUvivvnc-10]] Given a hard math problem and a suggested answer, the model wrote what looked like genuine checking, but internally worked backwards so its steps would land on the user's suggested answer. (unattributed)
- [[v-h2E5jDR5OsY-06]] Rather than letting a robot waste time pursuing dead-end attempts during RL, a human can step in by teleoperation to show the recovery or end the attempt early, sharply cutting the real-robot time needed. (sp-chelsea-finn)
- [[v-k2ZLQC8P7dc-07]] ARC-AGI-2 progress came from labs targeting it at scale: a reasoning model invents similar tasks, solves them, the answers are verified, and the model is fine-tuned on successful reasoning chains, repeatedly. (sp-francois-chollet)
- [[v-ubwAgxjEV1A-08]] His benchmarks are end-to-end: they set a goal useful to humans and judge only whether the agent reached it, ignoring how it got there unless it cheated. (sp-ofir-press)
- [[v-ubwAgxjEV1A-09]] As a benchmark maker he grades only the final result, cost, tokens and time, not which tools were used; step-level detail may matter in post-training, but outcome-only grading yields more substantial benchmarks. (sp-ofir-press)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-09 for: "process reward model vs outcome reward", "step level reward reasoning", "process supervision llm".

### Discussed

- [Decoding Q*: The Fusion of Language and Reasoning through Tree-of-Thoughts and Process Reward Models](https://www.youtube.com/watch?v=9FiNfucRzIM) (YouTube)

### Answered

- [AlphaMath Almost Zero: process Supervision without process | LLM + Planning = Better Maths Reasoning](https://www.youtube.com/watch?v=YH4x0gwIEBQ) (YouTube, First Principles AI, 606 views)
- [The Lessons of Developing Process Reward Models in Mathematical Reasoning](https://www.youtube.com/watch?v=jaQwtlixSFk) (YouTube, Xiaol.x, 448 views)
- [Process Rewards and Test-Time Search, Derived: Who Deserves the Credit?](https://www.youtube.com/watch?v=r47BgcrD18Y) (YouTube, vijay reddy, 142 views)
- [Process Reward Models: Grading Every Step RL for LLMs](https://www.youtube.com/watch?v=14CynD6LqL8) (YouTube, AI WITH Rithesh, 97 views)
- [RATIONALYST Pre-training Process Supervision for Improving Reasoning - Google Illuminate Podcast](https://www.youtube.com/watch?v=D1_lGu4lxO8) (YouTube, Rohan-Paul-AI, 88 views)
- [(2024 Best AI Paper) AlphaMath Almost Zero: Process Supervision without Process](https://www.youtube.com/watch?v=piSwxwott7o) (YouTube, Paper With Video, 56 views)
- [Grade Every Step, Not Just the Answer | Process Reward Models (Let's Verify Step by Step)](https://www.youtube.com/watch?v=8e2D84wQxZg) (YouTube, Paper Explained, 44 views)
- [GRPO is Secretly a Process Reward Model](https://www.youtube.com/watch?v=W6ZDFAq3nQI) (YouTube, Mayuresh Shilotri, 39 views)
- and 7 more in `vault/research/q-step-rewards-or-final-reward.yaml`
<!-- catalog:generated:end -->
