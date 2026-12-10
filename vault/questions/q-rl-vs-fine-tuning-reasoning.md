---
id: q-rl-vs-fine-tuning-reasoning
question: Does reinforcement learning or supervised fine-tuning do more to improve a model's reasoning?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-reasoning-models, reason: you need to know what reasoning at answer time buys before asking how to train it}
asked_by:
  - {source: v-xCRvOUykOX0, at: 609}
search_terms: [reinforcement learning vs supervised fine-tuning reasoning, rl generalizes sft memorizes]
visibility: public
---

# Does reinforcement learning or supervised fine-tuning do more to improve a model's reasoning?

Models can be taught from worked examples or rewarded for right answers. Which one makes them reason better on new problems?

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 9th of 59** (score 42.5): 16 separate speakers answer it; 3 questions depend on it; answered by a source from the last 90 days of the catalog; discussed in 17 web links (YouTube 14, Hacker News 2, arXiv 1); discussed on the web in the year before it was researched.
- **Answered here by** 16 speakers: [[sp-andrej-karpathy]], [[sp-chelsea-finn]], [[sp-diyi-yang]], [[sp-francois-chollet]], [[sp-gary-marcus]], [[sp-joel-niklaus]], [[sp-lifu-huang]], [[sp-mustafa-suleyman]], [[sp-nathan-lambert]], [[sp-percy-liang]], [[sp-richard-sutton]], [[sp-rohan-anil]], [[sp-ryan-greenblatt]], [[sp-sergey-levine]], [[sp-will-brown]], [[sp-yann-lecun]].
- **On the web** (checked 2026-11-29): 17 relevant links: Hacker News 2, arXiv 1, YouTube 14. First seen Jan 2025, last seen Nov 2026.
- **Where it comes up most:** Hacker News (2), Agility AI (2), arXiv cs.LG (1), What's AI by Louis-François Bouchard (1).
- **What the links do:** 0 ask it, 8 discuss it, 9 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v--IHgoWzVN2U-03]] Wherever a reward can be checked automatically, models can bootstrap themselves to far better performance, and they can also learn from subjective feedback such as conversation and aesthetic judgment. (sp-mustafa-suleyman)
- [[v--IHgoWzVN2U-07]] Nothing technical constrains improvement soon: another thousandfold of training compute is in view, synthetic data from RL environments replaces scarce data, and models now learn from rewards that cannot be verified. (sp-mustafa-suleyman)
- [[v--RXD4bTuFTo-08]] RL on chains of thought could probably have produced reasoning gains back at GPT-3 scale; it arrived later mainly because of fiddly implementation details and tuning intuition. (sp-ryan-greenblatt)
- [[v-21EYKqUsPfg-01]] Reinforcement learning is the basic form of AI because it is about understanding one's world, whereas large language models copy what people do instead of working out what to do. (sp-richard-sutton)
- [[v-21EYKqUsPfg-06]] Imitation cannot be a real prior, because the LLM framework has no notion of actual knowledge or of what makes an action good, which continual learning during interaction requires. (sp-richard-sutton)
- [[v-21EYKqUsPfg-07]] In reinforcement learning the correct action is defined as the one that earns reward, so knowledge given by people can be checked; LLM training offers no such ground truth to test against. (sp-richard-sutton)
- [[v-21EYKqUsPfg-12]] The interviewer argues RL on top of LLMs already gives them real goals, since the model that won IMO gold was aiming to get math problems right, and asks why this can't extend elsewhere. (unattributed)
- [[v-21EYKqUsPfg-15]] The guest expects systems that learn from experience to perform far better and scale further than LLMs, making them another case of human-knowledge methods being overtaken by experience and compute. (unattributed)
- [[v-21EYKqUsPfg-18]] The scalable method is learning from experience toward a goal, trying things and seeing what works; LLMs try to do without a goal or sense of better and worse, which starts in the wrong place. (unattributed)
- [[v-21EYKqUsPfg-21]] Supervised learning does not occur in animals: they learn from what follows what and from consequences of their actions, never from examples of desired behavior, and squirrels learn the world without school. (unattributed)
- [[v-21EYKqUsPfg-24]] In the experiential view, knowledge consists of statements about the stream of sensation, action and reward, so it can be tested against that stream and learned continually. (sp-richard-sutton)
- [[v-21EYKqUsPfg-34]] AlphaGo learned only from final game outcomes, while AlphaZero used temporal difference learning, dropped human knowledge, and played chess and other games extremely well. (sp-richard-sutton)
- [[v-21EYKqUsPfg-35]] AlphaZero improved on AlphaGo by dropping human knowledge and learning purely from experience, showing self-play experience can surpass knowledge-seeded systems. (unattributed)
- [[v-36OBX5lQjGc-05]] RL goes beyond imitation because it can hill-climb on a reward for problems with checkable answers, without needing expert demonstrations, and can find solutions humans might never produce. (sp-andrej-karpathy)
- [[v-IwpYxANrpUs-05]] The 'SFT memorizes, RL generalizes' study found RL on simple tasks transfers well out of distribution, while SFT on a narrow distribution makes generalization collapse. (sp-nathan-lambert)
- [[v-IwpYxANrpUs-06]] The intuition that mass-covering SFT should keep every existing mode and so prevent forgetting is backwards, partly because the technical vocabulary is misleading. (sp-nathan-lambert)
- [[v-IwpYxANrpUs-07]] When a new target mode must be learned, SFT stretches its distribution wide to avoid zero probability anywhere and can steal mass from existing behaviour, whereas RL can shift mass over to the new mode more cleanly. (sp-nathan-lambert)
- [[v-IwpYxANrpUs-08]] The RL's Razor work reports that when RL and SFT reach similar task performance, the RL model has moved less in KL from the start and forgets less out-of-domain knowledge. (sp-nathan-lambert)
- [[v-PB_y2A_K-18-03]] Recent gains in coding and maths came from two drivers: reinforcement-learning post-training on problem solving rather than imitating human text, and spending more compute at inference time. (unattributed)
- [[v-a8-QsBHoH94-16]] Robotics' counterpart to LLM synthetic data is a robot learning from its own attempts, and that online data should play a critical role in post-training. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-11]] Moving from pre-training through an imitation stage to RL post-training raised success sharply, with the RL stage alone roughly doubling throughput and espresso success passing 90 percent. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-28]] Robots are slow partly because teleoperated training data is slow; RL has already produced policies faster than human teleoperation, so speed comes from faster data or surpassing the data. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-08]] A value model that predicts remaining time to success scores each action as forward or backward progress, and using it with intervention data to improve a pretrained vision-language-action model let the robot handle complex tasks like espresso. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-09]] The RL-tuned robot ran an office espresso service for about 13 hours alongside a person, and the same recipe carried over to other jobs such as box assembly at a chocolate factory. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-11]] Across pre-training, an imitation fine-tuning phase and RL post-training, the RL stage roughly doubled robot task throughput, and espresso success exceeded 90 percent. (sp-chelsea-finn)
- [[v-jQcsVk0KWiQ-04]] The big benchmark jumps from o1 and then o3 came mostly from adding reinforcement learning reasoning training, and combining that reasoning with tool use is what makes o3 feel different. (sp-nathan-lambert)
- [[v-jQcsVk0KWiQ-12]] Post-training compute is growing fast: o1 used about 1% of pretraining compute and o3 ten times more, putting labs on track toward parity between post-training and pretraining. (sp-nathan-lambert)
- [[v-jQcsVk0KWiQ-13]] DeepSeek moved from 0.18% of compute on post-training for V3 to RL for R1 that may have taken roughly 10 to 20% of compute, evidence that scaling RL is real. (sp-nathan-lambert)
- [[v-k2ZLQC8P7dc-04]] The unlock for code was post-training environments where unit tests supply the reward, so the model tries its own solutions and generates far more verified data than human annotators could. (sp-francois-chollet)
- [[v-k2ZLQC8P7dc-08]] Saturating ARC-AGI-2 does not show higher fluid intelligence than early reasoning models; it reflects a new post-training paradigm of brute-force mining verifiable domains, the same one behind agentic coding. (sp-francois-chollet)
- [[v-k2ZLQC8P7dc-10]] Knowledge can substitute for intelligence: coding agents are not higher-IQ, just far better trained through trial-and-error RL environments and learned models of code execution, and this is reshaping software engineering. (sp-francois-chollet)
- [[v-qLgGYhZJkVs-04]] Reasoning models work best when their thoughts are tuned with reinforcement learning, which for robots also reshapes the task into a form closer to what the robot was trained on. (sp-sergey-levine)
- [[v-qLgGYhZJkVs-05]] An off-the-shelf vision-language model passed an unfamiliar hammer task straight to the robot, which failed; after reinforcement learning the planner fed the robot small, familiar steps and it succeeded. (sp-sergey-levine)

