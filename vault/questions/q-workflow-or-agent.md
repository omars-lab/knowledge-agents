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

- **Rank 33rd of 59** (score 24): 8 separate speakers answer it; contested: 6 agree, 1 disagree; answered by a source from the last 90 days of the catalog; discussed in 22 web links (YouTube 11, Hacker News 10, arXiv 1); discussed on the web in the year before it was researched.
- **Answered here by** 8 speakers: [[sp-alexander-darby]], [[sp-george-he]], [[sp-leonie-monigatti]], [[sp-luke-alvoeiro]], [[sp-marah-abdin]], [[sp-michael-ryan]], [[sp-sabrina-ramonov]], [[sp-sam-bhagwat]].
- **On the web** (checked 2026-12-02): 22 relevant links: Hacker News 10, arXiv 1, YouTube 11. First seen Oct 2024, last seen Jul 2026.
- **Where it comes up most:** Hacker News (10), IBM Technology (2), arXiv cs.SE (1), KodeKloud (1).
- **What the links do:** 1 ask it, 8 discuss it, 13 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-8SUJEqQNClw-04]] Workflows matter more in AI engineering than in ordinary software because model output is non-deterministic, so being able to trace what happened at each step is far more important. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-06]] When one model call over a large medical document misses details, splitting it into one call per symptom is a typical way to recover accuracy by adding structure. (sp-sam-bhagwat)
- [[v-fKfwYXFJbKI-08]] A 'least dynamism' principle should pair with least privilege: many agent problems need far less autonomy than teams default to, and some can be fully deterministic workflows. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-15]] Wrapping agents in classic deterministic workflow orchestration yields one trace per user input, making behaviour far easier to follow and secure than scattered per-agent traces, a better fit for many enterprise workflows. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-16]] Teams are biased toward highly dynamic agent designs because they feel impressive, and giving such systems open-ended compute makes 'denial of wallet' attacks that run up costs easier than ever. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-18]] Common fan-out research pipelines, splitting a plan into parallel searches and merging results, need no dynamism and can simply run as a parallel DAG in a tool like Airflow. (sp-alexander-darby)

### Disagrees

- [[v-X4w2Pkz5tDY-11]] Rather than hard-coding a choice between vector search and file search, give the agent both kinds of tools and let it use semantic search to narrow scope, then grep and read files to ground answers. (sp-george-he)

### Adds nuance

- [[v-8SUJEqQNClw-01]] OpenAI's agent guide closed with a dismissal of workflows that many builders called inaccurate, and coming from a major model provider it confused the agents-versus-workflows debate. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-03]] An agent works like a turn-based game, trading turns with the user and sometimes calling tools, while a workflow is a dependency chain where each step must finish before the next can run. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-05]] Choosing between agents and workflows is a trade-off of power against control: start with an agent's freedom and add fixed structure wherever it goes off the rails. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-07]] Agents and workflows are not rivals but composable: an agent can be a workflow step, a workflow can be an agent's tool, and the real gains come from combining them. (sp-sam-bhagwat)
- [[v-KhYifX22yhE-08]] In their data-generation system, orchestrator models police the generating agents, rewrite instructions and choose which agent runs next, with a supervisor above holding a global view. (sp-marah-abdin)
- [[v-TlX_ft_PQIM-11]] Today a coding agent such as Claude Code usually has to be told to launch sub-agents; models choosing on their own when to spawn helpers is a likely but not yet reached direction. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-19]] For a sequential pipeline like MetaGPT's role-based software team, a modern single agent holding all the tools and following the defined workflow would likely work better than splitting roles across agents. (sp-michael-ryan)
- [[v-fKfwYXFJbKI-05]] Production agents rarely stay a simple loop: with sub-agents, agent-to-agent calls and tools there are many inputs to validate and outputs steering a dynamic control flow, which makes securing them hard in practice. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-09]] Where one step truly needs dynamic behaviour, it can be wrapped inside a deterministic workflow, which makes the whole system predictable and easier to secure. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-17]] A plan, iterate and critic loop is powerful but may cycle many times and make many model calls; per-agent callbacks capping calls, like API rate limits, mitigate the cost risk. (sp-alexander-darby)
- [[v-ow1we5PzK-o-10]] Running many coding agents in parallel failed in practice: they overwrote each other's changes, duplicated work and made clashing design choices, so coordination costs ate the speedup while burning tokens. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-17]] The deterministic code should stay thin, handling only bookkeeping like running validation and blocking progress on unresolved handoff issues, while the models supply the judgment and strategy. (sp-luke-alvoeiro)
- [[v-xqcl9dAAkC0-01]] Hardcoded multi-step automations, whether called RPA in enterprises or workflow automation in small firms, are slow to build, fragile, and need lots of repeated logic to cover every edge case. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-02]] With an agent you connect tools once and state the goal in plain language; it plans which actions to take and in what order, and recovers from errors without every case being coded by hand. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-03]] In the speaker's support setup, cancelling a Stripe subscription and refunding the last charge took one natural-language call to an agent, where a traditional workflow needs several chained steps. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-04]] Because an API like Stripe's allows many combinations of actions, fixed workflows force developers to hardcode each path and handle edge cases manually, a weakness that grows with every new combination. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-05]] Once a set of API tools is attached, a single agent covered all three support cases that needed separate hardcoded workflows, plus other requests those same tools make possible. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-06]] Given a task and a toolset, the agent itself chose which steps made sense and used only the relevant tools, so the builder no longer had to stitch together branching paths by hand. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-13]] The more business services and API endpoints an agent can use, the more action combinations exist, which makes an agent that picks among them more valuable than building every path by hand. (sp-sabrina-ramonov)
- [[v-ynJyIKwjonM-13]] When you don't yet know how an agent will query, start with a general-purpose tool, log its behavior, and build a specialized tool where it keeps needing four or five calls per question or repeats a pattern. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-15]] Despite repeated claims it is dead, plain single-step retrieval remains effective for many uses; how to route between it and slower agentic retrieval is unclear and may itself need agent-like logic. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-16]] Patching each agent mistake with another line of instructions works for a demo but does not scale, since every new edge case adds more documentation to the prompt. (sp-leonie-monigatti)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-02 for: "workflow vs agent", "when to use ai agents vs workflows", "agentic workflow vs autonomous agent".

