---
id: q-skills-transfer-beyond-checkable
question: Do skills AI learns on tasks with checkable answers, like code and maths, carry over to open-ended work?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-rl-vs-fine-tuning-reasoning, reason: whether trained skill spreads to other work follows from what reward-based training does for reasoning in the first place}
asked_by:
  - {source: v--RXD4bTuFTo, at: 544}
  - {source: v-kwSVtQ7dziU, at: 1655}
search_terms: [rl generalization beyond verifiable domains, verifiable rewards transfer, does reasoning training transfer to other domains]
visibility: public
---

# Do skills AI learns on tasks with checkable answers, like code and maths, carry over to open-ended work?

Much recent progress comes from rewarding models on tasks where an answer can be checked automatically, such as passing tests or solving maths problems. People ask whether that skill spreads to messier work like open research, writing or judgment calls, or stays stuck where it was trained.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 50th of 59** (score 15.3): 5 separate speakers answer it; 1 question depends on it; answered by a source from the last 90 days of the catalog; discussed in 6 web links (YouTube 6).
- **Answered here by** 5 speakers: [[sp-chelsea-finn]], [[sp-francois-chollet]], [[sp-nathan-lambert]], [[sp-ofir-press]], [[sp-will-brown]].
- **On the web** (checked 2026-12-05): 6 relevant links: Hacker News 0, arXiv 0, YouTube 6.
- **Where it comes up most:** AI Engineer (1), Agility AI (1), English for Machines (1), AI Research Roundup (1).
- **What the links do:** 0 ask it, 2 discuss it, 4 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Disagrees

- [[v-cb-5al2__wA-08]] Models said to beat doctors on exams could not even run a web search and find requested information, so exam-style scores overstate practical, step-by-step competence. (unattributed)
- [[v-jQcsVk0KWiQ-03]] Current models can backtrack a little but struggle to restart a failing plan or split a hard task into tractable subtasks; training on math problem solving does not teach this, so it must be added deliberately. (sp-nathan-lambert)
- [[v-k2ZLQC8P7dc-03]] In unverifiable domains like essay writing, reasoning models will improve very slowly or stall, because the LLM stack depends on costly expert-annotated training data there. (sp-francois-chollet)
- [[v-k2ZLQC8P7dc-06]] The economic-automation version of AGI will probably arrive before human-level learning efficiency, since current technology can already automate verifiable domains, while efficient learning on arbitrary tasks needs a different approach. (sp-francois-chollet)

### Adds nuance

- [[v-AQv3qRCG6Gw-01]] Reinforcement learning with checkable rewards has become the main way to scale RL, but messy real-world tasks rarely come with a rule for success, so RL must be extended beyond them. (sp-will-brown)
- [[v-AQv3qRCG6Gw-03]] Maths answers, code tests and tool-use database state can be checked by code, but most real agent work, like writing reports, booking or handling a refund, has no clean best answer to check. (sp-will-brown)
- [[v-AQv3qRCG6Gw-04]] Hand-built benchmarks of a few hundred expert tasks do not scale to open-ended work, generalizing outside the training distribution is ill-defined, and RL on a loose reward proxy invites reward hacking. (sp-will-brown)
- [[v-AQv3qRCG6Gw-10]] Supervision can come free by working backwards: start from a known solution, such as a document answer or a merged PR, then hide it so the model must find it, verifying the easy problem to train the hard one. (sp-will-brown)
- [[v-AQv3qRCG6Gw-11]] Simulators of tools and web apps, grounded in production traces, give full control of the back end, so the answer can be planted and checked even when the real deployment cannot be verified. (sp-will-brown)
- [[v-R1O-lUKlAys-13]] Despite its limits, a benchmark of everyday professional tasks is valuable because it moves away from academic science, maths and coding tests. (unattributed)
- [[v-h2E5jDR5OsY-10]] A robot trained with the same recipe folded laundry in a home it had never seen, handling new clothing items while staying reliable. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-15]] Coached step by step in language, the generalist robot model put a sweet potato in an air fryer, an appliance almost absent from its data, with no demonstrations of that task. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-16]] A robot arm with no laundry data at all folded a shirt using skills learned on a very different robot, which the team took as strong evidence of compositional generalization. (sp-chelsea-finn)
- [[v-k1t2xyWMUdY-07]] A practitioner's hypothesis: AI is great at writing SQL or Pandas snippets and fine on trivial analysis, but fails completely at complex data-science tasks, and no benchmark measures this. (unattributed)
- [[v-k1t2xyWMUdY-21]] AIs can be superb on benchmark-shaped problems yet unable to substitute flexibly for workers, because real work, like running an AI company, needs scoping messy problems themselves. (unattributed)
- [[v-lTSetFVnFcE-24]] Academic exam performance differs from practical know-how; the most economically useful people often aren't the smartest, so agentic task skills must be measured separately. (unattributed)
- [[v-ubwAgxjEV1A-18]] Coding and maths lead AI progress because they can be run inside a computer for synthetic data and evaluation; law and medicine cannot simulate a courtroom or clinical study, so may lack data to lead. (sp-ofir-press)

## Depended on by

- [[q-ai-builds-better-ai]]

## Where it's discussed on the web

Searched 2026-12-05 for: "rl generalization beyond verifiable domains", "verifiable rewards transfer", "does reasoning training transfer to other domains".

### Discussed

- [Reinforcement Learning without Verifiable Rewards — Will Brown, Prime Intellect](https://www.youtube.com/watch?v=AQv3qRCG6Gw) (YouTube, AI Engineer, 7,035 views)
- [Why General Reasoning Beats Narrow Domain Training](https://www.youtube.com/watch?v=N7-0No3wQyc) (YouTube, English for Machines, 6 views)

### Answered

- [A Data-Centric Study on Multi-Domain Reasoning via Reinforcement Learning](https://www.youtube.com/watch?v=abqELdaatwk) (YouTube, Richard Aragon, 341 views)
- [The Conditions of Reasoning: Generalization in Long-CoT SFT](https://www.youtube.com/watch?v=bXi-VnB_H8s) (YouTube, Research Paper Review, 96 views)
- [LLM Math Skills: Do They Transfer?](https://www.youtube.com/watch?v=paXGR8IPX6c) (YouTube, AI Research Roundup, 89 views)
- [LLMs Now Think Across All Domains (No Supervision) 🧠](https://www.youtube.com/watch?v=q6dMe4BuO-o) (YouTube, Agility AI, 29 views)
<!-- catalog:generated:end -->
