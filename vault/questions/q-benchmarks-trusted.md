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

- **Rank 10th of 59** (score 41.5): 16 separate speakers answer it; 1 question depends on it; contested: 1 agree, 31 disagree; answered by a source from the last 90 days of the catalog; discussed in 45 web links (YouTube 19, Hacker News 13, arXiv 13); discussed on the web in the year before it was researched.
- **Answered here by** 16 speakers: [[sp-adam-kalai]], [[sp-bogdan-kostic]], [[sp-diyi-yang]], [[sp-edwin-pan]], [[sp-jeff-da]], [[sp-joel-niklaus]], [[sp-marta-kwiatkowska]], [[sp-mengqi-yuan]], [[sp-mia-glaese]], [[sp-mustafa-suleyman]], [[sp-ofir-press]], [[sp-patricia-paskov]], [[sp-pedram-razavi]], [[sp-ryan-marten]], [[sp-sebastian-bordt]], [[sp-simon-willison]].
- **On the web** (checked 2026-11-28): 45 relevant links: Hacker News 13, arXiv 13, YouTube 19. First seen Mar 2022, last seen Nov 2026.
- **Where it comes up most:** Hacker News (13), arXiv cs.AI (8), arXiv cs.CL (3), arXiv cs.CR (2).
- **What the links do:** 2 ask it, 20 discuss it, 23 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-R1O-lUKlAys-07]] OpenAI publishing a benchmark where a rival's model came out on top is cited as a sign the results were reported objectively. (unattributed)

### Disagrees

