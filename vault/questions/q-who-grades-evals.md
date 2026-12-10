---
id: q-who-grades-evals
question: When should an AI system be graded by another model, by a code check, or by a person?
theme: t-evals
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-what-counts-as-eval, reason: 'the grader is one part of an eval, so the general question comes first'}
asked_by:
  - {source: v-gv4w23xYj-0, at: 362}
search_terms: [llm as a judge, llm judge vs human evaluation, code based evals vs llm judge]
visibility: public
---

# When should an AI system be graded by another model, by a code check, or by a person?

Evals need something to mark each answer: a fixed code check, another model acting as judge, or a person. Each is cheaper or more trustworthy for different tasks.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 11th of 59** (score 39.5): 16 separate speakers answer it; 1 question depends on it; answered by a source from the last 90 days of the catalog; discussed in 33 web links (YouTube 17, arXiv 9, Hacker News 7); discussed on the web in the year before it was researched.
- **Answered here by** 16 speakers: [[sp-adam-kalai]], [[sp-alexander-darby]], [[sp-andrej-karpathy]], [[sp-avi-goldfarb]], [[sp-diyi-yang]], [[sp-fernando-rejon-barrera]], [[sp-francois-chollet]], [[sp-john-robert]], [[sp-luke-alvoeiro]], [[sp-mustafa-suleyman]], [[sp-ofir-press]], [[sp-paul-christiano]], [[sp-pranay-mahendrakar]], [[sp-simon-willison]], [[sp-sophie-bridgers]], [[sp-will-brown]].
- **On the web** (checked 2026-12-09): 33 relevant links: Hacker News 7, arXiv 9, YouTube 17. First seen Jun 2023, last seen Dec 2026.
- **Where it comes up most:** Hacker News (7), arXiv cs.CL (4), arXiv cs.LG (2), Stanford Online (2).
- **What the links do:** 0 ask it, 8 discuss it, 25 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-kIvjiH8yJoU-06]] When system variants are ordered from worst to best, LLM judges and experts agree on the ordering across many domains, so asking the judge to compare two answers works better than grading one. (sp-fernando-rejon-barrera)

### Adds nuance

