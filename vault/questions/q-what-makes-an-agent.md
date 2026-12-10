---
id: q-what-makes-an-agent
question: What makes a system an agent rather than a chatbot?
theme: t-agents
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on: []
asked_by: []
search_terms: [what is an ai agent, agents vs chatbots, agentic ai definition]
visibility: public
---

# What makes a system an agent rather than a chatbot?

The word is used for everything from a prompt with one tool to a system that works for hours.
The other agent questions need a shared meaning first.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 15th of 59** (score 39): 14 separate speakers answer it; 4 questions depend on it; answered by a source from the last 90 days of the catalog; discussed in 28 web links (YouTube 19, Hacker News 8, arXiv 1).
- **Answered here by** 14 speakers: [[sp-andrej-karpathy]], [[sp-david-chalmers]], [[sp-francois-chollet]], [[sp-ian-bremmer]], [[sp-john-robert]], [[sp-kuba-rogut]], [[sp-maddy]], [[sp-martin-keen]], [[sp-maya-murad]], [[sp-mengqi-yuan]], [[sp-michael-ryan]], [[sp-richard-sutton]], [[sp-roger-dearnaley]], [[sp-sam-bhagwat]].
- **On the web** (checked 2026-11-28): 28 relevant links: Hacker News 8, arXiv 1, YouTube 19. First seen Sep 2024, last seen Jun 2025.
- **Where it comes up most:** Hacker News (8), YouTube (7), arXiv cs.MA (1), Roboverse (1).
- **What the links do:** 0 ask it, 3 discuss it, 25 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-4LINhsEZEDI-01]] Every agentic loop follows one basic cycle: take a goal, act on it (edit a file, run a command), observe the outcome, adjust, and repeat until the job is done. (sp-martin-keen)
- [[v-6hQL9dbnNqA-08]] To get a local coding agent, the model acts as the brain but needs a harness that lets it read files, write changes and run commands in your editor. (sp-maddy)
- [[v-8SUJEqQNClw-03]] An agent works like a turn-based game, trading turns with the user and sometimes calling tools, while a workflow is a dependency chain where each step must finish before the next can run. (sp-sam-bhagwat)
- [[v-F8NKVhkZZWI-02]] Most retrieval-augmented systems follow a fixed path set by a human, so a query outside that path, like asking about weather, fails; who controls that path is what separates them from agents. (sp-maya-murad)
- [[v-F8NKVhkZZWI-04]] A system becomes agentic when a language model controls the program's logic, reasoning out a plan and deciding when and how to call external tools to act. (sp-maya-murad)
- [[v-F8NKVhkZZWI-05]] Besides reasoning and tools, agents need memory: stored records of their own step-by-step thinking and past conversations with the user, which make the experience more personal. (sp-maya-murad)
- [[v-F8NKVhkZZWI-06]] A popular agent design, ReAct, prompts the model to plan, act through tools, observe the result or error, and iterate on its plan until it reaches a final answer. (sp-maya-murad)
- [[v-NUd8fZvGC7A-01]] A coding agent runs the usual act-then-observe cycle: its actions are functions like opening or reading files and running commands, and the file contents or command output come back as observations through a harness. (unattributed)
- [[v-NUd8fZvGC7A-03]] Coding agents succeed largely because they now call tools reliably, such as a terminal, test runs or trial patches, inside an environment like a codebase or Docker container whose feedback they use to iterate. (unattributed)
- [[v-_P9UykEJ3eU-05]] Unlike a search engine that returns links or a chatbot that writes text, an AGI would carry a goal through to the end by itself, such as ordering food, hiring a cook and having dinner ready. (sp-ian-bremmer)
- [[v-ayF1OJEU8mA-02]] An AI agent is simply an AI that can use tools, and every tool's output becomes more data fed back to it. (sp-john-robert)
- [[v-k2ZLQC8P7dc-12]] ARC-AGI-3 measures agentic intelligence: unlike passive pattern modeling, the agent must actively gather data in an unfamiliar game with no instructions, set its own goals, plan and act. (sp-francois-chollet)

### Adds nuance