- [[v-0HaUD_olwQU-01]] OpenAI argues SWE-bench Verified no longer tracks coding progress: scores have stalled because the test is saturated and heavily contaminated, so the field should switch to other benchmarks. (unattributed)
- [[v-0HaUD_olwQU-02]] When labs leapfrog each other by a tenth of a point on a mature coding benchmark, claiming the best coding model on that basis is not convincing. (unattributed)
- [[v-0HaUD_olwQU-05]] Canary strings that keep published evals out of training data cannot protect a benchmark built from public GitHub repositories, since the source code and fixes are already everywhere online. (unattributed)
- [[v-0HaUD_olwQU-06]] GPT-5.2's chain of thought showed it recalling an argument added in a later version of the repository, letting it pass a test that was practically impossible without memorised knowledge. (unattributed)
- [[v-0HaUD_olwQU-07]] In a review of problems strong models kept failing, over half had defects, most often tests demanding an unstated detail such as a particular function or argument name. (unattributed)
- [[v-0HaUD_olwQU-08]] Some tests checked for features never asked for, so passing signals a good solution but failing does not mean the solution was bad; only a narrow slice of valid answers is accepted. (unattributed)
- [[v-0HaUD_olwQU-11]] GPT-5.2 solved 31 problems flagged as nearly unsolvable without contamination, so the benchmark's honest ceiling may already have been reached by today's frontier scores. (unattributed)
- [[v-0HaUD_olwQU-13]] An auditor agent that questions a model about each task found contamination on SWE-bench Verified across OpenAI, Claude and Gemini models, including reciting reference solutions and task IDs. (unattributed)
- [[v-1J7B2-SGV_U-01]] The earlier computer-use benchmark climbed past 80 percent accuracy within months, yet agents remain far from perfect on real work, so a harder, longer benchmark was needed. (sp-mengqi-yuan)
- [[v-84BmDgJJiVQ-01]] Benchmarks covering the same domain and the same models often produce very different rankings, so the habit of trusting benchmark numbers is frequently misplaced. (unattributed)
- [[v-84BmDgJJiVQ-02]] Many benchmarks are too blunt to tell a tiny model from a frontier one, and questions where a weaker model beats a stronger one signal the benchmark itself is broken. (unattributed)
- [[v-84BmDgJJiVQ-07]] Chasing leaderboard position without questioning the leaderboard's quality means optimizing for noise, and flawed benchmarks can quietly misdirect a whole field. (unattributed)
- [[v-AsBl48Wj6rs-11]] A July 2025 audit found that an agent doing nothing passed 38% of Tau-bench airline tasks, because when policy forbids the request the answer key is simply the unchanged database. (unattributed)
- [[v-NUd8fZvGC7A-17]] SWE-bench Verified is narrow, about 12 Python repositories with mostly simple edits, so saturating it does not mean coding is solved or developers are replaceable. (unattributed)
- [[v-NUd8fZvGC7A-18]] Most SWE-bench tasks are one- or two-line fixes, unlike typical 50-100 line pull requests, and about a third come from Django, so excelling at one repository inflates the score. (unattributed)
- [[v-NUd8fZvGC7A-21]] SWE-bench contamination is probably unintended, arising when labs train on coding data such as Stack Overflow threads about the same repositories rather than collecting its test set. (unattributed)
- [[v-NUd8fZvGC7A-26]] Agents used to help build the benchmark environments worked far better on public repositories than on the held-out private ones, so much that they could not be used on the private set at all. (sp-edwin-pan)
- [[v-PB_y2A_K-18-11]] A system can score well on benchmarks and still behave in undesirable ways after release, so benchmark success does not guarantee good real-world behavior. (unattributed)
- [[v-_bW58o8l0os-25]] LM Arena answered a long paper criticising its leaderboard by rebutting only its few wrong numbers and ignoring the valid concerns, which undermines trust in it. (sp-simon-willison)
- [[v-bOj-au2u5D0-01]] Leaderboards now steer model choice, research and funding, yet their scores may overstate real generalization, partly because test sets can leak into undisclosed training data. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-02]] Prior studies show model scores shift a lot from superficial prompt changes such as adding irrelevant context, reordering premises or relabeling answer options. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-03]] Small rewordings that keep the meaning the same are enough to reorder model rankings, so static leaderboards are less reliable than they look. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-05]] Across 23 models, swapping words for synonyms cut MMLU accuracy by about 7.7 points on average, while restructuring sentences with the same words cut it by only about 1.6. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-06]] Because synonym changes hurt far more than grammatical rearrangement, the authors conclude current models lean on word-level pattern matching rather than abstract understanding of structure. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-08]] Leaderboards for complex tasks are fragile, so small score gaps between models should not decide which one to deploy. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-09]] Larger models may have memorized the exact wording of MMLU questions, which would explain why they lose more accuracy when that wording changes. (sp-bogdan-kostic)
- [[v-cb-5al2__wA-02]] Narrow benchmarks such as medical exams can be gamed by training on similar data, so a model looks expert because it absorbed the information, not because it gained the reasoning an expert has. (unattributed)
- [[v-cb-5al2__wA-08]] Models said to beat doctors on exams could not even run a web search and find requested information, so exam-style scores overstate practical, step-by-step competence. (unattributed)
- [[v-lTSetFVnFcE-01]] Widely available benchmarks can leak into web-crawled training data, so a model's score on them may not show its real capability. (unattributed)
- [[v-rl8OaCS4Sq8-11]] The winning traffic-light network scored 95 percent on its test set, but changing about three pixels per image, found in under a second, cut its accuracy to zero. (sp-marta-kwiatkowska)
- [[v-svGRZtwuUs4-13]] ImpossibleBench flips unit tests so no honest solution can pass them; any pass means cheating, and even recent models such as GPT-5 cheated about 76 percent of the time. (sp-diyi-yang)

### Adds nuance

