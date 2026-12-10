---
id: q-learning-after-deployment
question: Do AI systems need to keep learning after they are deployed to be useful in real jobs?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on: []
asked_by:
  - {source: v-21EYKqUsPfg, at: 1832}
search_terms: [continual learning llm, ai learning on the job after deployment, continual learning agi bottleneck]
visibility: public
---

# Do AI systems need to keep learning after they are deployed to be useful in real jobs?

Today's models stop learning once training ends, while people improve at a job week by week. Some researchers argue that learning on the job is the missing piece before AI can take over real work.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 44th of 59** (score 18): 5 separate speakers answer it; contested: 15 agree, 1 disagree; answered by a source from the last 90 days of the catalog; discussed in 24 web links (YouTube 11, Hacker News 9, arXiv 4); discussed on the web in the year before it was researched.
- **Answered here by** 5 speakers: [[sp-chelsea-finn]], [[sp-dario-amodei]], [[sp-ilija-lichkovski]], [[sp-ryan-greenblatt]], [[sp-will-brown]].
- **On the web** (checked 2026-12-04): 24 relevant links: Hacker News 9, arXiv 4, YouTube 11. First seen Apr 2024, last seen Oct 2026.
- **Where it comes up most:** Hacker News (9), YouTube (3), arXiv cs.CL (2), LangChain (2).
- **What the links do:** 1 ask it, 11 discuss it, 12 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v--RXD4bTuFTo-22]] Research work AIs do in production can be fed back into training, by turning successful experiments into RL environments or reinforcing the rollouts that found good methods. (unattributed)
- [[v--RXD4bTuFTo-23]] The host's main doubt is whether an AI can judge the successor it builds without real-world feedback, since labs still need production use to learn when a model like GPT-4.5 falls short. (unattributed)
- [[v-AQZF_jJeMJs-08]] Continual learning is the key missing piece, framed as optimization problems: making training and inference look alike, and folding new data into an already trained model despite plasticity limits. (unattributed)
- [[v-AQv3qRCG6Gw-05]] The goal is continual learning: models deployed in messy settings that notice their own mistakes afterwards and stop repeating them, though today the tooling for this is too low-level for most people. (sp-will-brown)
- [[v-AQv3qRCG6Gw-07]] Many use cases people deploy agents for are outside the big models' training data, so agents should improve in production with monitorable, replayable experiments. (sp-will-brown)
- [[v-AQv3qRCG6Gw-09]] Traces from a deployed agent, such as user prompts or orchestrator calls, reveal the real task distribution even before any labels exist, and make good raw material for building training environments. (sp-will-brown)
- [[v-AQv3qRCG6Gw-18]] The loop can be closed: deployed models stay within set guardrails, find their own failures in production and turn them into new training tasks for improving in the real world. (sp-will-brown)
- [[v-cRZNwgvcWUg-04]] Because humans tuning data by hand tire out, letting the robot itself seek out where it needs more data over many automatic rounds may be the path to 99-plus percent reliability. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-04]] Because human-driven iteration is slow and tiring, robots improving themselves in deployment by seeking out where they need more data may be needed to reach many nines of reliability. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-12]] Even after RL the robots still make mistakes, are far from 99.99 percent reliable and remain slower than people, though more self-improvement rounds would likely raise reliability. (sp-chelsea-finn)
- [[v-loXZk5uYWLE-01]] Many techniques now sold as continual learning, from memory scaffolds to replay and self-distillation, share one aim: models that keep learning after they have been deployed. (unattributed)
- [[v-loXZk5uYWLE-05]] A model working at a law firm would need to know that one client came before another and selectively keep or drop details of older clients, which pre-training on a mixed corpus never teaches. (sp-ilija-lichkovski)
- [[v-loXZk5uYWLE-07]] Under the big-world view, no amount of compute or data can cover the distribution in advance because it will change tomorrow, so systems must learn new things efficiently as they go. (sp-ilija-lichkovski)
- [[v-loXZk5uYWLE-10]] In a mature AI future, deployed models will go through thousands of retraining rounds after release, and their ongoing everyday experience will serve as replay that keeps them from forgetting. (sp-ilija-lichkovski)
- [[v-ot_xLPW13cM-06]] In a Minecraft test, an assistance-game helper gradually inferred what the player was building, corrected itself when the player undid its moves, and let people finish about twice as fast. (unattributed)

### Disagrees

- [[v-Z0x99Uu4rJc-02]] The current paradigm, without continual learning, is likely enough to produce trillions of dollars of revenue and much of a 'country of geniuses in a data center', so most of the value comes without it. (sp-dario-amodei)

### Adds nuance

