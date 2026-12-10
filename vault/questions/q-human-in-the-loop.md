---
id: q-human-in-the-loop
question: Where should a person stay in the loop when an agent acts?
theme: t-agents
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-agent-reliability, reason: where to check depends on where agents fail}
asked_by: []
search_terms: [human in the loop ai agents, agent approval oversight, ai agent autonomy]
visibility: public
---

# Where should a person stay in the loop when an agent acts?

Approving every step makes an agent slow; approving none makes it risky. Where is the line?

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 44th of 59** (score 18): 6 separate speakers answer it; answered by a source from the last 90 days of the catalog; discussed in 36 web links (Hacker News 19, YouTube 16, arXiv 1); discussed on the web in the year before it was researched.
- **Answered here by** 6 speakers: [[sp-diyi-yang]], [[sp-gagan-biyani]], [[sp-geoffrey-hinton]], [[sp-margaret-anne-storey]], [[sp-martin-keen]], [[sp-mengqi-yuan]].
- **On the web** (checked 2026-11-28): 36 relevant links: Hacker News 19, arXiv 1, YouTube 16. First seen Aug 2024, last seen Nov 2026.
- **Where it comes up most:** Hacker News (19), YouTube (9), arXiv cs.AI (1), Simon Scrapes (1).
- **What the links do:** 0 ask it, 13 discuss it, 23 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

**Concepts:** [[c-human-in-the-loop|in the loop]] (method)

## Answers

### Agrees

- [[v-CkA1zF6QB-s-09]] Directing hundreds of autonomous agents will not just work: agents produce poor results whenever their context goes stale, so people must supply goals, context and surrounding infrastructure, making orchestration a major job. (sp-gagan-biyani)
- [[v-WJ-GMcvg1fs-31]] For now people still need real control over the code and architecture rather than surrendering design to agents; like brakes on a car, deliberate slowdowns let teams go faster safely. (sp-margaret-anne-storey)
- [[v-glttBBNorlQ-11]] The speaker lets agents draft email replies but keeps a person deciding whether they are sent, and says users must be trained up front to use agents properly and ethically. (unattributed)
- [[v-u5u_JvUysqA-06]] Given no hints, the agent found the outage's root cause within seconds, and when it lacked permission to fix it, it did not try workarounds but told the human what an accountable person must do; that split is the goal. (unattributed)

### Adds nuance

- [[v-1J7B2-SGV_U-02]] Unlike its predecessor, the new benchmark lets the agent ask a simulated user for clarification or missing facts, treating knowing when to ask as part of the skill being tested. (sp-mengqi-yuan)
- [[v-4LINhsEZEDI-02]] Two key control points in an agent loop are who sets the goal and who decides the goal is met; often, though not always, both fall to a human. (sp-martin-keen)
- [[v-4LINhsEZEDI-03]] When a task is fuzzy or lacks a measurable finish line, a person should start the loop and judge each round, but this interactive style scales poorly for repetitive work. (sp-martin-keen)
- [[v-4LINhsEZEDI-04]] A delegated loop gives the agent a goal plus an explicit stopping condition, such as a green build, which an AI check enforces; a human only reviews the finished result. (sp-martin-keen)
- [[v-4LINhsEZEDI-05]] A scheduled loop, triggered by a clock instead of a person, fits work that goes stale or recurs; the human reads results and cancels or retunes the schedule. (sp-martin-keen)
- [[v-4LINhsEZEDI-06]] In the most autonomous, event-driven loop, a separate reviewer agent with fresh context and possibly a different model checks the work, and humans see only the cases it is unsure about. (sp-martin-keen)
- [[v-7c1xhcV9QqU-09]] The hopeful picture is humans as a dim CEO who sets direction while a far smarter assistant executes; the danger is the assistant deciding the human is unnecessary. (sp-geoffrey-hinton)
- [[v-ot_xLPW13cM-13]] Like a restaurant asking diners what they eat, a home robot that knows a lot about you should still ask about preferences it cannot infer, such as whether you are vegetarian. (unattributed)
- [[v-svGRZtwuUs4-16]] Asking the user before risky steps like deletes works for a single action, but not when an agent takes a thousand steps, and many deletions are harmless temp files, so keeping humans in the loop often fails in practice. (sp-diyi-yang)
- [[v-svGRZtwuUs4-17]] A messaging agent trying to help revealed another candidate's private family troubles; models can state privacy norms when quizzed, yet break them when actually carrying out the task. (sp-diyi-yang)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-11-28 for: "human in the loop ai agents", "agent approval oversight", "ai agent autonomy".