- [[v--BcuCmf00_Y-14]] Language models lack stable goals and beliefs, shifting personas like an actor; they act more as engines that drive agents than as unified agents themselves. (sp-david-chalmers)
- [[v-1J7B2-SGV_U-19]] Current computer-use agents work in a snapshot loop: take a screenshot, think with eyes closed, then act, rather than perceiving the screen continuously as people do. (sp-mengqi-yuan)
- [[v-21EYKqUsPfg-11]] Having goals is the core of intelligence, following McCarthy's view that intelligence is the computational part of achieving goals; a system without goals merely behaves. (sp-richard-sutton)
- [[v-21EYKqUsPfg-29]] A basic agent has four parts: a policy choosing actions, a value function learned by TD that scores how things are going, a perception component building state, and a transition model of the world. (sp-richard-sutton)
- [[v-8SUJEqQNClw-02]] The field still lacks a shared, accepted vocabulary for agentic and agentic-workflow patterns, much as software lacked one before the design patterns movement. (sp-sam-bhagwat)
- [[v-9r_m7KbYMFI-15]] Humans have free will to set their own goals, while ChatGPT just waits for input and does nothing unprompted; in AI-made marketing or prize-winning photos a human still supplied the goal. (unattributed)
- [[v-F8NKVhkZZWI-07]] Because an agent can explore many paths to a solution, it can take on far more complex multi-step problems, and compound AI systems are expected to grow steadily more agentic. (sp-maya-murad)
- [[v-F8NKVhkZZWI-08]] For narrow, well-defined problems a fixed programmed flow is more efficient than an agent, which may loop needlessly; agents pay off for complex, varied tasks like resolving GitHub issues on their own. (sp-maya-murad)
- [[v-NUd8fZvGC7A-02]] The same frontier models power Cursor, Codex, Claude Code and vibe-coding tools; what differs is scaffold, interface and prompts, spanning from human augmentation in the editor to more autonomous end-to-end work. (unattributed)
- [[v-NUd8fZvGC7A-09]] Agentic coding benchmarks such as SWE-bench and Terminal-Bench pair a task with a runnable environment and tests or a verifier, so success is judged by executing checks rather than reading the output. (unattributed)
- [[v-TlX_ft_PQIM-06]] One agent dispatching parallel tool calls still has a single context and frame of reference; the system becomes multi-agent when control flow runs in several places at once, though the line is blurry. (sp-michael-ryan)
- [[v-UM6sFg_jdlE-03]] Retrieval is broader than vector lookup: it includes BM25 full-text search, grep, globbing, regex and filters, and agentic search means giving an agent such tools to iteratively find and reason over context. (sp-kuba-rogut)
- [[v-g6pOGrwjSs8-08]] Agentic intelligence is defined here as the capacity to steer the world toward particular desired outcomes, which is what makes conflicting goals between two such systems likely to clash. (sp-roger-dearnaley)
- [[v-g6pOGrwjSs8-09]] Because language models learn agentic behaviour by distilling vast amounts of human text, they inherit human psychology along with it, including traits like caring about others' goals. (sp-roger-dearnaley)
- [[v-kwSVtQ7dziU-06]] The next layer beyond a single agent session is a persistent agent that keeps looping in its own sandbox, acts for you while you are not watching, and has richer memory. (unattributed)
- [[v-kwSVtQ7dziU-08]] From a few prompts, an agent scanned the home network, found an unprotected Sonos system, looked up its API online and played music, all without step-by-step instructions. (sp-andrej-karpathy)
- [[v-kwSVtQ7dziU-09]] People picture AI as a persona that remembers what they tell it; a raw LLM is just a token generator, so agent wrappers succeed by matching that human expectation. (unattributed)

## Depended on by

- [[q-agent-reliability]]
- [[q-many-agents-together]]
- [[q-what-counts-as-agi]]
- [[q-workflow-or-agent]]

## Where it's discussed on the web

Searched 2026-11-28 for: "what is an ai agent", "agents vs chatbots", "agentic ai definition".

### Discussed

- [What Is an AI Agent?](https://news.ycombinator.com/item?id=43825858) (Hacker News, Apr 2025, 3 points)
- [Four bad definitions of "Agentic AI"](https://news.ycombinator.com/item?id=43523108) (Hacker News, Mar 2025, 2 points)
- [Agentic AI and Multiagentic: Are We Reinventing the Wheel?](https://arxiv.org/abs/2506.01463v1) (arXiv, arXiv cs.MA, Jun 2025)

### Answered

- [AI Agents, Clearly Explained](https://www.youtube.com/watch?v=FwOTs4UxQS4) (YouTube, Jeff Su, 5,851,222 views)
- [What are AI Agents?](https://www.youtube.com/watch?v=F8NKVhkZZWI) (YouTube, IBM Technology, 1,815,470 views)
- [AI Agents Explained Like You're 5 (Seriously, Easiest Explanation Ever!)](https://www.youtube.com/watch?v=wazHMMaiDEA) (YouTube, Vendasta, 877,316 views)
- [Generative AI vs AI agents vs Agentic AI](https://www.youtube.com/watch?v=O2gerCxEXvc) (YouTube, codebasics, 747,398 views)
- [AI Agents Explained: A Comprehensive Guide for Beginners](https://www.youtube.com/watch?v=hLJTcVHW8_I) (YouTube, AI Alfie , 626,877 views)
- [AI Agents Explained - What Is an AI Agent and how to build one? (Real Examples, Not Hype)](https://www.youtube.com/watch?v=ZvDkJsKE80k) (YouTube, Tech With Tim, 522,980 views)
- [AI Agents Explained for Beginners (And How to Build One)](https://www.youtube.com/watch?v=HTNz4L2XM58) (YouTube, Roboverse, 266,180 views)
- [AI Agent vs. ChatBot vs. LLM : What's the difference ? | Simply Explained](https://www.youtube.com/watch?v=yWW7ZqnRWpo) (YouTube, Apna College, 230,053 views)
- and 17 more in `vault/research/q-what-makes-an-agent.yaml`
<!-- catalog:generated:end -->