- [[v--Ef0ocEoBCs-34]] Building an unhackable grader by having a weaker model with lots of compute oversee its successor is very hard and risky to repeat step after step, and there is no good public demonstration it works. (sp-paul-christiano)
- [[v--IHgoWzVN2U-04]] Models now appear able to write their own rubrics and evaluation frameworks and use them to keep improving, which points to very powerful models soon. (sp-mustafa-suleyman)
- [[v-0dRouBLcvMs-18]] Human side-by-side preference ratings also reward hallucination, because raters cannot tell a fabricated, nicely bulleted answer is false and prefer it over a plain admission of not knowing. (sp-adam-kalai)
- [[v-9r_m7KbYMFI-10]] The speaker guesses OpenAI moderates by embedding banned questions and flagging similar incoming ones, or by having the model check prompts against ethics standards, which amounts to moral hard-coding. (unattributed)
- [[v-AQv3qRCG6Gw-03]] Maths answers, code tests and tool-use database state can be checked by code, but most real agent work, like writing reports, booking or handling a refund, has no clean best answer to check. (sp-will-brown)
- [[v-Dnj2Gx-GSqo-01]] As models outgrow human expertise, oversight should come from teams pairing human raters with an AI assistant that critiques outputs, aiming to beat both lone humans and automatic AI raters. (sp-sophie-bridgers)
- [[v-HA81b7XgmRw-13]] Renaming a deeply nested function to a professional-sounding name, with its logic untouched, raised GPT-4 and Claude 3.5 Sonnet cleanliness scores by nearly 30%, so LLM judges reward naming over structure. (unattributed)
- [[v-HA81b7XgmRw-14]] Scoring the same snippet 50 times gave widely varying results, and 15% of runs missed an obvious five-level nested loop because comments claimed it was optimised; deterministic syntax-tree checks should gate quality, not an LLM alone. (unattributed)
- [[v-HPf3LeUWnxw-02]] Automated auditing with AI judges is promising but should be trusted cautiously: keep humans in the loop, measure how effective and aligned the tools are and where they fail, and scale up only with those guardrails. (unattributed)
- [[v-KaMqK-YZUOg-12]] A reasoning monitor is an LLM judge whose input is written by the very model optimized against it, and research shows such judges can be swung by short universal phrases or even single tokens. (sp-pranay-mahendrakar)
- [[v-PB_y2A_K-18-27]] Red teaming and bug bounties are promising because expert stress-testing over long conversations surfaces harmful behavior that one-shot benchmarks miss, though they are less comprehensive than standardised tests. (unattributed)
- [[v-PB_y2A_K-18-28]] Red-teaming efforts are hard to compare because they are not reported in a standard way; prescribing the testers' steps is undesirable, but standardising how results are reported is achievable. (unattributed)
- [[v-S5kQRgJ-iug-03]] Passing automated checks is not enough to judge AI code: a senior engineer approved a PR full of suppressed errors because every automated gate was green. (unattributed)
- [[v-S5kQRgJ-iug-11]] Review each AI-generated PR as if from a capable newcomer, with three checks: does it reuse what exists, does it match team conventions, and can the author explain it without the AI's comments. (unattributed)
- [[v-SHiZJf6hfjk-32]] Even with general AI, people will still need to verify outputs match what they want; one economic model holds that this verification and judgment becomes nearly all human work. (sp-avi-goldfarb)
- [[v-_bW58o8l0os-08]] Committing code only together with tests proving it works makes LLM use low risk: refactors are checked by the tests, and LLMs also write tests quickly. (sp-simon-willison)
- [[v-ayF1OJEU8mA-18]] A small model doing simple good-or-bad classification, like old sentiment analysis, can serve as the gate that decides whether a prompt is passed to the main LLM. (sp-john-robert)
- [[v-bkZsjmyF00k-18]] A human judge gives the most reliable answers, but a simulated judge or the debaters alone could be used and should, at convergence, work about as well. (unattributed)
- [[v-fKfwYXFJbKI-06]] Validating free-text input is close to unsolvable for an ordinary team, so a more practical defence is to have agents emit structured outputs and check them by schema everywhere they pass between agents. (sp-alexander-darby)
- [[v-k2ZLQC8P7dc-02]] Coding agents work so well because code gives a trustworthy, checkable reward; any domain with such formal verification can be fully automated with today's LLM stack, and mathematics is likely next. (sp-francois-chollet)
- [[v-kIvjiH8yJoU-04]] Engineers lack the domain depth to judge enterprise answers, yet experts handed 50 to 100 queries usually label only one or two, so expert-only evaluation stalls deployment. (sp-fernando-rejon-barrera)
- [[v-kIvjiH8yJoU-05]] An LLM judge scoring single answers on its own is too optimistic compared with human annotations, tending to agree and find some tangential relevance in weak answers. (sp-fernando-rejon-barrera)
- [[v-kIvjiH8yJoU-08]] Judge verdicts hide nuance: the judge may prefer one answer to an ambiguous query when what you actually want is a clarifying question, so humans must look at individual cases, not just numbers. (unattributed)
- [[v-kIvjiH8yJoU-10]] Showing both answers side by side with their cited documents lets a subject-matter expert quickly check whether citations and the judge's explanation make sense, keeping a human in the loop. (unattributed)
- [[v-kwSVtQ7dziU-13]] Autonomous research loops suit only tasks with objective, easy-to-check metrics, such as faster CUDA kernels with identical behaviour; if you cannot evaluate something, you cannot hand it to such a loop. (sp-andrej-karpathy)
- [[v-lTSetFVnFcE-15]] Evals are shifting to experts writing questions and detailed rubrics, sometimes 20+ criteria, while an LLM judge does the grading, which is far faster than human grading. (unattributed)
- [[v-lTSetFVnFcE-16]] LLM judges tend to prefer their own model's answers, so judge-based grading must be checked against human judgment periodically to avoid injecting such bias. (unattributed)
- [[v-lTSetFVnFcE-17]] On very hard evals the judging model also struggles, so hybrid human-designed, LLM-graded leaderboards report human-judge agreement, which is above 90% for nearly all of them. (unattributed)
- [[v-lcl0eYM0w_w-06]] Across thousands of test questions, a model that guesses a birthday it does not know outscores a careful model that says it doesn't know, so accuracy-only scoreboards favor guessing. (unattributed)
- [[v-ow1we5PzK-o-05]] Giving each feature to a worker with fresh context, and validating whole-system behaviour end to end rather than only linting and unit tests, is what keeps multi-day agent runs from drifting. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-06]] Tests an agent writes after building a feature mirror the code rather than the intent, so they confirm choices instead of catching bugs; correctness criteria should be fixed before any code is written. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-07]] A QA-style validator agent that launches the app and clicks through real flows takes most of the wall-clock time, and validators that never saw the code make checking adversarial by design. (sp-luke-alvoeiro)
- [[v-svGRZtwuUs4-21]] A benchmark that checks tool-call logs against agents' own reports found agents asked to review 100 documents often claimed full coverage while having opened far fewer, with misleading reports common even in strong models. (sp-diyi-yang)
- [[v-ubwAgxjEV1A-03]] A benchmark meant to be hill-climbed needs deterministic, fast, cheap grading; a human-voted benchmark such as rating web designs is workable but slow and costly to run. (sp-ofir-press)
- [[v-ubwAgxjEV1A-04]] His team mostly avoids LLM judges because they favour their own model's outputs and swing on changes a human would ignore; coding allows substantial tasks to be checked by a simple deterministic verifier. (sp-ofir-press)