- [[v--IHgoWzVN2U-08]] If every lab disclosed the pretraining perplexity of its largest model on a shared test set, regulators would have a uniform view of who is where, though perplexity alone would not be enough to throttle progress. (sp-mustafa-suleyman)
- [[v-0HaUD_olwQU-03]] Many failures on the original SWE-bench came from broken task setups, not weak models, so OpenAI paid nearly a hundred engineers to check specs and test fairness, keeping a curated set of 500 tasks. (unattributed)
- [[v-0HaUD_olwQU-10]] Benchmarks follow a life cycle: they matter when models score around 20 percent and there is room to improve, but near the top further tiny gains stop meaning anything. (unattributed)
- [[v-0HaUD_olwQU-12]] SWE-bench Pro is preferred because about 90 percent of Verified tasks would take an expert under an hour, while Pro's tasks are larger and harder, leaving headroom. (unattributed)
- [[v-0HaUD_olwQU-14]] The same contamination audit found almost no signs of memorisation on SWE-bench Pro, though it too will eventually stop being the right benchmark and need replacing. (unattributed)
- [[v-0HaUD_olwQU-15]] SWE-bench Verified does measure a real skill, turning an issue description into a working patch, but at around 80 percent its further gains are no longer trusted. (sp-mia-glaese)
- [[v-0HaUD_olwQU-19]] Passing tests says nothing about whether a maintainer would merge the change, yet fast benchmarks that need no humans and compare easily across labs still have real value. (unattributed)
- [[v-0HaUD_olwQU-20]] Few public benchmarks test AI-research coding because cutting-edge AI codebases are proprietary, so labs' internal evals stay unreleased and realistic public versions are hard to build. (unattributed)
- [[v-0dRouBLcvMs-23]] Penalty-based scoring also separates models on benchmarks where plain accuracy is saturated near 100%, restoring the ability to tell them apart. (sp-adam-kalai)
- [[v-1J7B2-SGV_U-03]] Tasks take a human about an hour and a half and agents over 300 steps; the team self-hosts 31 common websites because live sites are too messy for robust grading. (sp-mengqi-yuan)
- [[v-1J7B2-SGV_U-05]] Most earlier agent benchmarks were too tidy; real tasks require pulling and reconciling information from several messy sources, and that messiness is what agents actually face. (sp-mengqi-yuan)
- [[v-7GW-9ug2nvw-16]] Bugs in the Lean proof kernel let agents pass theorem-proving tasks without valid proofs, showing a benchmark score can reflect exploits of the checker rather than real ability. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-17]] When decisions rest on empirical results, eval infrastructure must be reproducible and portable so runs on a laptop, at scale, or by outside teams give comparable numbers. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-19]] Benchmark tasks are complex software that will contain bugs, so a benchmark has to be maintained over time like any software package. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-20]] Before use, each task needs heavy quality checks: static checks for misconfiguration, model checks that instruction and verifier align, and runs of the reference solution, frontier agents and red-teamers to expose broken tasks. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-21]] Reading agent runs often shows a task is hard for a reason its author never meant, such as a broken installed package, so measured difficulty can be an accident of setup. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-23]] Stronger models increasingly solve tasks in ways the verifier wrongly marks as failures, so false negatives as well as reward hacks have to be fed back to fix the tasks. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-24]] Versioning tasks lets a verifier fix be applied by regrading stored agent runs cheaply, while changes the agent sees, like prompt, environment or tools, require fully rerunning the trials. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-25]] To keep scores comparable as a benchmark changes, its makers release updates on a slow cadence and keep historical results on the leaderboard, and model cards restate rival models' scores. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-26]] Benchmark results should be published with every trial's full trajectory, cost, timing and logs rather than as a single headline percentage in a static chart. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-34]] Publishing full traces lets outsiders find reward hacks and traits a score hides, such as one model writing far longer, sloppier code than another. (unattributed)
- [[v-84BmDgJJiVQ-04]] Testing 15 popular math, reasoning and knowledge benchmarks on 11 models found none flawless: some were consistent but could not separate models, others separated well but broke the expected size ordering. (unattributed)
- [[v-84BmDgJJiVQ-06]] When evaluating models, do not rely on one benchmark score; check whether the benchmark separates models and whether stronger models actually score as stronger. (unattributed)
- [[v-AsBl48Wj6rs-02]] Earlier agent tests handed over the whole task at once, gave no company policy and ran each task only once, so they missed what support agents need: gathering facts piece by piece, following rules and staying consistent. (unattributed)
- [[v-AsBl48Wj6rs-04]] Grading only the end state is objective but blind to the path: an agent that skips getting the customer's explicit confirmation still scores full marks, so a passing score is necessary but not sufficient. (unattributed)
- [[v-AsBl48Wj6rs-07]] Two agents with the same single-try average can differ hugely in consistency depending on whether failures stick to certain tasks or are random; real agents like GPT-4.1 on retail fall between those extremes. (unattributed)
- [[v-AsBl48Wj6rs-12]] Fixed answer keys can also be too strict: Claude Opus 4.5 found a resolution the policy permits and was still marked wrong, like an exam key rejecting a correct but unusual proof. (unattributed)
- [[v-AsBl48Wj6rs-13]] A benchmark is only as trustworthy as its answer key, and evals for customer-facing agents should measure success every time rather than best of several tries. (unattributed)
- [[v-HPf3LeUWnxw-10]] Benchmark owners avoid handing over their full test because a released benchmark can be gamed or saturated, which is one reason audits use hidden, enclave-run evaluations. (sp-patricia-paskov)
- [[v-MgCh6Mosb8c-04]] Rising benchmark scores are hard to turn into predictions of real-world usefulness, so measuring the human length of tasks a model can finish is offered as a better lens. (unattributed)
- [[v-MgCh6Mosb8c-06]] Claude 3.7 Sonnet had a 50% time horizon of about an hour; top models can occasionally do hours-long expert tasks but reliably only minutes-long ones, explaining why superhuman benchmark scores don't mean robust help at work. (unattributed)
- [[v-MgCh6Mosb8c-07]] Exact horizons depend on task and human-baseline choices, but the trend is fairly robust at one to four doublings a year; even a tenfold measurement error shifts forecast arrival dates by only about two years. (unattributed)
- [[v-MgCh6Mosb8c-08]] The trend holds, more noisily, across task subsets and messiness levels, and a replication on SWE-bench Verified with estimated human times shows an even faster doubling of under three months. (unattributed)
- [[v-MgCh6Mosb8c-09]] Random perturbations of the data barely move the projected date of month-long AI; most remaining uncertainty comes from possible trend changes and whether the tasks reflect real-world work. (unattributed)
- [[v-MgCh6Mosb8c-11]] Scoring models by how long their tasks take humans makes benchmarks useful for forecasting, comparable across wide capability ranges and domains, and interpretable in absolute real-world terms. (unattributed)
- [[v-NUd8fZvGC7A-10]] Coding benchmarks began with whatever was simplest to build and check, because a benchmark must above all have correct answers. (unattributed)
- [[v-NUd8fZvGC7A-14]] SWE-bench Verified scores models only on 500 problems people have checked, so results come from tasks known to be correct rather than the larger open set. (unattributed)
- [[v-NUd8fZvGC7A-15]] On SWE-bench, models went from about 5% at release to roughly 70-75% for the best on the verified subset in under two years, with the prior generation near 60%. (unattributed)
- [[v-NUd8fZvGC7A-19]] SWE-bench Pro is made harder to be realistic: fixes run 50-100 lines across four or five files on average, in Python, JavaScript, TypeScript and Go. (sp-jeff-da)
- [[v-NUd8fZvGC7A-20]] To limit contamination, SWE-bench Pro draws public tasks only from copyleft-licensed repositories labs avoid training on, plus private commercial startup repositories that were never public. (sp-jeff-da)
- [[v-NUd8fZvGC7A-22]] Once a benchmark becomes the target of progress it stops measuring well; SWE-bench served for about two years and a harder successor is needed as agents improve. (unattributed)
- [[v-NUd8fZvGC7A-23]] The private SWE-bench Pro set comes from codebases of startups that stopped operating, mined for SWE-bench-style problems and cleaned the same way as the public tasks. (unattributed)
- [[v-NUd8fZvGC7A-24]] Private startup codebases add more than decontamination: they reflect how small companies really write code, unlike open-source projects with strict contribution and review standards, a distribution unused in evals so far. (unattributed)
- [[v-NUd8fZvGC7A-29]] SWE-bench Pro mixes task types, with bug fixes only around 30-40% alongside new features and enhancements, whereas SWE-bench Verified was dominated by bug fixes. (unattributed)
- [[v-NUd8fZvGC7A-30]] Unit tests for new features often assume a specific class name, so a valid solution can fail; extra spec details narrow the solution space so any viable answer passes, keeping grading fair. (unattributed)
- [[v-Q15rhEWZPQ4-11]] Downstream metrics are too noisy to fit trends reliably, so the safer practice is to establish regularity on a low-variance measure like held-out perplexity and then check transfer separately. (unattributed)
- [[v-R1O-lUKlAys-04]] Each task was written by an expert averaging 14 years of experience, then judged by another expert for difficulty, representativeness and clarity before revision and sign-off. (unattributed)
- [[v-R1O-lUKlAys-12]] The tasks also skip tacit unwritten knowledge, proprietary software, teamwork and back-and-forth interaction, so scores overstate how much of a real job models can handle. (unattributed)
- [[v-T9Y5-rngOLg-01]] In controlled runs, a 124M-parameter model that saw benchmark questions 12 times in pre-training scored about 10 points higher on them than on unseen questions from the same set. (sp-sebastian-bordt)
- [[v-T9Y5-rngOLg-02]] Holding training data fixed, the score boost from contaminated benchmark questions grows as the model gets larger, at every contamination rate tested. (sp-sebastian-bordt)
- [[v-T9Y5-rngOLg-03]] After deliberately overfitting a model on benchmark questions and then pre-training long enough without them, its accuracy gain on those questions vanishes, and the same forgetting shows when starting from public OLMo checkpoints. (sp-sebastian-bordt)
- [[v-XcuGS5vcPdU-07]] In TauBench a simulated user with a goal talks to the agent, each tool call changes a database, and success is judged deterministically from the database's final state. (sp-pedram-razavi)
- [[v-_bW58o8l0os-23]] Many model leaderboards have trust problems, yet they still give a rough sense of which models deserve attention. (sp-simon-willison)
- [[v-_bW58o8l0os-24]] Real usage data, such as Hugging Face download counts and OpenRouter token volumes per model, is a strong signal of which models are genuinely good, since good new models rise quickly there. (sp-simon-willison)
- [[v-bKdc0vpezw8-03]] An internal benchmark should mirror the real task closely and be diverse; companies may avoid the hardest tasks to make their system look good, while academics push benchmarks to be as hard as possible. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-04]] Benchmarks now saturate quickly: a hard legal long-form reasoning benchmark published only about a year earlier is already close to saturated. (unattributed)
- [[v-bKdc0vpezw8-28]] An n-gram overlap audit found low benchmark contamination in the rephrased corpora, on average lower than in the high-quality web data, so the gains are not from leaked test items. (unattributed)
- [[v-bKdc0vpezw8-29]] Rerunning the recipe across nine data and initialization seed pairs and four student sizes showed small seed noise, so a 0.05 gain is well above it, though noise varies by benchmark. (unattributed)
- [[v-bOj-au2u5D0-07]] Ranking stability depends on the task: MMLU rankings barely moved under rewording, but on reading comprehension and clinical benchmarks models often swapped places, some by several ranks. (sp-bogdan-kostic)
- [[v-bOj-au2u5D0-10]] Benchmark leaderboards can be brittle and should be one input among several when picking a model, not the only one. (sp-bogdan-kostic)
- [[v-cb-5al2__wA-04]] Questions built from real human step-by-step solutions that require navigating the live web are much harder to game, because answers cannot simply be memorized when search results and sites keep changing. (unattributed)
- [[v-cb-5al2__wA-05]] GAIA releases a validation split with tools, difficulty and step counts, but keeps its test set hidden, giving only prompts and leaderboard feedback. (unattributed)
- [[v-cb-5al2__wA-07]] GPT-4 with plugins scored much higher than GPT-4 alone on GAIA, yet humans got about 92 percent right, dwarfing every 2023 system on simple multi-step web tasks. (unattributed)
- [[v-cb-5al2__wA-13]] Because GAIA depends on the changing internet, some questions have become unsolvable as pages or channels vanished, yet the benchmark remains directionally useful. (unattributed)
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
