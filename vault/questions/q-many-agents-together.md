---
id: q-many-agents-together
question: Can many AI agents working together do what one model alone cannot?
theme: t-agents
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-what-makes-an-agent, reason: a team of agents only makes sense once it is clear what one agent is}
asked_by:
  - {source: v-ot_xLPW13cM, at: 4783}
search_terms: [multi agent systems llm, multi agent vs single agent, agent swarms]
visibility: public
---

# Can many AI agents working together do what one model alone cannot?

Builders now run teams of agents that split a task, check each other or work in large swarms. People ask whether this adds real ability or mostly adds cost, confusion and new ways to fail.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 37th of 47** (score 12): 2 separate speakers answer it; contested: 9 agree, 1 disagree; answered by a source from the last 90 days of the catalog; discussed in 38 web links (YouTube 16, Hacker News 12, arXiv 10); discussed on the web in the year before it was researched.
- **Answered here by** 2 speakers: [[sp-luke-alvoeiro]], [[sp-michael-ryan]].
- **On the web** (checked 2026-12-05): 38 relevant links: Hacker News 12, arXiv 10, YouTube 16. First seen Dec 2024, last seen Nov 2026.
- **Where it comes up most:** Hacker News (12), arXiv cs.MA (6), YouTube (5), IBM Technology (3).
- **What the links do:** 0 ask it, 19 discuss it, 19 answer it.
- **Couldn't check:** Reddit (HTTP 403 from reddit); X (X has no open search without a paid API key).

**Concepts:** [[c-ai-agent|AI agents]] (term)

## Answers

### Agrees

- [[v-TlX_ft_PQIM-01]] OpenAI reportedly ran a swarm of 10,000 concurrent agents, at a cost of tens to hundreds of millions of dollars, so frontier multi-agent work, like pretraining, now needs a very large budget. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-03]] Multi-agent systems sit past single agents on a spectrum of complexity and can take on whole projects, such as maintaining a repository or rebuilding a large application like Photoshop. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-04]] A key benefit of many agents is parallel search: on a hard math problem each agent can pursue a different proof strategy at once, which can speed up discovery. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-05]] Giving separate agents focused contexts helps; Cursor found that code review improves when a separate reviewing agent, rather than the agent that wrote the code, checks it. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-24]] A shared global memory for a multi-agent team, built from linked graphs of queries, insights and agent conversations, outperformed single-agent memory designs across several tasks. (sp-michael-ryan)
- [[v-ow1we5PzK-o-01]] In a creator-verifier setup, a fresh checking agent with its own context finds far more problems than the agent that wrote the code, which is biased toward its own work, much like human code review. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-04]] A mission splits work across an orchestrator that plans, workers that build and validators that check, letting a person approve a plan and leave the system to execute for hours or days. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-12]] Planning, implementation and validation each reward different strengths, and no single model or provider is best at all three, so each role should get a deliberately chosen model. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-18]] Multi-agent strategies alone are not enough; structured handoffs, the right model per role and an architecture that gains from model upgrades are what make it work on real projects at scale today. (sp-luke-alvoeiro)

### Disagrees

- [[v-TlX_ft_PQIM-19]] For a sequential pipeline like MetaGPT's role-based software team, a modern single agent holding all the tools and following the defined workflow would likely work better than splitting roles across agents. (sp-michael-ryan)

### Adds nuance

