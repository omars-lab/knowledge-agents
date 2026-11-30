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

## How they depend on each other

```mermaid
graph TD
  q_scaling_continues["q-scaling-continues"]
  q_reasoning_models["q-reasoning-models"]
  q_rl_vs_fine_tuning_reasoning["q-rl-vs-fine-tuning-reasoning"]
  q_small_local_models["q-small-local-models"]
  q_scaling_continues --> q_reasoning_models
  q_reasoning_models --> q_rl_vs_fine_tuning_reasoning
```
<!-- catalog:generated:end -->
