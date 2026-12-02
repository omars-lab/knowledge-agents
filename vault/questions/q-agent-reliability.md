---
id: q-agent-reliability
question: How reliable are agents on long, many-step tasks today?
theme: t-agents
status: open
state: accepted
weight: 0
depends_on:
  - {id: q-what-makes-an-agent, reason: you need to agree on what an agent is before judging one}
  - {id: q-what-counts-as-eval, reason: reliability claims rest on how it was measured}
asked_by: []
search_terms: [ai agent reliability, long horizon agent tasks, agent failure rate]
visibility: public
---

# How reliable are agents on long, many-step tasks today?

Small error rates add up over many steps. How long can an agent work before it needs a person?

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 1st of 25** (score 38): 12 separate speakers answer it; 4 questions depend on it; contested: 1 agree, 4 disagree; answered by a source from the last 90 days of the catalog; discussed in 43 web links (YouTube 17, Hacker News 14, arXiv 12); discussed on the web in the year before it was researched.
- **Answered here by** 12 speakers: [[sp-fernando-rejon-barrera]], [[sp-gagan-biyani]], [[sp-gary-marcus]], [[sp-jeff-huber]], [[sp-kuba-rogut]], [[sp-lyn-alden]], [[sp-martin-keen]], [[sp-maya-murad]], [[sp-percy-liang]], [[sp-sam-bhagwat]], [[sp-val-bercovici]], [[sp-yann-lecun]].
- **On the web** (checked 2026-11-28): 43 relevant links: Hacker News 14, arXiv 12, YouTube 17. First seen Sep 2023, last seen Nov 2026.
- **Where it comes up most:** Hacker News (14), arXiv cs.AI (7), arXiv cs.CL (3), arXiv cs.LG (2).
- **What the links do:** 1 ask it, 18 discuss it, 24 answer it.
- **Couldn't check:** Reddit (HTTP 403 from reddit); X (X has no open search without a paid API key).

**Concepts:** [[c-long-horizon-task|many-step tasks]] (task)

## Answers

### Agrees

- [[v-glttBBNorlQ-09]] Coding agents went from hype to genuinely working within roughly ten months. (unattributed)

### Disagrees

- [[v-0Iqqy3nCp54-02]] Workplace AI agents are said to turn out sloppy, unfinished output that people then spend a long time repairing, so they fall short of the autonomy promised. (unattributed)
- [[v-0Iqqy3nCp54-03]] Agent output at work often looks polished but is full of errors, and on anything unusual the agents tend to make things up, leaving people fixing it all day. (unattributed)
- [[v-0Iqqy3nCp54-05]] When the agent fails, the worker must find and correct its mistakes, including wrong numbers and invented sources, which leaves a heavier workload than before. (unattributed)
- [[v-aI7XknJJC5Q-17]] In business use, even seemingly easy tasks like customer service break down because customers keep phrasing questions in slightly new ways the system has not seen. (sp-gary-marcus)

### Adds nuance

- [[v-4LINhsEZEDI-06]] In the most autonomous, event-driven loop, a separate reviewer agent with fresh context and possibly a different model checks the work, and humans see only the cases it is unsure about. (sp-martin-keen)
- [[v-4e3Gd7CruCU-12]] Working 98% of the time is not enough; reliably handling the last 2% of edge cases is what makes automation economic, which is why self-driving stays 'two years out' and robot vacuums remain uncommon. (sp-lyn-alden)
- [[v-72Xj8k5WQX4-03]] Teenagers learn to drive in hours, yet millions of hours of human driving data have not let imitation-trained cars reach level 5; consumer cars sit at level 2 or 3 and robotaxis are heavily engineered. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-14]] Getting machines to plan hierarchically, breaking a goal into sub-goals down to simple actions as people do, is an unsolved problem that nobody knows how to do. (sp-yann-lecun)
- [[v-8SUJEqQNClw-06]] When one model call over a large medical document misses details, splitting it into one call per symptom is a typical way to recover accuracy by adding structure. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-08]] Agents tend to start failing once handed a double-digit number of tools, so it helps to inject only the tools a given task needs at that moment. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-09]] In this young field practice is moving faster than theory, so if an agent works well with many tools despite advice against it, trust the result over the theory. (unattributed)
- [[v-CkA1zF6QB-s-09]] Directing hundreds of autonomous agents will not just work: agents produce poor results whenever their context goes stale, so people must supply goals, context and surrounding infrastructure, making orchestration a major job. (sp-gagan-biyani)
- [[v-F8NKVhkZZWI-09]] Agentic systems are still early but progressing quickly, and in most cases a human stays in the loop while their accuracy improves. (sp-maya-murad)
- [[v-RvkbPPZbPgc-01]] Most failures of today's AI agents come from giving them the wrong context, not from weak reasoning. (sp-jeff-huber)
- [[v-UM6sFg_jdlE-09]] Retrieval has become an iterative multi-step loop in which agents reason, choose semantic or full-text search as needed, and fetch only what the task requires, rather than one vector database call. (sp-kuba-rogut)
- [[v-aI7XknJJC5Q-06]] Systems built on memorized training data fail when something falls far outside it, as when a summoned Tesla drove into a multimillion-dollar jet it had no category for. (sp-gary-marcus)
- [[v-aI7XknJJC5Q-16]] Even the newer reasoning models still struggle with novelty: they do well in fixed-rule domains like chess or Go but break down in open-ended real-world areas such as politics or strategy. (sp-gary-marcus)
- [[v-glttBBNorlQ-10]] Agents today still need close supervision, much like an intern, though the speaker expects that within a year they will make sound choices even from vague instructions. (unattributed)
- [[v-glttBBNorlQ-12]] Agent-written email drafts have improved noticeably month over month, to the point the speaker expects to soon let them send without review. (sp-val-bercovici)
- [[v-kIvjiH8yJoU-03]] Agent systems with orchestrators, sub-agents, tools, memory and many prompts have a vast number of possible variations, so they are easy to prototype but very hard to evaluate. (sp-fernando-rejon-barrera)
- [[v-m5pn6XH9rdM-12]] Because all experiments and code are open, agents can be handed an experiment idea as a GitHub issue and run it themselves, which the speaker expects to greatly speed up research. (sp-percy-liang)