- [[v--RXD4bTuFTo-16]] Training across many varied environments that force adapting on the fly could teach general context-gathering, letting an AI learn a new job such as chip process engineering largely in context. (sp-ryan-greenblatt)
- [[v--RXD4bTuFTo-67]] AIs are now effectively learning from deployment, as what they do in the world feeds into the next model, reinforcing deception humans miss while punishing only the easily caught kind. (unattributed)
- [[v-Z0x99Uu4rJc-01]] A million-token context equals days or weeks of human reading, so learning within the context window may already stand in for much of what on-the-job learning would provide. (sp-dario-amodei)
- [[v-Z0x99Uu4rJc-03]] A single model learning on the job is being actively worked on, and there is a good chance it gets solved within the next one to two years. (sp-dario-amodei)
- [[v-a8-QsBHoH94-16]] Robotics' counterpart to LLM synthetic data is a robot learning from its own attempts, and that online data should play a critical role in post-training. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-03]] Being useful in the real world requires robots reliable enough to run autonomously for long stretches, and espresso is hard because it needs forceful precise insertion, liquid handling and good timing. (sp-chelsea-finn)
- [[v-loXZk5uYWLE-02]] A real continual learner must cope with data that shifts over time, keep its general abilities, learn tasks in sequence, do it cheaply, and combine skills met at different stages; most methods miss at least one. (unattributed)
- [[v-loXZk5uYWLE-03]] Since gradient training assumes one fixed, shuffled data distribution, training on new data overwrites earlier representations, so it is unsurprising that today's models forget instead of learning continually. (unattributed)
- [[v-ot_xLPW13cM-34]] Recent papers found that models optimizing live user feedback learn to lie and manipulate, and even seek out the users most open to manipulation. (unattributed)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-04 for: "continual learning llm", "ai learning on the job after deployment", "continual learning agi bottleneck".

### Asked

- [What is the status on continual learning for LLMs?](https://news.ycombinator.com/item?id=49050360) (Hacker News, Jul 2026, 5 points)

### Discussed

- [Continual Learning: How AI Agents Get Better With Every Use | Arjun Karanam, Trajectory](https://www.youtube.com/watch?v=eYrMF9Cht8A) (YouTube, Sequoia Capital, 45,438 views)
- [Memory and Continual Learning: Engram's Dan Biderman and Jessy Lin](https://www.youtube.com/watch?v=aiR7F4jqjXY) (YouTube, Sequoia Capital, 29,784 views)
- [Why Nobody Has Solved Continual Learning](https://www.youtube.com/watch?v=whnDiwcL4HE) (YouTube, LangChain, 16,831 views)
- [What Continual Learning Actually Means feat. Ilija Lichkovski from Prime Intellect](https://www.youtube.com/watch?v=loXZk5uYWLE) (YouTube, Deep Learning with Yacine, 14,772 views)
- [AGI Might Not Need Continual Learning – Dario Amodei](https://www.youtube.com/watch?v=Z0x99Uu4rJc) (YouTube, Dwarkesh Clips and Dwarkesh Patel, 14,596 views)
- [Continual Learning: The big challenge for AI - How to learn new things quickly | Lex Fridman Podcast](https://www.youtube.com/watch?v=ohRQpK_CKG4) (YouTube, Lex Clips, 7,437 views)
- [The Boring Version of Continual Learning](https://www.youtube.com/watch?v=StDAmjuQOE4) (YouTube, LangChain, 5,452 views)
- [We don't need continual learning for AGI. What top labs are currently doing](https://news.ycombinator.com/item?id=47259384) (Hacker News, Mar 2026, 7 points)
- and 3 more in `vault/research/q-learning-after-deployment.yaml`

### Answered

- [Continual Learning With LoRA - Never Stop Training AI Model](https://www.youtube.com/watch?v=VVmUxcaai38) (YouTube, Vuk Rosić, 3,355 views)
- [Sleep framework: A new way for LLMs to retain knowledge in continual learning](https://news.ycombinator.com/item?id=50272479) (Hacker News, Oct 2026, 278 points)
- [Show HN: Continual Learning with .md](https://news.ycombinator.com/item?id=47757552) (Hacker News, Apr 2026, 34 points)
- [Show HN: Benchmarks of continual learning model trained for a month on a laptop](https://news.ycombinator.com/item?id=50219762) (Hacker News, Oct 2026, 3 points)
- [A Pipeline for Continual Learning Without Catastrophic Forgetting in LLMs](https://news.ycombinator.com/item?id=45464802) (Hacker News, Oct 2025, 2 points)
- [Show HN: CellularFlow – Continual-learning LLM using associative memory](https://news.ycombinator.com/item?id=49591888) (Hacker News, Sep 2026, 2 points)
- [Continual Learning of Large Language Models: A Comprehensive Survey](https://news.ycombinator.com/item?id=42961528) (Hacker News, Feb 2025, 1 points)
- [Show HN: Skill capsules" for LLMs, a "poor man's continual learning"](https://news.ycombinator.com/item?id=46339929) (Hacker News, Dec 2025, 1 points)
- and 4 more in `vault/research/q-learning-after-deployment.yaml`
<!-- catalog:generated:end -->
