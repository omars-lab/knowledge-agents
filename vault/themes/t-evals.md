---
id: t-evals
title: Measuring progress
visibility: public
---

# Measuring progress

How we know a model got better, and whether the scores mean what they seem to.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## Reading order

1. [[q-what-counts-as-eval]] What makes a good eval for an AI model?
2. [[q-who-grades-evals]] When should an AI system be graded by another model, by a code check, or by a person?
3. [[q-benchmarks-trusted]] Can public benchmark scores be trusted?
4. [[q-measure-real-work]] How do you measure whether AI helps with real work?
5. [[q-what-counts-as-agi]] What would count as artificial general intelligence?

## How they depend on each other

```mermaid
graph TD
  q_what_counts_as_eval["q-what-counts-as-eval"]
  q_who_grades_evals["q-who-grades-evals"]
  q_benchmarks_trusted["q-benchmarks-trusted"]
  q_measure_real_work["q-measure-real-work"]
  q_what_counts_as_agi["q-what-counts-as-agi"]
  q_what_counts_as_eval --> q_who_grades_evals
  q_what_counts_as_eval --> q_benchmarks_trusted
  q_what_counts_as_eval --> q_measure_real_work
  q_benchmarks_trusted --> q_measure_real_work
  q_what_counts_as_eval --> q_what_counts_as_agi
```
<!-- catalog:generated:end -->