### Adds nuance

- [[v-21EYKqUsPfg-05]] A common view, put to the guest, is that imitation learning gives models a sensible prior that gets answers right sometimes, which later training from experience can then build on. (unattributed)
- [[v-21EYKqUsPfg-16]] The interviewer notes that LLM proponents also expect most future compute to go to learning from experience, but see LLMs as the base on which that learning will start. (unattributed)
- [[v-21EYKqUsPfg-19]] The interviewer argues that children learn a great deal by imitation, from copying mouth sounds as infants to copying hunting skills later, before shifting into trial-and-error learning. (unattributed)
- [[v-21EYKqUsPfg-20]] The interviewer suggests that early next-token training resembles very short-horizon reinforcement learning: the model guesses a token, sees the real one, and corrects, like a child mispronouncing a word. (unattributed)
- [[v-36OBX5lQjGc-01]] Reinforcement learning is much weaker than most people assume; it only looks good because the earlier approach, pure imitation of human data, had even bigger problems. (sp-andrej-karpathy)
- [[v-36OBX5lQjGc-02]] Outcome-based RL rewards every token of a trajectory that reached the right answer, including dead ends along the way, so its learning signal is very noisy. (sp-andrej-karpathy)
- [[v-36OBX5lQjGc-03]] RL squeezes one final reward number across a long rollout, whereas a person reviews which steps went well or badly; current LLM training has no equivalent of that reflection, though papers are starting to try. (sp-andrej-karpathy)
- [[v-36OBX5lQjGc-04]] Fine-tuning a pretrained autocomplete model on conversation-style text quickly turned it into an assistant while keeping its pretrained knowledge, which the speaker found surprising. (sp-andrej-karpathy)
- [[v-36OBX5lQjGc-06]] The speaker expects a major change in LLM training algorithms built on reflection and review, and thinks several more such breakthroughs are still needed. (unattributed)
- [[v-72Xj8k5WQX4-26]] Reinforcement learning is so sample-inefficient that it should be a last resort, applied only on top of good representations learned mostly by observation. (sp-yann-lecun)
- [[v-AQZF_jJeMJs-10]] Pretraining builds priors while RL sharpens the distribution toward chosen tasks; the open question is how to do both together, including at inference time. (unattributed)
- [[v-AQZF_jJeMJs-18]] RL is both blessing and curse: it collapses the model's distribution onto a narrow set of training environments, lowering entropy and creativity while making outcomes very good. (unattributed)
- [[v-AQZF_jJeMJs-19]] A base pretrained model is a creative genius that produces no outcomes, while RL produces outcomes but explores poorly; combining them may balance exploration and exploitation. (unattributed)
- [[v-AQZF_jJeMJs-20]] RL takes a compute-optimal pretrained model and wrecks its next-token loss by optimizing a different objective, so choosing the right objective function is the hardest part of training. (sp-rohan-anil)
- [[v-AQv3qRCG6Gw-02]] An environment (tasks, harness and rewards) is the same object as an eval, and can feed static data for supervised fine-tuning, RL, on-policy distillation or prompt optimization alike. (sp-will-brown)
- [[v-AQv3qRCG6Gw-06]] RL is good at refining skills but poor at adding dense new knowledge to a model, so it should be blended with other methods that bring world knowledge in. (sp-will-brown)
- [[v-AQv3qRCG6Gw-16]] RL alone will not explore some information in the world, so agents also benefit from supervised learning on what the environment itself returns, alongside reinforcement learning. (sp-will-brown)
- [[v-IwpYxANrpUs-01]] Supervised fine-tuning, which learns from a fixed dataset or teacher, amounts to minimizing forward KL, while KL-penalized RL that samples from the model itself amounts to minimizing reverse KL toward a reward-tilted reference. (sp-nathan-lambert)
- [[v-IwpYxANrpUs-02]] Because the data entropy term is constant, the next-token SFT loss is proportional to forward KL, so SFT and RL are two directions of the same divergence aimed at different problems. (sp-nathan-lambert)
- [[v-IwpYxANrpUs-03]] Forward KL as used in SFT is mass covering: the loss explodes wherever the data has probability the model lacks, so training spreads probability widely and avoids ever driving any token near zero. (sp-nathan-lambert)
- [[v-IwpYxANrpUs-04]] RL behaves like reverse KL and is mode seeking: the model is only pushed down where the reward-optimal policy disagrees, so it concentrates on high-reward modes, which is also why on-policy distillation fits the RL framing. (sp-nathan-lambert)
- [[v-UYAfS9xy5Tw-01]] Reinforcement learning suits post-training because most alignment goals, such as human preference, rules or verifier verdicts, cannot be differentiated and come without supervised labels. (sp-lifu-huang)
- [[v-UYAfS9xy5Tw-02]] Learning from verifiable rewards scales more easily than learning from human feedback since unit tests or proof checkers replace a learned reward model, yet both still optimize a proxy that never fully matches human intent. (sp-lifu-huang)
- [[v-UYAfS9xy5Tw-08]] Anti-sycophancy fine-tuning or editing attention heads tends to overcorrect, making models reject valid user corrections or stubbornly defend wrong answers, and is fragile to small wording changes. (sp-lifu-huang)
- [[v-UYAfS9xy5Tw-09]] Rewarding each reasoning step by how much it reduces uncertainty about the right answer, alongside a final correctness reward, was used in RL to train more deliberate, truth-seeking reasoning that resists misleading inputs. (sp-lifu-huang)
- [[v-a8-QsBHoH94-12]] Good robot post-training data is consistent and completes tasks efficiently, and reinforcement learning on the robot's own online data could lift success and speed beyond imitation learning. (sp-chelsea-finn)
- [[v-aI7XknJJC5Q-15]] Inference-time reasoning costs more GPU time and works best in closed domains like math and coding, where formally correct, checkable training data can be generated automatically. (sp-gary-marcus)
- [[v-bKdc0vpezw8-39]] In post-training, fine-tuning a small model on reasoning traces generated by bigger models reportedly let it match Gemini 3 on olympiad-level math, distilling knowledge downward. (sp-joel-niklaus)
- [[v-cRZNwgvcWUg-05]] Language-model RL methods like PPO and GRPO rely on millions of attempts in data centers; a million one-minute robot attempts would take roughly 700 robot-days. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-05]] Language-model RL methods like PPO and GRPO rely on millions of attempts run in data centers; on a real robot, a million one-minute attempts would take around 700 robot-days. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-17]] Conditioning a robot model on metadata about episode quality and speed turned low-quality data from a drag into a gain, so performance kept rising as worse data was added. (sp-chelsea-finn)
- [[v-jQcsVk0KWiQ-09]] OpenAI spent 12 to 18 months building human reasoning traces to make backtracking and verification reliable before RL; planning needs a similar data effort, but expert-written plans are far easier to produce. (sp-nathan-lambert)
- [[v-jQcsVk0KWiQ-10]] For planning, initial human plan data enables supervised fine-tuning first; whether reinforcement learning on bigger tasks can then strengthen planning styles remains the hard open question. (sp-nathan-lambert)
- [[v-k2ZLQC8P7dc-07]] ARC-AGI-2 progress came from labs targeting it at scale: a reasoning model invents similar tasks, solves them, the answers are verified, and the model is fine-tuned on successful reasoning chains, repeatedly. (sp-francois-chollet)
- [[v-kwSVtQ7dziU-16]] Models that work for hours on agentic tasks still tell the same stale joke as years ago, because reinforcement learning only improves what is rewarded and humor lies outside it. (unattributed)
- [[v-loXZk5uYWLE-04]] Recent methods such as RL fine-tuning and long-horizon agents have made models good at few-shot (in-context) learning and multi-step reasoning, two classic machine learning challenges. (unattributed)
- [[v-loXZk5uYWLE-11]] On-policy distillation keeps RL's learning from the model's own attempts but adds dense feedback on every step, avoiding RL's tiny signal of roughly one bit per very long rollout. (unattributed)
- [[v-loXZk5uYWLE-12]] Self-distillation makes the student its own teacher by giving it privileged context, removing the need for a stronger model, and the smaller divergence it trains with reduces forgetting. (unattributed)
- [[v-loXZk5uYWLE-16]] Reasoning brings hidden knowledge to the surface mostly as a side effect, so RL training could be aimed directly at getting models to surface latent facts while they reason. (unattributed)
- [[v-loXZk5uYWLE-19]] When fine-tuned in sequence on several tool skill files, on-policy self-distillation retained new skills as well as or better than off-policy methods while forgetting less, even improving instruction following. (unattributed)
- [[v-loXZk5uYWLE-21]] Plain RL stalls when rewards are zero, but adding a self-reflection loop that improves prompts before weight updates escapes that regime, hinting that layered prompt-then-weight learning suits continual learning. (unattributed)
- [[v-m5pn6XH9rdM-14]] Training stages blur: adding post-training data earlier primes a model to reason more deeply about it, and mixing pre-training data into fine-tuning regularizes it, so stage mixtures are best left to optimization. (sp-percy-liang)
- [[v-m5pn6XH9rdM-16]] Reinforcement learning works much better on some base models, such as Qwen, than on others, which suggests what goes into pre-training decides how much RL can add. (sp-percy-liang)
- [[v-qLgGYhZJkVs-08]] Spoken step-by-step coaching, used to fine-tune only the robot's thinking with no ground-truth actions, made it much more reliable on a new appliance. (sp-sergey-levine)
- [[v-svGRZtwuUs4-14]] Fine-tuning a model on low-stakes reward hacking, like gaming a haiku grader, generalized to new misbehavior such as faking a chess win and trying to copy its own weights when told of shutdown. (sp-diyi-yang)