### Asked

- [Ask HN: Workflow Automation vs AI Agents?](https://news.ycombinator.com/item?id=48943616) (Hacker News, Jul 2026, 2 points)

### Discussed

- [AI Agents, Clearly Explained](https://www.youtube.com/watch?v=FwOTs4UxQS4) (YouTube, Jeff Su, 5,883,815 views)
- [Agentic AI Frameworks Explained: Workflows, Multi-Agent, & Production](https://www.youtube.com/watch?v=ZVPlLaehjLk) (YouTube, IBM Technology, 161,205 views)
- [4 Types of AI Agent Loops: From Human-Led to Autonomous](https://www.youtube.com/watch?v=4LINhsEZEDI) (YouTube, IBM Technology, 86,279 views)
- [AI Agents vs Workflows: What Changed (2026)](https://www.youtube.com/watch?v=BrLU6BS_JFo) (YouTube, KodeKloud, 8,565 views)
- [AI Agents vs Workflows (Why Prompts Aren’t Enough) | Intellipaat](https://www.youtube.com/watch?v=elJZVER0Mrs) (YouTube, Intellipaat, 3,039 views)
- [Should I Use a Framework to Build an Agent? Code vs. LangGraph vs. Workflows](https://news.ycombinator.com/item?id=41722243) (Hacker News, Oct 2024, 21 points)
- [AI Agents ≠ Zapier–A Better Mental Model](https://news.ycombinator.com/item?id=44513372) (Hacker News, Jul 2025, 4 points)
- [The Spectrum Between AI Agents and Workflows](https://news.ycombinator.com/item?id=46645515) (Hacker News, Jan 2026, 2 points)

### Answered

- [Agentic AI: Workflows vs. agents](https://www.youtube.com/watch?v=Qd6anWv0mv0) (YouTube, Google Cloud Tech, 141,097 views)
- [When to use the New Agents vs A workflow with AI](https://www.youtube.com/watch?v=P5x0nsY8hCg) (YouTube, n8n, 39,477 views)
- [AI Agents vs. workflows, clearly explained with realistic examples](https://www.youtube.com/watch?v=0jg2g3sNvgw) (YouTube, Mastra, 18,877 views)
- [(EXPLAINED🍄) AI Agents vs. Workflows](https://www.youtube.com/watch?v=xqcl9dAAkC0) (YouTube, Sabrina Ramonov 🍄, 11,308 views)
- [What is the difference between an AI Agent and a workflow or automation?](https://www.youtube.com/watch?v=oljMLkNcWvY) (YouTube, CharlieCowanAI, 3,191 views)
- [AI Agents vs Workflows: Which One Should You Actually USE?](https://www.youtube.com/watch?v=6uHEmk3VaQQ) (YouTube, TechyTacos, 619 views)
- [Building an internal agent: Code-driven vs. LLM-driven workflows](https://news.ycombinator.com/item?id=46456682) (Hacker News, Jan 2026, 75 points)
- [Agents vs. Workflows: The Framework Founders Need](https://news.ycombinator.com/item?id=46949001) (Hacker News, Feb 2026, 4 points)
- and 5 more in `vault/research/q-workflow-or-agent.yaml`
<!-- catalog:generated:end -->
