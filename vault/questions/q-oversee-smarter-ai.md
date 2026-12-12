---
id: q-oversee-smarter-ai
question: How can people check an AI's work on tasks too hard for them to judge directly?
theme: t-safety
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-who-grades-evals, reason: supervising hard tasks is a harder case of choosing who or what marks an AI's answers}
asked_by:
  - {source: v-Rz1KrpuMU30, at: 120}
search_terms: [scalable oversight, ai safety via debate, supervising superhuman ai]
visibility: public
---

# How can people check an AI's work on tasks too hard for them to judge directly?

As models take on work beyond what their overseers can verify, a wrong or misleading answer can slip through. Researchers try ideas such as having models argue both sides for a judge, and ask whether any of them keep the judge from being fooled.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 57th of 59** (score 12): 3 separate speakers answer it; answered by a source from the last 90 days of the catalog; discussed in 33 web links (arXiv 18, YouTube 10, Hacker News 5); discussed on the web in the year before it was researched.
- **Answered here by** 3 speakers: [[sp-paul-christiano]], [[sp-sam-bowman]], [[sp-sophie-bridgers]].
- **On the web** (checked 2026-12-09): 33 relevant links: Hacker News 5, arXiv 18, YouTube 10. First seen May 2018, last seen Oct 2026.
- **Where it comes up most:** arXiv cs.AI (10), Hacker News (5), arXiv cs.LG (4), FAR․AI (3).
- **What the links do:** 0 ask it, 5 discuss it, 28 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-bkZsjmyF00k-01]] The aim of scalable oversight here is a method that lets language models answer factual questions beyond any human's reach, valuing answers that can be trusted over covering every question. (sp-sam-bowman)
- [[v-bkZsjmyF00k-02]] Reliably drawing true answers out of models matters for safety because the worst deception scenarios rely on models persuading people of falsehoods, and it can also help curb sycophancy problems in human-feedback training. (sp-sam-bowman)
- [[v-bkZsjmyF00k-03]] In the debate setup, two AI debaters with more knowledge than the human judge each argue one side, are rewarded by reinforcement learning on the judge's confidence, and must back factual claims with evidence so they cannot simply invent things. (sp-sam-bowman)
- [[v-bkZsjmyF00k-04]] Judges are told to resolve a debate confidently only after a fully convincing case, accepting many unresolved debates so that the ones resolved are right: precision over recall. (sp-sam-bowman)
- [[v-bkZsjmyF00k-05]] Debate is tested on reading questions about long stories that cannot be answered by skimming; debaters see the whole story while judges see only short excerpts the debaters choose, creating a knowledge gap. (sp-sam-bowman)
- [[v-bkZsjmyF00k-06]] A plain setup where one model argues and a human checks would lean too heavily on human reasoning being robust, so the adversarial second debater is kept as a redundant safeguard alongside the high-confidence rule. (sp-sam-bowman)
- [[v-bkZsjmyF00k-08]] Debate beat a single biased consultant by about ten percentage points in judge accuracy, suggesting the adversarial element helps people converge on true answers even if it is not strictly required in theory. (sp-sam-bowman)
- [[v-bkZsjmyF00k-09]] Debates also took less effort than consultancy, with transcripts about 68% as long, because a judge facing one consultant must ask many more probing questions to avoid missing something. (sp-sam-bowman)
- [[v-bkZsjmyF00k-10]] In early experiments with Claude 2 debaters and a fine-tuned Claude 2 judge, training debaters to win made the judge more accurate, even though absolute scores remain modest. (sp-sam-bowman)
- [[v-bkZsjmyF00k-11]] Even as optimized debaters gained about 100 Elo and the dishonest side grew more persuasive, the overall system produced more true answers and transcripts looked more like real arguments about evidence. (sp-sam-bowman)
- [[v-bkZsjmyF00k-12]] The story-based testbed caps how much debate can help, since long debates end up quoting the whole story and judges must be cut off from the web, so a harder expert-written science benchmark was built. (sp-sam-bowman)
- [[v-bkZsjmyF00k-13]] Questions in the new benchmark are answerable by experts in the subfield but defeat skilled outsiders searching the web for 30 to 45 minutes, giving a clear expertise gap for testing oversight. (sp-sam-bowman)
- [[v-bkZsjmyF00k-17]] Peer-review style truth seeking assumes people sincerely believe what they argue; since AI motives may be alien, an adversarial setup like a criminal trial, where every motive is suspect, fits better. (unattributed)

### Adds nuance