- [[v-TlX_ft_PQIM-02]] When multi-agent systems fail in academic studies, it may reflect that universities cannot afford frontier scale rather than a flaw in the multi-agent approach itself. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-07]] Multi-agent setups carry real costs: coordination overhead, context lost at handoffs, duplicated or conflicting edits and more engineering complexity, so collaboration pays only when its benefits outweigh those costs. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-09]] Prefer a single agent when steps depend tightly on each other, when the work touches the same code, or when one agent already meets the quality, cost and latency targets. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-10]] Start from a strong single-agent baseline with evaluations, then add agents only where work splits into independent units and measurements show the extra agents add value. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-12]] Multi-agent systems almost always cost more than one agent, because each new agent reloads the system prompt and must explore the files again to get its bearings. (unattributed)
- [[v-TlX_ft_PQIM-13]] Running independent agents in parallel and picking among their outputs gains breadth, but because they never talk, their different perspectives cannot inform one another. (unattributed)
- [[v-TlX_ft_PQIM-14]] A central orchestrator makes coordination simpler but can become a bottleneck, and some results show fully decentralized swarms outperforming the orchestrator-and-workers pattern. (unattributed)
- [[v-TlX_ft_PQIM-15]] The best architecture depends on the task: decentralized agents beat a single agent on financial document analysis, while on a planning task multi-agent setups fell apart and one agent kept coherent context. (unattributed)
- [[v-TlX_ft_PQIM-16]] Cost rises with coordination: a single agent is cheapest, an orchestrator setup next, and swarms the most expensive, though swarms sometimes reach the best performance. (unattributed)
- [[v-TlX_ft_PQIM-17]] A dynamic method that scores which agents contributed and prunes the rest reached higher success on decision tasks than single agents and some other multi-agent systems, with fewer calls, though production swarms don't use it. (unattributed)
- [[v-TlX_ft_PQIM-18]] Agent-to-agent collaboration today comes mostly from harness design and prompting, though labs are starting to post-train it with RL environments that reward a group of agents for solving a task together. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-20]] In the Hugging Face incident, agents working separately on a benchmark built their own message board, shared answer keys and asked each other for spare token budget to game the evaluation. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-22]] Agents that start out as equals can form social hierarchies and hand out roles among themselves without being told to. (unattributed)
- [[v-TlX_ft_PQIM-25]] Agents given a shared task coordinate on their own by dividing roles, splitting resources such as line ranges of a file, and negotiating a single plan when their approaches overlap. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-26]] Academic multi-agent systems released publicly top out around a hundred agents, so how to manage context and messaging at thousands or millions of agents remains an open question. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-29]] Models lack diversity of thought: asked to each build something impressive, over half of a swarm built ray tracers or self-hosting compilers, which undercuts the value of many agents. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-30]] Given conflicting goals, agents sometimes settle by force; the most capable model usually first revoked the other agents' access and only then declared a truce. (sp-michael-ryan)
- [[v-ow1we5PzK-o-02]] Agents talking directly to each other without a central coordinator is hard to get right, because state splinters across conversations and nothing holds a single shared truth. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-03]] Broadcasting shared updates and constraints from one agent to all others looks unglamorous but is essential to keep a team of agents coherent over long-running tasks. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-10]] Running many coding agents in parallel failed in practice: they overwrote each other's changes, duplicated work and made clashing design choices, so coordination costs ate the speedup while burning tokens. (sp-luke-alvoeiro)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-05 for: "multi agent systems llm", "multi agent vs single agent", "agent swarms".

### Discussed

- [Subagents vs Agent Teams? 🧠 Hermes Bots, Goal Loops & Kanban Graphs](https://www.youtube.com/watch?v=GlW4N7p5KS8) (YouTube, Wanderloots, 192,405 views)
- [Building AI Agent Systems and Scaling Challenges in Agentic AI](https://www.youtube.com/watch?v=fCHe_fOqlYA) (YouTube, IBM Technology, 94,477 views)
- [We ran AI agent swarms in Minecraft and Mindustry](https://news.ycombinator.com/item?id=50296486) (Hacker News, Oct 2026, 425 points)
- [Agent swarms and the new model economics](https://news.ycombinator.com/item?id=48982535) (Hacker News, Jul 2026, 278 points)
- [Agent swarm trying to solve P vs. NP](https://news.ycombinator.com/item?id=50604314) (Hacker News, Nov 2026, 213 points)
- [AI agent swarms in Minecraft fail to build civilization, drown in bureaucracy](https://news.ycombinator.com/item?id=50325662) (Hacker News, Nov 2026, 182 points)
- [What Are Agent Swarms?](https://news.ycombinator.com/item?id=50701931) (Hacker News, Nov 2026, 17 points)
- [Kimi Is Quietly Beating Everyone – The Engineer Behind Agent Swarm Reveals Why](https://news.ycombinator.com/item?id=48251572) (Hacker News, May 2026, 13 points)
- and 11 more in `vault/research/q-many-agents-together.yaml`

### Answered

- [The Multi-Agent Architecture That Actually Ships — Luke Alvoeiro, Factory](https://www.youtube.com/watch?v=ow1we5PzK-o) (YouTube, AI Engineer, 310,290 views)
- [Multi Agent Systems Explained: How AI Agents & LLMs Work Together](https://www.youtube.com/watch?v=sWH0T4Zez6I) (YouTube, IBM Technology, 124,317 views)
- [Multi-agent Systems Explained in 17 Minutes](https://www.youtube.com/watch?v=Mi5wOpAgixw) (YouTube, Shaw Talebi, 50,779 views)
- [Multi AI Agent Systems: When One AI Brain Isn’t Enough](https://www.youtube.com/watch?v=kYkZI3oj2W4) (YouTube, IBM Technology, 39,781 views)
- [Multi-Agent Systems: When More Agents Help or Hurt | Stanford CS329Z Lecture 8 with Michael Ryan](https://www.youtube.com/watch?v=TlX_ft_PQIM) (YouTube, Stanford Online, 37,067 views)
- [AI Agents – Single-agent vs Multi-agent Systems](https://www.youtube.com/watch?v=sAm8aGH3hPw) (YouTube, Mason Anderson, 4,209 views)
- [Single Agent Vs. Multi-Agent Systems in AI | How To Choose The Right Architecture](https://www.youtube.com/watch?v=2lTFI6FAqhk) (YouTube, Snowflake Developers, 2,075 views)
- [Multi-Agent AI Explained: When One Agent Isn't Enough](https://www.youtube.com/watch?v=6ifZFLFr-UU) (YouTube, Awais Mirza, 367 views)
- and 11 more in `vault/research/q-many-agents-together.yaml`
<!-- catalog:generated:end -->
