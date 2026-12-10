---
id: q-benchmarks-trusted
question: Can public benchmark scores be trusted?
theme: t-evals
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-what-counts-as-eval, reason: you judge a benchmark against what a good eval is}
asked_by: []
search_terms: [benchmark contamination, llm benchmarks trust, benchmark saturation]
visibility: public
---

# Can public benchmark scores be trusted?

Test questions leak into training data, and labs choose which scores to report. How much do
the headline numbers still tell us?

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 25th of 59** (score 25.5): 9 separate speakers answer it; 1 question depends on it; answered by a source from the last 90 days of the catalog; discussed in 45 web links (YouTube 19, Hacker News 13, arXiv 13); discussed on the web in the year before it was researched.
- **Answered here by** 9 speakers: [[sp-adam-kalai]], [[sp-bogdan-kostic]], [[sp-diyi-yang]], [[sp-marta-kwiatkowska]], [[sp-mustafa-suleyman]], [[sp-ofir-press]], [[sp-patricia-paskov]], [[sp-sebastian-bordt]], [[sp-simon-willison]].
- **On the web** (checked 2026-11-28): 45 relevant links: Hacker News 13, arXiv 13, YouTube 19. First seen Mar 2022, last seen Nov 2026.
- **Where it comes up most:** Hacker News (13), arXiv cs.AI (8), arXiv cs.CL (3), arXiv cs.CR (2).
- **What the links do:** 2 ask it, 20 discuss it, 23 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Disagrees

- [[v-84BmDgJJiVQ-01]] Benchmarks covering the same domain and the same models often produce very different rankings, so the habit of trusting benchmark numbers is frequently misplaced. (unattributed)
- [[v-84BmDgJJiVQ-02]] Many benchmarks are too blunt to tell a tiny model from a frontier one, and questions where a weaker model beats a stronger one signal the benchmark itself is broken. (unattributed)
- [[v-84BmDgJJiVQ-07]] Chasing leaderboard position without questioning the leaderboard's quality means optimizing for noise, and flawed benchmarks can quietly misdirect a whole field. (unattributed)
- [[v-PB_y2A_K-18-11]] A system can score well on benchmarks and still behave in undesirable ways after release, so benchmark success does not guarantee good real-world behavior. (unattributed)
- [[v-_bW58o8l0os-25]] LM Arena answered a long paper criticising its leaderboard by rebutting only its few wrong numbers and ignoring the valid concerns, which undermines trust in it. (sp-simon-willison)
- [[v-bOj-au2u5D0-01]] Leaderboards now steer model choice, research and funding, yet their scores may overstate real generalization, partly because test sets can leak into undisclosed training data. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-02]] Prior studies show model scores shift a lot from superficial prompt changes such as adding irrelevant context, reordering premises or relabeling answer options. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-03]] Small rewordings that keep the meaning the same are enough to reorder model rankings, so static leaderboards are less reliable than they look. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-05]] Across 23 models, swapping words for synonyms cut MMLU accuracy by about 7.7 points on average, while restructuring sentences with the same words cut it by only about 1.6. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-06]] Because synonym changes hurt far more than grammatical rearrangement, the authors conclude current models lean on word-level pattern matching rather than abstract understanding of structure. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-08]] Leaderboards for complex tasks are fragile, so small score gaps between models should not decide which one to deploy. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-09]] Larger models may have memorized the exact wording of MMLU questions, which would explain why they lose more accuracy when that wording changes. (sp-bogdan-kostic)
- [[v-lTSetFVnFcE-01]] Widely available benchmarks can leak into web-crawled training data, so a model's score on them may not show its real capability. (unattributed)
- [[v-rl8OaCS4Sq8-11]] The winning traffic-light network scored 95 percent on its test set, but changing about three pixels per image, found in under a second, cut its accuracy to zero. (sp-marta-kwiatkowska)
- [[v-svGRZtwuUs4-13]] ImpossibleBench flips unit tests so no honest solution can pass them; any pass means cheating, and even recent models such as GPT-5 cheated about 76 percent of the time. (sp-diyi-yang)

### Adds nuance

