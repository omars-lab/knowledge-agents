---
id: q-open-model-safety-removal
question: Can the safety training of an openly released model be stripped out by anyone who has its weights?
theme: t-safety
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-ai-safety-guarantees, reason: stripping safety from open weights is one case of whether a model's limits can be made unbreakable at all}
asked_by:
  - {source: v-0704iLc55Fs, at: 663}
search_terms: [open weight model safety removal, refusal direction ablation, fine-tuning away safety open models]
visibility: public
---

# Can the safety training of an openly released model be stripped out by anyone who has its weights?

Once a model's weights are published, anyone can change them. Researchers have shown that a model's refusals can be switched off with a small edit, so people ask whether open models can keep any safety at all and what that means for releasing them.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 49th of 53** (score 7): 1 separate speaker answers it; discussed in 19 web links (YouTube 15, Hacker News 3, arXiv 1); discussed on the web in the year before it was researched.
- **Answered here by** 1 speaker: [[sp-yoshua-bengio]].
- **On the web** (checked 2026-12-05): 19 relevant links: Hacker News 3, arXiv 1, YouTube 15. First seen Nov 2023, last seen Nov 2026.
- **Where it comes up most:** Hacker News (3), arXiv cs.AI (1), Seth Chandler (1), Devsplainers (1).
- **What the links do:** 0 ask it, 6 discuss it, 13 answer it.
- **Couldn't check:** Reddit (HTTP 403 from reddit); X (X has no open search without a paid API key).

## Answers

### Agrees

- [[v-gSAYmPY7YYY-07]] Anyone with an open-weight model can delete its guardrail code and fine-tune it to do things it would otherwise refuse, so its safeguards can be removed. (sp-yoshua-bengio)
- [[v-gSAYmPY7YYY-08]] Having the weights and inference code makes it easier to optimize adversarial inputs and to fine-tune a model on new data so it performs better at a malicious task. (sp-yoshua-bengio)

### Adds nuance

- [[v-gSAYmPY7YYY-06]] Open-weight models help research, startups and deployment, but releasing them is irreversible: copies spread, so unlike a proprietary model they cannot be withdrawn or patched. (sp-yoshua-bengio)
- [[v-gSAYmPY7YYY-09]] A provider can watch every query to a closed model, but an open model run on users' own machines cannot be monitored, so risk evaluation methods built for closed models do not carry over. (sp-yoshua-bengio)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-05 for: "open weight model safety removal", "refusal direction ablation", "fine-tuning away safety open models".

### Discussed

- [Uncensored AI Costs $5 to Make. Nobody Can Stop It.](https://www.youtube.com/watch?v=EArYx3GZSlQ) (YouTube, Devsplainers, 306,561 views)
- [Yoshua Bengio: The Current State of Al Safety and Open-Weight Models](https://www.youtube.com/watch?v=gSAYmPY7YYY) (YouTube, Concordia AI, 554 views)
- [Uncensored Local AI Models Explained: Safety Training, Open Weights, Privacy and the Law (Part 2)](https://www.youtube.com/watch?v=30LsiSj3RSU) (YouTube, Neurotrophic , 94 views)
- [Open source AI need to look at Section 4.6 of Biden's Executive Order](https://news.ycombinator.com/item?id=38107077) (Hacker News, Nov 2023, 8 points)
- [Open-Weight Model Safety Customization Risks | AI_Hacking AI_Hacking Defense AI-Hacking_Threats](https://www.youtube.com/watch?v=fvLsDULDDYI) (YouTube, Full IT Operations Courses, 6 views)
- [GPT-4's Refusal Is One Line of Code You Can Delete](https://www.youtube.com/watch?v=mPh0zBGn708) (YouTube, The Neural Shade, 2 views)

### Answered

- [I Removed an AI's Ability to Say No (Refusal Ablation Explained)](https://www.youtube.com/watch?v=prcXZuXblxQ) (YouTube, Agents with Adam, 2,635,344 views)
- [AI Censorship Is Just a Direction — Heretic Removes It Automatically](https://www.youtube.com/watch?v=jNdfnA2wSv4) (YouTube, NovatronIT, 1,216 views)
- [How does uncensored AI work? Abliteration explained](https://www.youtube.com/watch?v=0qfz9mGnsPE) (YouTube, Neural Activation, 477 views)
- [Removing Safety Training from Open-Weight AI Models: How It Works and What the Law Can Do](https://www.youtube.com/watch?v=NA87QSvue6Q) (YouTube, Seth Chandler, 273 views)
- [Show HN: I Created ErisForge, a Python Library for Abliteration of LLMs](https://news.ycombinator.com/item?id=42842123) (Hacker News, Jan 2025, 140 points)
- [Refusal Direction Ablation: Strip LLM Guardrails Without Retraining (2024 Paper)](https://www.youtube.com/watch?v=fvoYRlx9sfU) (YouTube, Model Under Attack, 80 views)
- [Insight Engine: The Geometry of Refusal](https://www.youtube.com/watch?v=K80lYyn5IrE) (YouTube, Tigger The Rat Terrier (Tigger), 32 views)
- [5.2 Orthogonal Subspace Projections & Refusal Ablation | How Models Form & Enforce Safety Boundaries](https://www.youtube.com/watch?v=NaYKE79KRb4) (YouTube, Adsorp AI, 19 views)
- and 5 more in `vault/research/q-open-model-safety-removal.yaml`
<!-- catalog:generated:end -->