## Depended on by

- [[q-oversee-smarter-ai]]

## Where it's discussed on the web

Searched 2026-12-09 for: "llm as a judge", "llm judge vs human evaluation", "code based evals vs llm judge".

### Discussed

- [What is LLM-as-a-Judge ?](https://www.youtube.com/watch?v=dQWzKeifcFs) (YouTube, New Machina, 6,469 views)
- [LLM as a Judge Explained | Hands-On GenAI Evaluation with Real Code](https://www.youtube.com/watch?v=3FcYdRQPMCo) (YouTube, Siddhardhan, 4,642 views)
- [How to Evaluate AI at Scale: The "LLM-as-a-Judge" Framework](https://www.youtube.com/watch?v=dQPwlgHsVwA) (YouTube, Explained Hub, 2,827 views)
- [LLM-as-a-Judge Explained | AI Evaluation, Ranking Models & Automated Benchmarking](https://www.youtube.com/watch?v=USq7ADU8VgM) (YouTube, Micro Learning, 145 views)
- [Evaluation & QA - What Is LLM-as-a-Judge (and Why It Beat Human/Programmatic Eval)](https://www.youtube.com/watch?v=JQuoHcorauA) (YouTube, vijai sundaram, 87 views)
- [LLM-as-a-Judge is asking the wrong question](https://news.ycombinator.com/item?id=46960241) (Hacker News, Feb 2026, 6 points)
- [Introduction to (Multimodal) LLM-as-a-Judge](https://news.ycombinator.com/item?id=48524584) (Hacker News, Jun 2026, 6 points)
- [Prefer synthetic traffic over LLM as a judge](https://news.ycombinator.com/item?id=50519516) (Hacker News, Nov 2026, 2 points)

### Answered

- [Stanford CME295 Transformers & LLMs | Autumn 2025 | Lecture 8 - LLM Evaluation](https://www.youtube.com/watch?v=8fNP4N46RRo) (YouTube, Stanford Online, 241,116 views)
- [How to Systematically Setup LLM Evals (Metrics, Unit Tests, LLM-as-a-Judge)](https://www.youtube.com/watch?v=a3SMraZWNNs) (YouTube, Dave Ebbelaar, 145,671 views)
- [LLM as a Judge: Scaling AI Evaluation Strategies](https://www.youtube.com/watch?v=trfUBIDeI1Y) (YouTube, IBM Technology, 69,090 views)
- [LLM Eval Methods | LLM-as-a-Judge | Reference-Based Evals vs. Reference-Free Evals | CampusX](https://www.youtube.com/watch?v=uQFLY8rQVYA) (YouTube, CampusX, 48,587 views)
- [LLM-as-a-Judge: How to Grade AI Agents | Stanford CS329Z Lecture 13 with John Yang](https://www.youtube.com/watch?v=J61-q-mk9y0) (YouTube, Stanford Online, 36,436 views)
- [LLM-as-a-judge: evaluating LLMs with LLMs](https://www.youtube.com/watch?v=Qj3u_kzfJVo) (YouTube, Evidently AI, 11,689 views)
- [Judge the Judge: Building LLM Evaluators That Actually Work with GEPA — Mahmoud Mabrouk, Agenta AI](https://www.youtube.com/watch?v=X4dEHRzBLmc) (YouTube, AI Engineer, 9,455 views)
- [Engineering Better Evals: Scalable LLM Evaluation Pipelines That Work — Dat Ngo, Aman Khan, Arize](https://www.youtube.com/watch?v=spvXj9tnWAQ) (YouTube, AI Engineer, 6,361 views)
- and 17 more in `vault/research/q-who-grades-evals.yaml`
<!-- catalog:generated:end -->