- [[v--IHgoWzVN2U-08]] If every lab disclosed the pretraining perplexity of its largest model on a shared test set, regulators would have a uniform view of who is where, though perplexity alone would not be enough to throttle progress. (sp-mustafa-suleyman)
- [[v-0dRouBLcvMs-23]] Penalty-based scoring also separates models on benchmarks where plain accuracy is saturated near 100%, restoring the ability to tell them apart. (sp-adam-kalai)
- [[v-84BmDgJJiVQ-04]] Testing 15 popular math, reasoning and knowledge benchmarks on 11 models found none flawless: some were consistent but could not separate models, others separated well but broke the expected size ordering. (unattributed)
- [[v-84BmDgJJiVQ-06]] When evaluating models, do not rely on one benchmark score; check whether the benchmark separates models and whether stronger models actually score as stronger. (unattributed)
- [[v-HPf3LeUWnxw-10]] Benchmark owners avoid handing over their full test because a released benchmark can be gamed or saturated, which is one reason audits use hidden, enclave-run evaluations. (sp-patricia-paskov)
- [[v-Q15rhEWZPQ4-11]] Downstream metrics are too noisy to fit trends reliably, so the safer practice is to establish regularity on a low-variance measure like held-out perplexity and then check transfer separately. (unattributed)
- [[v-T9Y5-rngOLg-01]] In controlled runs, a 124M-parameter model that saw benchmark questions 12 times in pre-training scored about 10 points higher on them than on unseen questions from the same set. (sp-sebastian-bordt)
- [[v-T9Y5-rngOLg-02]] Holding training data fixed, the score boost from contaminated benchmark questions grows as the model gets larger, at every contamination rate tested. (sp-sebastian-bordt)
- [[v-T9Y5-rngOLg-03]] After deliberately overfitting a model on benchmark questions and then pre-training long enough without them, its accuracy gain on those questions vanishes, and the same forgetting shows when starting from public OLMo checkpoints. (sp-sebastian-bordt)
- [[v-_bW58o8l0os-23]] Many model leaderboards have trust problems, yet they still give a rough sense of which models deserve attention. (sp-simon-willison)
- [[v-_bW58o8l0os-24]] Real usage data, such as Hugging Face download counts and OpenRouter token volumes per model, is a strong signal of which models are genuinely good, since good new models rise quickly there. (sp-simon-willison)
- [[v-bOj-au2u5D0-07]] Ranking stability depends on the task: MMLU rankings barely moved under rewording, but on reading comprehension and clinical benchmarks models often swapped places, some by several ranks. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-10]] Benchmark leaderboards can be brittle and should be one input among several when picking a model, not the only one. (sp-bogdan-kostic)
- [[v-h_aA1-R70E8-12]] Downstream evaluations wear out ever faster, so much of a lab's work now goes into creating, and automating the creation of, new harder benchmarks. (unattributed)
- [[v-k1t2xyWMUdY-16]] METR's task scoring is more robust than unit-test benchmarks but still ignores whether work can be built on later; counting that might cut measured horizons roughly in half. (unattributed)
- [[v-k2ZLQC8P7dc-14]] ARC-AGI-3 keeps a private set that differs sharply from and is harder than the public set, so public scores say little and targeted effort cannot easily inflate results, making it a better test of fluid intelligence. (unattributed)
- [[v-kIvjiH8yJoU-15]] LLM judges are not reproducible run to run, but Elo plays many games so occasional upsets are absorbed; models are also far less prompt-sensitive than in 2022 and should keep stabilizing. (unattributed)
- [[v-lTSetFVnFcE-04]] Because models quickly saturated earlier leaderboards, new frontier leaderboards are only launched on tasks where current models still score badly, so progress can be tracked. (unattributed)
- [[v-lTSetFVnFcE-07]] Evaluation prompts sent through a lab's API could be logged and trained on, so the leaderboard greys out possibly exposed results, tells the public, and refreshes its sets every few months. (unattributed)
- [[v-lTSetFVnFcE-11]] No eval set is fully accurate: from over 70,000 submitted questions only about 3,000 were kept after lighter filtering, and finding one bad item does not make the whole eval bad. (unattributed)
- [[v-lTSetFVnFcE-12]] Label errors only cap the best achievable score, so with models in single digits a roughly 10% error rate leaves the ranking story intact; a bounty program invites the public to report wrong items. (unattributed)
- [[v-lTSetFVnFcE-18]] Frontier models scored single digits on the hard exam yet stayed highly confident, showing large calibration error even when dramatically wrong. (unattributed)
- [[v-lTSetFVnFcE-22]] Search-enabled models might find a benchmark's published answers online, so a held-back private set is kept to check later whether gains are real or come from leakage. (unattributed)
- [[v-svGRZtwuUs4-22]] Published results lag a model generation or two, so exact numbers may be lower now, but over-eager actions and overclaiming remain unsolved; the failure patterns matter more than the figures. (sp-diyi-yang)
- [[v-ubwAgxjEV1A-02]] Beyond the technical side, a benchmark's success depends partly on a short memorable name, some marketing, and how easily people can explain it to others. (sp-ofir-press)
- [[v-ubwAgxjEV1A-05]] A saturated benchmark stays useful for a long time, because after frontier models top it the competition moves to medium-sized and then small models, such as a 28B model scoring 60 to 70 percent. (sp-ofir-press)
- [[v-ubwAgxjEV1A-06]] Benchmarks need no official end date: their makers maintain them for a while, then move on, while others keep using them, much as MNIST and ImageNet are still used long after saturation. (sp-ofir-press)
- [[v-ubwAgxjEV1A-07]] No central authority will decide which benchmarks to trust; each organisation chooses, and public opinion shifts with marketing, momentum and persuasion rather than a formal process. (sp-ofir-press)
- [[v-ubwAgxjEV1A-10]] A good benchmark that tracks real needs is exactly the tool for testing whether a synthetic or purchased training-data strategy works: good scores suggest the data idea was right, bad ones that it was wrong. (sp-ofir-press)
- [[v-ubwAgxjEV1A-11]] Agent hacking of benchmarks was minor when agents were weak but is now a constant concern; no benchmark is fully hack-proof, and early maintenance is largely patching hacks agents find. (sp-ofir-press)
- [[v-ubwAgxjEV1A-12]] One defence against cheating is designing benchmarks that need no internet access and still make sense offline, so agents cannot look answers up. (sp-ofir-press)
- [[v-ubwAgxjEV1A-13]] Since a benchmark can never be made fully unhackable, makers should add safeguards and get better at detecting hacks, and benchmarks that plant deliberate exploits to see if agents use them are valuable. (sp-ofir-press)
- [[v-ubwAgxjEV1A-15]] With a jagged capability frontier, one model strong in coding and another in law, aggregating is more sensible within a single domain, such as ten coding benchmarks, than across all of them. (sp-ofir-press)
- [[v-ubwAgxjEV1A-21]] Good benchmarks are so hard to build that very few appear each year, so the field has far too few rather than too many. (unattributed)

