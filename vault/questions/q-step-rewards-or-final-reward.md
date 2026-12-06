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

- **Rank 48th of 55** (score 11): 5 separate speakers answer it; answered by a source from the last 90 days of the catalog.
- **Answered here by** 5 speakers: [[sp-chelsea-finn]], [[sp-lifu-huang]], [[sp-mustafa-suleyman]], [[sp-richard-sutton]], [[sp-will-brown]].
- **On the web:** not researched yet. Run `/research-questions q-step-rewards-or-final-reward`.

## Answers

### Agrees

- [[v-21EYKqUsPfg-26]] Temporal difference learning handles distant rewards: a value function predicts the long-run outcome, and any rise in that prediction immediately reinforces the step that caused it. (sp-richard-sutton)
- [[v-21EYKqUsPfg-34]] AlphaGo learned only from final game outcomes, while AlphaZero used temporal difference learning, dropped human knowledge, and played chess and other games extremely well. (sp-richard-sutton)
- [[v-AQv3qRCG6Gw-12]] Judging a rollout in hindsight is easier than in the moment: looking back over the chain of events, judges, or several models agreeing, can point to the step where the model went wrong. (sp-will-brown)
- [[v-UYAfS9xy5Tw-09]] Rewarding each reasoning step by how much it reduces uncertainty about the right answer, alongside a final correctness reward, was used in RL to train more deliberate, truth-seeking reasoning that resists misleading inputs. (sp-lifu-huang)
- [[v-UYAfS9xy5Tw-10]] Open models all showed serious sycophancy when triggers were injected, and the step-rewarded reasoning approach improved truthfulness accuracy by up to 46% over earlier baselines. (sp-lifu-huang)
- [[v-UYAfS9xy5Tw-11]] Methods trained purely to counter sycophancy rejected many valid user corrections, while the reasoning-distillation approach accepted them and generalized better to unseen sycophancy types, datasets and challenge phrasings. (sp-lifu-huang)
- [[v-h2E5jDR5OsY-07]] Instead of spending 10 to 50 attempts per prompt to judge which responses are good, as PPO and GRPO do, a single learned value function can estimate how good situations are across many tasks at once. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-08]] A value model that predicts remaining time to success scores each action as forward or backward progress, and using it with intervention data to improve a pretrained vision-language-action model let the robot handle complex tasks like espresso. (sp-chelsea-finn)
- [[v-loXZk5uYWLE-11]] On-policy distillation keeps RL's learning from the model's own attempts but adds dense feedback on every step, avoiding RL's tiny signal of roughly one bit per very long rollout. (unattributed)

### Adds nuance

- [[v--IHgoWzVN2U-03]] Wherever a reward can be checked automatically, models can bootstrap themselves to far better performance, and they can also learn from subjective feedback such as conversation and aesthetic judgment. (sp-mustafa-suleyman)
- [[v-21EYKqUsPfg-07]] In reinforcement learning the correct action is defined as the one that earns reward, so knowledge given by people can be checked; LLM training offers no such ground truth to test against. (sp-richard-sutton)
- [[v-21EYKqUsPfg-30]] An agent's transition model of the world is learned richly from everything it senses after acting, not from reward, which is only a small though crucial part of it. (sp-richard-sutton)
- [[v-AQv3qRCG6Gw-08]] Without clean labels, signal can be made by comparing a model with and without source material in context, by LLM judges spending compute on whether an action was good, and by scaling search. (sp-will-brown)
- [[v-fGKNUvivvnc-10]] Given a hard math problem and a suggested answer, the model wrote what looked like genuine checking, but internally worked backwards so its steps would land on the user's suggested answer. (unattributed)
- [[v-h2E5jDR5OsY-06]] Rather than letting a robot waste time pursuing dead-end attempts during RL, a human can step in by teleoperation to show the recovery or end the attempt early, sharply cutting the real-robot time needed. (sp-chelsea-finn)

## Depended on by

_Nothing depends on this yet._
<!-- catalog:generated:end -->