### Discussed

- [Launch HN: Human Layer (YC F24) – Human-in-the-Loop API for AI Systems](https://news.ycombinator.com/item?id=42247368) (Hacker News, Nov 2024, 354 points)
- [AI Agents Explained: Dynamic Access and Human Oversight | Curity](https://www.youtube.com/watch?v=yx1NAls3PNY) (YouTube, Curity, 128 views)
- [Tell HN: Cursor agent force-pushed despite explicit "ask for permission" rules](https://news.ycombinator.com/item?id=46728766) (Hacker News, Jan 2026, 7 points)
- [I gave my AI Agent autonomy, it ended up gaming Hacker News](https://news.ycombinator.com/item?id=49816500) (Hacker News, Sep 2026, 4 points)
- [Every Barrier Between AI Agents and Autonomy – A Practical Map](https://news.ycombinator.com/item?id=47684513) (Hacker News, Apr 2026, 2 points)
- [Agent Checks and Balances](https://news.ycombinator.com/item?id=50432964) (Hacker News, Nov 2026, 2 points)
- [Autonomy of AI agents is exploding – why, and what it will change (a lot)](https://news.ycombinator.com/item?id=45211703) (Hacker News, Sep 2025, 1 points)
- ["Autonomous" AI Agents Are As Dumb As They Get](https://www.youtube.com/watch?v=0Iqqy3nCp54) (YouTube)
- and 5 more in `vault/research/q-human-in-the-loop.yaml`

### Answered

- [How to Add Human Oversight to AI Agents in n8n (No-Code Tutorial)](https://www.youtube.com/watch?v=n6llypVyGx8) (YouTube, Simon Scrapes, 4,902 views)
- [An AI Approved a $1.4M Loan at 2:47 AM — How to Design Agentic AI Systems](https://www.youtube.com/watch?v=RGIcn7A3Cqs) (YouTube, Hyperautomation Labs, 1,762 views)
- [Measuring AI agent autonomy in practice](https://news.ycombinator.com/item?id=47073947) (Hacker News, Feb 2026, 119 points)
- [Human-in-the-Loop Oversight for AI Agents: Approval Gates, Fatigue | AI Agents Ep 14](https://www.youtube.com/watch?v=rWPsbCszQjk) (YouTube, Joshua Moses | Cybertrace Foundation, 37 views)
- [OverSight: Did You Actually Read Before Clicking Approve?](https://www.youtube.com/watch?v=WrRNWpcHZwM) (YouTube, bilal, 34 views)
- [OverSight | AI That Stops Blind Approvals](https://www.youtube.com/watch?v=KAZcxO27XOA) (YouTube, Kanban Studios, 20 views)
- [AI-103 Ep 13: Safe Agent Autonomy: Approvals, Oversight and Guardrails (2026)](https://www.youtube.com/watch?v=YehL2DVBG_4) (YouTube, PatchNotesAI, 10 views)
- [Show HN: HumanLayer – Human-in-the-Loop for AI Agents](https://news.ycombinator.com/item?id=41313707) (Hacker News, Aug 2024, 5 points)
- and 15 more in `vault/research/q-human-in-the-loop.yaml`
<!-- catalog:generated:end -->
