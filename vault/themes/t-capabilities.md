---
id: t-capabilities
title: What drives better models
visibility: public
---

# What drives better models

Where the gains come from: scale, reasoning at answer time, and what smaller models can do.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## Reading order

1. [[q-scaling-continues]] Is making models bigger still the main way they get better?
2. [[q-reasoning-models]] What changes when a model thinks longer before it answers?
3. [[q-rl-vs-fine-tuning-reasoning]] Does reinforcement learning or supervised fine-tuning do more to improve a model's reasoning?
4. [[q-small-local-models]] When is a small model run on your own machine good enough?
5. [[q-system-or-fine-tune]] When is building a system around a model better than fine-tuning the model itself?
6. [[q-models-world-models]] Do language models build an inner model of the world, and do they need one?
7. [[q-open-models-catch-up]] Can openly released models catch up with the best closed ones?
8. [[q-step-rewards-or-final-reward]] Do models learn to reason better when each step is judged, rather than only the final answer?
9. [[q-why-models-make-things-up]] Why do language models make things up, and can it be fixed?

## How they depend on each other

```mermaid
graph TD
  q_scaling_continues["q-scaling-continues"]
  q_reasoning_models["q-reasoning-models"]
  q_rl_vs_fine_tuning_reasoning["q-rl-vs-fine-tuning-reasoning"]
  q_small_local_models["q-small-local-models"]
  q_system_or_fine_tune["q-system-or-fine-tune"]
  q_models_world_models["q-models-world-models"]
  q_open_models_catch_up["q-open-models-catch-up"]
  q_step_rewards_or_final_reward["q-step-rewards-or-final-reward"]
  q_why_models_make_things_up["q-why-models-make-things-up"]
  q_scaling_continues --> q_reasoning_models
  q_reasoning_models --> q_rl_vs_fine_tuning_reasoning
  q_rl_vs_fine_tuning_reasoning --> q_step_rewards_or_final_reward
```
<!-- catalog:generated:end -->