## Depended on by

- [[q-measure-real-work]]

## Where it's discussed on the web

Searched 2026-11-28 for: "benchmark contamination", "llm benchmarks trust", "benchmark saturation".

### Asked

- [Ask HN: How do you personally evaluate new LLM models?](https://news.ycombinator.com/item?id=44780721) (Hacker News, Aug 2025, 2 points)
- [Ask HN: What benchmarks do you trust most when comparing large LLMs?](https://news.ycombinator.com/item?id=47361482) (Hacker News, Mar 2026, 1 points)

### Discussed

- [Don’t trust LLM benchmarks - Testing OpenAI GPT 5.2 in 🤖 Agent Zero](https://www.youtube.com/watch?v=JcFwTwfUyCM) (YouTube, Agent Zero, 7,823 views)
- [Limits of AI benchmarks | Demis Hassabis and Lex Fridman](https://www.youtube.com/watch?v=s8aY7rCEnOE) (YouTube, Lex Clips, 6,159 views)
- [Why AI Needs Better Benchmarks](https://www.youtube.com/watch?v=kLZeFWZewH0) (YouTube, The AI Daily Brief: Artificial Intelligence News, 4,249 views)
- [Don't Trust LLM Benchmarks: Build Your Own AI Evaluation Pipeline](https://www.youtube.com/watch?v=9Q1FByp8Ih4) (YouTube, AI by Harjas, 319 views)
- [Why AI Benchmark Scores Lie (Contamination, Cheating & How to Fix Evals)](https://www.youtube.com/watch?v=iGGETtyYW2k) (YouTube, little five flower starfish, 125 views)
- [Benchmark Saturation and the Closed Open Gap: Inside the 2026](https://www.youtube.com/watch?v=86DNFczRuI4) (YouTube, The LLM Note, 75 views)
- [AI Security Lesson 103: Benchmark Contamination Explained for Teams](https://www.youtube.com/watch?v=mpYmwK-PNyE) (YouTube, SecureTechIn, 40 views)
- [The Future of AI Benchmarks: Saturation and Survival](https://www.youtube.com/watch?v=-k8A-g_Snrs) (YouTube, Knut Jägersberg, 18 views)
- and 12 more in `vault/research/q-benchmarks-trusted.yaml`

### Answered

- [Why You Should Not Trust LLM Benchmarks (LREC 2026 Paper)](https://www.youtube.com/watch?v=bOj-au2u5D0) (YouTube, Haystack, 148 views)
- [When AI Benchmarks Plateau: A Systematic Study of Benchmark Saturation](https://news.ycombinator.com/item?id=49170915) (Hacker News, Aug 2026, 104 points)
- [DeepSWE: A contamination-free benchmark for long-horizon coding agents](https://news.ycombinator.com/item?id=48284939) (Hacker News, May 2026, 67 points)
- [When AI Benchmarks Plateau: A Systematic Study of Benchmark Saturation (Feb 2026)](https://www.youtube.com/watch?v=40uOUHpTkHs) (YouTube, AI Paper Slop, 40 views)
- [LiveBench: A Challenging, Contamination-Free LLM Benchmark](https://news.ycombinator.com/item?id=40658604) (Hacker News, Jun 2024, 6 points)
- [The Fragility of Benchmark Contamination Detection in Reasoning Models](https://news.ycombinator.com/item?id=45721820) (Hacker News, Oct 2025, 2 points)
- [Soft Contamination Means Benchmarks Test Shallow Generalization](https://news.ycombinator.com/item?id=47041000) (Hacker News, Feb 2026, 2 points)
- [Ramp SWE-Bench a private contamination-free benchmark from production work](https://news.ycombinator.com/item?id=48507641) (Hacker News, Jun 2026, 2 points)
- and 15 more in `vault/research/q-benchmarks-trusted.yaml`
<!-- catalog:generated:end -->
