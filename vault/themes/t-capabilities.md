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
2. [[q-models-world-models]] Do language models build an inner model of the world, and do they need one?
3. [[q-system-or-fine-tune]] When is building a system around a model better than fine-tuning the model itself?
4. [[q-ai-creativity]] Can AI be truly creative, or does it only remix what people already made?
5. [[q-why-models-make-things-up]] Why do language models make things up, and can it be fixed?
6. [[q-reasoning-models]] What changes when a model thinks longer before it answers?
7. [[q-rl-vs-fine-tuning-reasoning]] Does reinforcement learning or supervised fine-tuning do more to improve a model's reasoning?
8. [[q-open-models-catch-up]] Can openly released models catch up with the best closed ones?
9. [[q-small-local-models]] When is a small model run on your own machine good enough?
10. [[q-learning-after-deployment]] Do AI systems need to keep learning after they are deployed to be useful in real jobs?
11. [[q-skills-transfer-beyond-checkable]] Do skills AI learns on tasks with checkable answers, like code and maths, carry over to open-ended work?
12. [[q-ai-builds-better-ai]] Will AI speed up the building of better AI enough to set off runaway progress?
13. [[q-step-rewards-or-final-reward]] Do models learn to reason better when each step is judged, rather than only the final answer?
14. [[q-physical-ai-lag]] How far will robots and other physical AI lag behind AI that works on screens?
15. [[q-model-made-training-data]] Can models keep improving on data made by other models, or do they still need people to write it?

## How they depend on each other

```mermaid
graph TD
  q_scaling_continues["q-scaling-continues"]
  q_models_world_models["q-models-world-models"]
  q_system_or_fine_tune["q-system-or-fine-tune"]
  q_ai_creativity["q-ai-creativity"]
  q_why_models_make_things_up["q-why-models-make-things-up"]
  q_reasoning_models["q-reasoning-models"]
  q_rl_vs_fine_tuning_reasoning["q-rl-vs-fine-tuning-reasoning"]
  q_open_models_catch_up["q-open-models-catch-up"]
  q_small_local_models["q-small-local-models"]
  q_learning_after_deployment["q-learning-after-deployment"]
  q_skills_transfer_beyond_checkable["q-skills-transfer-beyond-checkable"]
  q_ai_builds_better_ai["q-ai-builds-better-ai"]
  q_step_rewards_or_final_reward["q-step-rewards-or-final-reward"]
  q_physical_ai_lag["q-physical-ai-lag"]
  q_model_made_training_data["q-model-made-training-data"]
  q_scaling_continues --> q_reasoning_models
  q_reasoning_models --> q_rl_vs_fine_tuning_reasoning
  q_open_models_catch_up --> q_small_local_models
  q_rl_vs_fine_tuning_reasoning --> q_skills_transfer_beyond_checkable
  q_skills_transfer_beyond_checkable --> q_ai_builds_better_ai
  q_rl_vs_fine_tuning_reasoning --> q_step_rewards_or_final_reward
  q_scaling_continues --> q_model_made_training_data
```
<!-- catalog:generated:end -->