- [[v--Ef0ocEoBCs-54]] If AIs produce output tuned to please people rather than their best work, then as humans rely on them and understand less, AI-led research may drift away from reliable, trustworthy results. (sp-paul-christiano)
- [[v-0HaUD_olwQU-09]] Flaws in a benchmark problem are much easier to spot when comparing it against a very capable agent's best attempt than when reviewing the problem in the abstract. (unattributed)
- [[v-Dnj2Gx-GSqo-02]] Fact-checking makes a good testbed for scalable oversight because it is hard for people yet has fairly objective ground truth; a search-using AI assistant is tested on whether it lifts weaker raters toward expert accuracy. (sp-sophie-bridgers)
- [[v-Dnj2Gx-GSqo-03]] An AI fact-checking aid can raise average rater accuracy while hiding harm: on cases where the AI is wrong, assisted raters do worse than they would alone, a sign of over-trust. (sp-sophie-bridgers)
- [[v-bkZsjmyF00k-07]] In a months-long study with human debaters, judges reached about 84% accuracy yet still confidently chose the wrong answer on roughly 6 to 7% of questions, so making debate robust has no easy fixes. (sp-sam-bowman)
- [[v-bkZsjmyF00k-14]] The protocol basically works: debate pushes AI systems to help people answer questions they could not answer alone, though whether judges trained on checkable domains transfer to far harder ones is open. (sp-sam-bowman)
- [[v-bkZsjmyF00k-15]] Debate fails when even the simplest argument for the true answer is too complex for any human judge, such as when proof requires checking an exponential number of cases. (sp-sam-bowman)
- [[v-bkZsjmyF00k-16]] A major doubt is whether human judges have blind spots no training can remove; such systematic errors would undermine debate, and there is little evidence yet on how worried to be. (sp-sam-bowman)
- [[v-bkZsjmyF00k-18]] A human judge gives the most reliable answers, but a simulated judge or the debaters alone could be used and should, at convergence, work about as well. (unattributed)
- [[v-bkZsjmyF00k-19]] If both debaters miss the right theory, safety rests on the judge truly verifying evidence and logic; good debate cases may approach proofs, making reliable debates long, costly and not suited to everything. (unattributed)
- [[v-bkZsjmyF00k-20]] Debate is meant not as a consumer product but as a last-resort truth check run by a small, heavily trained group of judges, which limits the risk of debaters learning to exploit human blind spots. (unattributed)
- [[v-bkZsjmyF00k-21]] Careful judges probably learn to resist each fallacy once it is pointed out repeatedly; if human reasoning had deep uncorrectable flaws, debate would fail, as would much of science and democracy. (unattributed)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-09 for: "scalable oversight", "ai safety via debate", "supervising superhuman ai".

### Discussed

- [This is what happens when you let AIs debate](https://www.youtube.com/watch?v=WlWAhjPfROU) (YouTube, Machine Learning Street Talk, 11,338 views)
- [166. AI Safety Via Debate 1/2](https://www.youtube.com/watch?v=pFvRDrVzEZ0) (YouTube, AI Safety Reading Group, 270 views)
- [AI Self-Critique: The Key to Safe Superhuman Intelligence?](https://www.youtube.com/watch?v=xDMRK0RrFW4) (YouTube, Samer's AI News, 214 views)
- [Panel: Scalable Oversight of Agents in Regulated Industries](https://www.youtube.com/watch?v=RKVsDcFQfIY) (YouTube, Xoogler, 81 views)
- [No Agent Autonomy Without Scalable Oversight](https://news.ycombinator.com/item?id=47849336) (Hacker News, Apr 2026, 12 points)

### Answered

- [How to Align AI: Put It in a Sandwich](https://www.youtube.com/watch?v=5mco9zAamRk) (YouTube, Rational Animations, 183,056 views)
- [Sam Bowman - Adversarial Scalable Oversight for Truthfulness: Work in Progress](https://www.youtube.com/watch?v=bkZsjmyF00k) (YouTube, FAR․AI, 1,600 views)
- [Zachary Kenton - A Vision for Scalable Oversight (Alignment Workshop)](https://www.youtube.com/watch?v=KgtTpcGT3PU) (YouTube, FAR․AI, 882 views)
- [Scalable Oversight (Cheaper Validations) for Language Models](https://www.youtube.com/watch?v=XbsLmuTbKRk) (YouTube, Ruiqi Zhong, 811 views)
- [Sarah Schwettmann - Scalable Oversight and Understanding (Alignment Workshop)](https://www.youtube.com/watch?v=8oJW7hdbc2I) (YouTube, FAR․AI, 673 views)
- [Scalable Oversight: Building Better AI Judges (Rishub Jain)](https://www.youtube.com/watch?v=vUfUzCJDmow) (YouTube, Carnegie AI Safety Initiative, 602 views)
- [AI Safety via Debate](https://news.ycombinator.com/item?id=16994406) (Hacker News, May 2018, 4 points)
- [Scaling Laws for Scalable Oversight](https://news.ycombinator.com/item?id=43945154) (Hacker News, May 2025, 2 points)
- and 20 more in `vault/research/q-oversee-smarter-ai.yaml`
<!-- catalog:generated:end -->