## Depended on by

- [[q-ai-changes-software-work]]
- [[q-human-in-the-loop]]
- [[q-share-of-jobs-agents-do]]
- [[q-workflow-or-agent]]

## Where it's discussed on the web

Searched 2026-11-28 for: "ai agent reliability", "long horizon agent tasks", "agent failure rate".

### Asked

- [Ask HN: What breaks when you run AI agents unsupervised?](https://news.ycombinator.com/item?id=47112543) (Hacker News, Feb 2026, 13 points)

### Discussed

- [Context Engineering Our Way to Long-Horizon Agents: LangChain’s Harrison Chase](https://www.youtube.com/watch?v=vtugjs2chdA) (YouTube, Sequoia Capital, 119,023 views)
- [AI Agents are Distributed Systems and Need Reliability](https://www.youtube.com/watch?v=3Ox9Wqjn1Hk) (YouTube, Temporal, 33,972 views)
- [How to Build Autonomous, Long-Horizon AI Agents | Basis](https://www.youtube.com/watch?v=54pwkcp48Lg) (YouTube, The MAD Podcast with Matt Turck, 8,286 views)
- [Rethinking Environments for Long-Horizon Work — Rayan Garg, Theta Software](https://www.youtube.com/watch?v=2aS7aKoXn64) (YouTube, AI Engineer, 3,869 views)
- [The 70% Failure Rate: Why Enterprise AI Agents Crash (And The Vessel Architecture)](https://www.youtube.com/watch?v=8OKWVwRXgcQ) (YouTube, Belén Idrovo | The Exponential Thinker, 1,431 views)
- [AI Agents Have a 64% Failure Point (The Math Explains Why)](https://www.youtube.com/watch?v=AJMRqBai5MY) (YouTube, No Static, 795 views)
- [Show HN: Terminal-Bench-RL: Training long-horizon terminal agents with RL](https://news.ycombinator.com/item?id=44721791) (Hacker News, Jul 2025, 125 points)
- [5 Year AI Agent Engineer Interview When Evals Lie, Agents Fail Quietly](https://www.youtube.com/watch?v=fRKBfTvkJ1o) (YouTube, KRITYAAILABS, 79 views)
- and 10 more in `vault/research/q-agent-reliability.yaml`

### Answered

- [Stanford CS329A Self-Improving AI Agents | Part 8 | Agentic Evaluations and Long Horizon Tasks](https://www.youtube.com/watch?v=8JAqLnTaZu4) (YouTube, Stanford Online, 16,108 views)
- [Plan and Act: Enabling Agents to Solve Long Horizon Tasks](https://www.youtube.com/watch?v=_GdoyYufuw8) (YouTube, Arize AI, 587 views)
- [KLong: Training LLM Agent for Extremely Long-horizon Tasks](https://www.youtube.com/watch?v=tMlUJYi4FLI) (YouTube, Emergent Mind, 143 views)
- [Towards a Science of AI Agent Reliability](https://www.youtube.com/watch?v=Pivz8ax-oPU) (YouTube, Knut Jägersberg, 106 views)
- [Stephan Rabanser: Towards a Science of AI Agent Reliability](https://www.youtube.com/watch?v=KwPmSYI8OZo) (YouTube, UMN CSE Data Science Initiative, 93 views)
- [Towards a Science of AI Agent Reliability (Feb 2026)](https://www.youtube.com/watch?v=pYtC6OX8t-A) (YouTube, AI Paper Slop, 30 views)
- [MiMo Code: Scaling coding agents to long-horizon tasks](https://news.ycombinator.com/item?id=48488156) (Hacker News, Jun 2026, 6 points)
- [SlopCodeBench: Benchmarking How Coding Agents Degrade over Long-Horizon Tasks](https://news.ycombinator.com/item?id=50497649) (Hacker News, Nov 2026, 3 points)
- and 16 more in `vault/research/q-agent-reliability.yaml`
<!-- catalog:generated:end -->
