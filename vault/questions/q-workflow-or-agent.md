---
id: q-workflow-or-agent
question: When should a task use a fixed, scripted workflow instead of an agent that decides its own steps?
theme: t-agents
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-what-makes-an-agent, reason: the choice only makes sense once you know what separates an agent from a fixed chain of calls}
  - {id: q-agent-reliability, reason: picking an agent over set steps depends on how far agents can be trusted}
asked_by:
  - {source: v-F8NKVhkZZWI, at: 662}
search_terms: [workflow vs agent, when to use ai agents vs workflows, agentic workflow vs autonomous agent]
visibility: public
---

# When should a task use a fixed, scripted workflow instead of an agent that decides its own steps?

A scripted chain of model calls is cheaper and more predictable; an agent that plans its own steps copes with wider problems. Builders keep asking where the line falls.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 23rd of 31** (score 2): 1 separate speaker answers it.
- **Answered here by** 1 speaker: [[sp-sam-bhagwat]].
- **On the web:** not researched yet. Run `/research-questions q-workflow-or-agent`.

## Answers

### Agrees

- [[v-8SUJEqQNClw-04]] Workflows matter more in AI engineering than in ordinary software because model output is non-deterministic, so being able to trace what happened at each step is far more important. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-06]] When one model call over a large medical document misses details, splitting it into one call per symptom is a typical way to recover accuracy by adding structure. (sp-sam-bhagwat)

### Adds nuance

- [[v-8SUJEqQNClw-01]] OpenAI's agent guide closed with a dismissal of workflows that many builders called inaccurate, and coming from a major model provider it confused the agents-versus-workflows debate. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-03]] An agent works like a turn-based game, trading turns with the user and sometimes calling tools, while a workflow is a dependency chain where each step must finish before the next can run. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-05]] Choosing between agents and workflows is a trade-off of power against control: start with an agent's freedom and add fixed structure wherever it goes off the rails. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-07]] Agents and workflows are not rivals but composable: an agent can be a workflow step, a workflow can be an agent's tool, and the real gains come from combining them. (sp-sam-bhagwat)

## Depended on by

_Nothing depends on this yet._
<!-- catalog:generated:end -->