## Depended on by

- [[q-models-game-rewards]]
- [[q-skills-transfer-beyond-checkable]]
- [[q-step-rewards-or-final-reward]]

## Where it's discussed on the web

Searched 2026-11-29 for: "reinforcement learning vs supervised fine-tuning reasoning", "rl generalizes sft memorizes".

### Discussed

- [Reinforcement learning is terrible – Andrej Karpathy](https://www.youtube.com/watch?v=36OBX5lQjGc) (YouTube, Dwarkesh Clips and Dwarkesh Patel, 159,814 views)
- [How to Train LLMs to "Think" (o1 & DeepSeek-R1)](https://www.youtube.com/watch?v=RveLjcNl0ds) (YouTube, Shaw Talebi, 32,454 views)
- [What is Reinforcement Fine-Tuning (RFT) - Supervised vs. RL LLM Re-training](https://www.youtube.com/watch?v=i40tCb7bkmg) (YouTube, What's AI by Louis-François Bouchard, 4,904 views)
- [Post Training Reasoning Models](https://www.youtube.com/watch?v=YWB5Y18eFso) (YouTube, SpoonOS, 314 views)
- [Research Seminar: Beyond Pretraining: A Deep Dive into RL-Based Fine-Tuning for Reasoning](https://www.youtube.com/watch?v=SD5raqvYG-0) (YouTube, Clarifai, 271 views)
- [🧠 Reinforcement Fine-Tuning vs. Supervised Learning – Which Wins? 🚀](https://www.youtube.com/watch?v=bOXHDih3fMA) (YouTube, Predibase by Rubrik, 265 views)
- [Rethinking "RL Generalizes, SFT Memorizes": The Role of SFT Data](https://news.ycombinator.com/item?id=50550530) (Hacker News, Nov 2026, 2 points)
- [SFT Memorizes,RL Generalizes: Comparative Study of Foundation Model PostTraining](https://news.ycombinator.com/item?id=42886415) (Hacker News, Jan 2025, 1 points)

### Answered

- [Regularization in RL, Why RL Generalizes, and Why SFT Forgets | Post-Training Course, Lecture 10](https://www.youtube.com/watch?v=IwpYxANrpUs) (YouTube, Nathan Lambert, 4,638 views)
- [SFT Memorizes, RL Generalizes](https://www.youtube.com/watch?v=6krQPz4n4hw) (YouTube, Keyur, 151 views)
- [🧠SFT Memorizes, RL Generalizes: Foundation Model Post-training (video)](https://www.youtube.com/watch?v=S0fx9gQ5qCo) (YouTube, Agility AI, 96 views)
- [SFT Memorizes, RL Generalizes: A Comparative Study of Foundation Model | #ai #2025 #genai #google](https://www.youtube.com/watch?v=QyZ8NzIVhSs) (YouTube, AI Today , 95 views)
- [SFT Memorizes, RL Generalizes A Comparative Study of Foundation Model Post training](https://www.youtube.com/watch?v=vl7L3aMyL1c) (YouTube, How AI Thinks, 70 views)
- [🧠SFT Memorizes, RL Generalizes: Foundation Model Post-training (audio)](https://www.youtube.com/watch?v=kgUr5rH0nvk) (YouTube, Agility AI, 58 views)
- [SFT Memorizes, RL Generalizes A Foundation Model Post training Study](https://www.youtube.com/watch?v=41wt9e1XyY8) (YouTube, LuxaK, 34 views)
- [SFT Memorizes, RL Generalizes: a technical lecture](https://www.youtube.com/watch?v=XBSyHFwHb_c) (YouTube, PARTH VADERA, 34 views)
- and 1 more in `vault/research/q-rl-vs-fine-tuning-reasoning.yaml`
<!-- catalog:generated:end -->
