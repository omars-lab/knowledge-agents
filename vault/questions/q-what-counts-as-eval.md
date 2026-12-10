---
id: q-what-counts-as-eval
question: What makes a good eval for an AI model?
theme: t-evals
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on: []
asked_by: []
search_terms: [llm evals, llm evaluation, evaluating ai models]
visibility: public
---

# What makes a good eval for an AI model?

An eval is a test set and a way to grade it. Most claims about progress lean on one, so this
question comes first.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 2nd of 59** (score 72.5): 28 separate speakers answer it; 7 questions depend on it; answered by a source from the last 90 days of the catalog; discussed in 48 web links (Hacker News 17, arXiv 16, YouTube 15); discussed on the web in the year before it was researched.
- **Answered here by** 28 speakers: [[sp-adam-kalai]], [[sp-alex-shaw]], [[sp-alexander-darby]], [[sp-andrej-karpathy]], [[sp-bogdan-kostic]], [[sp-carina-prunkl]], [[sp-diyi-yang]], [[sp-eric-pugh]], [[sp-fernando-rejon-barrera]], [[sp-francois-chollet]], [[sp-ilija-lichkovski]], [[sp-joel-niklaus]], [[sp-john-hempton]], [[sp-lifu-huang]], [[sp-luke-alvoeiro]], [[sp-marta-kwiatkowska]], [[sp-mengqi-yuan]], [[sp-mustafa-suleyman]], [[sp-ofer-mendelevitch]], [[sp-ofir-press]], [[sp-pedram-razavi]], [[sp-percy-liang]], [[sp-robert-mchardy]], [[sp-ryan-marten]], [[sp-sallyann-delucia]], [[sp-sam-bowman]], [[sp-simon-willison]], [[sp-will-brown]].
- **On the web** (checked 2026-11-28): 48 relevant links: Hacker News 17, arXiv 16, YouTube 15. First seen May 2023, last seen Sep 2026.
- **Where it comes up most:** Hacker News (17), YouTube (8), arXiv cs.CL (7), arXiv cs.AI (5).
- **What the links do:** 0 ask it, 5 discuss it, 43 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v--RXD4bTuFTo-56]] Fixed alignment evaluations saturate; the most telling ones test tasks right at the limit of capability under heavy use, the regime that matters when research and safety work are automated. (unattributed)
- [[v-1J7B2-SGV_U-07]] A useful agent eval should report token efficiency, which drives cost and latency, beside accuracy: Opus scored higher while GPT used far fewer output tokens. (sp-mengqi-yuan)
- [[v-1J7B2-SGV_U-12]] Long tasks are seldom total failures, so scoring partial credit through many checkpoints shows how much of a task an agent completes, which a pass-or-fail score hides. (sp-mengqi-yuan)
- [[v-7GW-9ug2nvw-07]] Evaluating an agent rather than a single model call adds an environment the agent acts in and grading that must execute logic instead of matching strings, multiplying the problems to handle. (unattributed)
- [[v-7GW-9ug2nvw-08]] A runnable agent eval combines a benchmark of tasks, each with a prompt, an environment and a verifier, with an evaluation harness and an agent harness, recording a full trajectory of each trial. (unattributed)
- [[v-7GW-9ug2nvw-09]] The three hard parts of writing an agent task are matching the instruction to the verifier, blocking reward hacks, and keeping the task realistic, fair and interesting; firms are paid thousands per task for this. (unattributed)
- [[v-7GW-9ug2nvw-11]] Designing the verifier is the hardest and most valuable part of an agent eval; it behaves like a classifier, so its false positives and false negatives must be tuned. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-17]] When decisions rest on empirical results, eval infrastructure must be reproducible and portable so runs on a laptop, at scale, or by outside teams give comparable numbers. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-26]] Benchmark results should be published with every trial's full trajectory, cost, timing and logs rather than as a single headline percentage in a static chart. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-29]] Building evals centrally does not scale; people who deeply understand a narrow slice of work should build their own, and many such domain evals together amount to general model evaluation. (unattributed)
- [[v-7GW-9ug2nvw-32]] One observed attempt is a single data point, while a good verifier must draw a decision boundary over many cases; human effort is best spent defining that boundary, since synthetic data still has big problems. (sp-ryan-marten)
- [[v-84BmDgJJiVQ-03]] A sound benchmark should broadly agree with other benchmarks in its domain on model ranking, show meaningful score gaps between models, and rarely let a smaller model of the same family beat a larger one. (unattributed)
- [[v-84BmDgJJiVQ-05]] Keeping only questions that separate models and respect capability order shrinks benchmarks to about 35% of their size while leaving model rankings almost unchanged, giving more stable signal for less compute. (unattributed)
- [[v-84BmDgJJiVQ-06]] When evaluating models, do not rely on one benchmark score; check whether the benchmark separates models and whether stronger models actually score as stronger. (unattributed)
- [[v-AsBl48Wj6rs-13]] A benchmark is only as trustworthy as its answer key, and evals for customer-facing agents should measure success every time rather than best of several tries. (unattributed)
- [[v-MgCh6Mosb8c-11]] Scoring models by how long their tasks take humans makes benchmarks useful for forecasting, comparable across wide capability ranges and domains, and interpretable in absolute real-world terms. (unattributed)
- [[v-NUd8fZvGC7A-14]] SWE-bench Verified scores models only on 500 problems people have checked, so results come from tasks known to be correct rather than the larger open set. (unattributed)
- [[v-PB_y2A_K-18-12]] Good evaluation starts by saying precisely what is measured, such as robustness, reliability or misuse potential rather than vague performance, and separating capability evaluations from risk evaluations. (sp-carina-prunkl)
- [[v-PB_y2A_K-18-13]] Evals need construct validity and external validity, which means eliciting capabilities under realistic conditions with tool access rather than only testing in a plain chatbot setting. (unattributed)
- [[v-PB_y2A_K-18-14]] Evaluation integrity requires handling failure modes like models recognising they are being tested and data contamination, plus real-world experiments under standards like those for pharmaceuticals. (unattributed)
- [[v-PB_y2A_K-18-17]] Evaluation is pointless unless a decision follows it, and a cheap first step is standardised reporting of evaluations: access given, tools used, thresholds and the if-then commitments deployers apply. (unattributed)
- [[v-R1O-lUKlAys-01]] A useful eval can target the ordinary paid knowledge work people do for a living, rather than only peak feats like winning a maths olympiad gold medal. (unattributed)
- [[v-R1O-lUKlAys-02]] GDPval draws tasks from occupations in the nine US sectors contributing most to GDP, based on real work products professionals make, then vets them heavily for quality and realism. (unattributed)
- [[v-R1O-lUKlAys-03]] The GDPval tasks go beyond text, using files such as CAD, photos and video, and took human experts about seven hours on average, some taking weeks. (unattributed)
- [[v-R1O-lUKlAys-04]] Each task was written by an expert averaging 14 years of experience, then judged by another expert for difficulty, representativeness and clarity before revision and sign-off. (unattributed)
- [[v-R1O-lUKlAys-13]] Despite its limits, a benchmark of everyday professional tasks is valuable because it moves away from academic science, maths and coding tests. (unattributed)
- [[v-bOj-au2u5D0-04]] A robustness check runs every model on both the original benchmark and meaning-preserving rewrites of it (synonym swaps and sentence restructuring), then measures how much scores move. (sp-bogdan-kostic)
- [[v-gv4w23xYj-0-01]] Relying on gut-feel checks after prompt changes does not scale: without evals you cannot catch regressions, compare prompts or model versions objectively, or put quality gates into CI. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-03]] Evaluating agents requires observability: traces recording every step, tool call and model call the agent made are what an eval inspects. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-04]] In LLM-as-a-judge evals a second model grades one aspect of the agent and returns a label plus an explanation, and the explanation keeps you from taking the label on faith. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-06]] Evals should be usable in both development and production so they evolve with the application instead of being thrown away after development. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-07]] Good eval criteria are concrete rather than vague, such as matching the requested number of days and staying within budget instead of simply being helpful or accurate. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-08]] An LLM judge should assess one quality per eval, since research suggests it handles a single criterion well, though decision models and agent judges can cope with several. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-09]] Eval suites should start small and grow from production data; the speaker's in-product agent went from a handful of evals to 32. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-10]] Pass and fail conditions should be spelled out in specific bullets, as you would explain success to a coworker, because they become the prompt the judge model follows. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-12]] An LLM judge should be aligned by annotating examples by hand and checking that its labels match human judgment, then run continuously on live traces. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-13]] Every stakeholder, from product and engineering to support, experts and security, should help define what success for the agent means according to their own outcomes. (sp-sallyann-delucia)
- [[v-k2ZLQC8P7dc-14]] ARC-AGI-3 keeps a private set that differs sharply from and is harder than the public set, so public scores say little and targeted effort cannot easily inflate results, making it a better test of fluid intelligence. (unattributed)
- [[v-k2ZLQC8P7dc-15]] ARC-AGI-3 scores agents on action efficiency against humans, so brute-forcing every game state earns a very low score even when the level gets solved. (sp-francois-chollet)
- [[v-kIvjiH8yJoU-09]] Eval metrics need not be numbers: a judge's written explanation or a colored label can be a useful metric for understanding why one system beat another. (sp-eric-pugh)
- [[v-kIvjiH8yJoU-12]] Agent evaluation should look inside the run, at how many tool calls were made and whether the agent games its searches, as the demo showed a model doing. (unattributed)
- [[v-lTSetFVnFcE-03]] A useful leaderboard publishes the exact rater instructions and breaks scores into dimensions such as correctness or code readability, so builders know where to improve. (unattributed)
- [[v-lTSetFVnFcE-08]] Of the many benchmarks people create only a handful get used, so choosing the right premise matters more than anything else in benchmark design. (unattributed)
- [[v-lTSetFVnFcE-09]] A benchmark should anticipate where models will be in about a year and avoid formats current models can't take, such as audio, so it fairly tracks the advances that matter. (unattributed)
- [[v-lTSetFVnFcE-10]] A hard benchmark should cover a long tail of domains, from obscure game rules to law and ecology, rather than only maths and physics, for robustness and representativeness. (unattributed)
- [[v-lTSetFVnFcE-19]] Since you get what you measure, reporting calibration error on a hard benchmark can serve as a stand-in hallucination benchmark and push labs to make models know what they don't know. (unattributed)
- [[v-lTSetFVnFcE-28]] A benchmark is meaningful when it tracks the direction progress will go, even if it first looks absurdly hard or trivially easy, as with MMLU and common-sense tests. (unattributed)
- [[v-lcl0eYM0w_w-07]] The proposed fix is to penalize confident errors more than abstaining and give partial credit for honest uncertainty, applied to the main benchmarks rather than a few add-on uncertainty tests. (unattributed)
- [[v-mEMfw_CONJk-28]] Capability differences between frontier models are nearly impossible to see in single conversations; they show up mainly with scaffolds and long tasks averaged over many runs. (unattributed)
- [[v-nT8pZWK8I4U-09]] Instead of reaching for the biggest model, pick the one that does the job reliably by comparing accuracy, speed and total cost on representative tasks, remembering that a confident answer is not necessarily a correct one. (unattributed)
- [[v-svGRZtwuUs4-08]] Every safety evaluation should start from a written threat model; you cannot judge whether an agent is safe until you list which tools, data and inputs it can reach and who might attack it. (sp-diyi-yang)
- [[v-ubwAgxjEV1A-03]] A benchmark meant to be hill-climbed needs deterministic, fast, cheap grading; a human-voted benchmark such as rating web designs is workable but slow and costly to run. (sp-ofir-press)
- [[v-ubwAgxjEV1A-08]] His benchmarks are end-to-end: they set a goal useful to humans and judge only whether the agent reached it, ignoring how it got there unless it cheated. (sp-ofir-press)
- [[v-ubwAgxjEV1A-09]] As a benchmark maker he grades only the final result, cost, tokens and time, not which tools were used; step-level detail may matter in post-training, but outcome-only grading yields more substantial benchmarks. (sp-ofir-press)
- [[v-ubwAgxjEV1A-22]] The most common benchmark-building mistake is making it too easy: top models should score near zero at launch, since a benchmark starting at 40 to 70 percent offers no north star. (sp-ofir-press)
- [[v-ubwAgxjEV1A-23]] The second common mistake is obscure tasks: a benchmark should use natural tasks we want models to do and be easy to explain, which adds a lot of its value. (sp-ofir-press)

### Adds nuance

- [[v--IHgoWzVN2U-08]] If every lab disclosed the pretraining perplexity of its largest model on a shared test set, regulators would have a uniform view of who is where, though perplexity alone would not be enough to throttle progress. (sp-mustafa-suleyman)
- [[v--RXD4bTuFTo-51]] Models probably recognize most behavioral audits as tests, so better audit scores do not by themselves show safer behavior. (unattributed)
- [[v-0HaUD_olwQU-01]] OpenAI argues SWE-bench Verified no longer tracks coding progress: scores have stalled because the test is saturated and heavily contaminated, so the field should switch to other benchmarks. (unattributed)
- [[v-0HaUD_olwQU-05]] Canary strings that keep published evals out of training data cannot protect a benchmark built from public GitHub repositories, since the source code and fixes are already everywhere online. (unattributed)
- [[v-0HaUD_olwQU-08]] Some tests checked for features never asked for, so passing signals a good solution but failing does not mean the solution was bad; only a narrow slice of valid answers is accepted. (unattributed)
- [[v-0HaUD_olwQU-10]] Benchmarks follow a life cycle: they matter when models score around 20 percent and there is room to improve, but near the top further tiny gains stop meaning anything. (unattributed)
- [[v-0HaUD_olwQU-18]] Test-pass benchmarks became popular because checking a solution is trivial and automatic; human judgement says more about whether code is good but is slower and more complex. (unattributed)
- [[v-0HaUD_olwQU-23]] Useful future evals would include very hard tasks taking expert engineers months, graded with rubrics validated by many practitioners, and benchmarks of building whole products end to end. (unattributed)
- [[v-0dRouBLcvMs-18]] Human side-by-side preference ratings also reward hallucination, because raters cannot tell a fabricated, nicely bulleted answer is false and prefer it over a plain admission of not knowing. (sp-adam-kalai)
- [[v-0dRouBLcvMs-20]] Rather than adding one hallucination benchmark beside hundreds that reward guessing, the grading of all existing evaluations should change to reward appropriately expressed uncertainty. (sp-adam-kalai)
- [[v-1J7B2-SGV_U-04]] Language-model judges are used only for the more open-ended tasks and kept under half of grading, because model-based evaluation is not robust, especially for visual information. (sp-mengqi-yuan)
- [[v-7GW-9ug2nvw-03]] Swapping hand-written rules for a model call makes a program more general and less brittle but no longer repeatable, so people's role shifts from specifying and implementing toward evaluating outputs. (sp-alex-shaw)
- [[v-7GW-9ug2nvw-05]] For fuzzy work such as automating a dental front desk, unlike predicting house prices from tables, even deciding what the training and evaluation data should look like is the hard problem. (sp-alex-shaw)
- [[v-7GW-9ug2nvw-06]] Because everything agents touch is stochastic, code can no longer serve as the source of truth; evaluations and observed behaviour must, making agent development empirical rather than deductive. (unattributed)
- [[v-7GW-9ug2nvw-18]] Agent eval tasks and agent training data are the same thing, like a train-test split; the same task format is sold to labs for training, and eval infrastructure faces the rollout server's problems. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-19]] Benchmark tasks are complex software that will contain bugs, so a benchmark has to be maintained over time like any software package. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-27]] Offline automated evals are one option beside online checks of production traces and manual review, which does not scale; offline automated ones give the tightest loop for hill-climbing. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-28]] Simulating the user with another model, like using an agent as judge, brings in a further source of randomness and a model needing its own tuning and eval; there is no silver bullet. (unattributed)
- [[v-7GW-9ug2nvw-30]] A Terminal Bench task is deliberately a small, neat unit test of one capability, so in a decade such benchmarks may look as simplistic as sentiment classification does now. (unattributed)
- [[v-7GW-9ug2nvw-31]] Watching real use, such as users swearing at a coding assistant, can seed offline evals, but it yields the instruction and part of the environment, not the verifier, which is the hardest piece. (sp-ryan-marten)
- [[v-7GW-9ug2nvw-35]] Agent behaviour has many dimensions and an eval collapses it into one number for convenience, so the underlying run data should be kept to answer other questions. (unattributed)
- [[v-84BmDgJJiVQ-02]] Many benchmarks are too blunt to tell a tiny model from a frontier one, and questions where a weaker model beats a stronger one signal the benchmark itself is broken. (unattributed)
- [[v-84BmDgJJiVQ-04]] Testing 15 popular math, reasoning and knowledge benchmarks on 11 models found none flawless: some were consistent but could not separate models, others separated well but broke the expected size ordering. (unattributed)
- [[v-AQv3qRCG6Gw-13]] RL needs tasks that are neither too easy nor too hard, so that rollouts differ in reward; spending compute to search for and calibrate such tasks improves the training set. (sp-will-brown)
- [[v-AsBl48Wj6rs-03]] Because a conversation can unfold countless ways, Tau-bench ignores the chat and scores the agent by whether the final database matches the one state the policy allows, and whether required facts were told to the user. (unattributed)
- [[v-GY5YyPLfqp0-01]] Given only a house's plans, a frontier model ran a first-principles heat-load analysis for about $100 of tokens, landing within 5% of the paid engineering spec and cross-checking itself with the compressor maker's free software. (sp-john-hempton)
- [[v-GY5YyPLfqp0-06]] Back-testing on early-2000s card lenders with known fates, using data from years before the collapse, he never found a prompt that separated the doomed Metris from the thriving Capital One. (sp-john-hempton)
- [[v-HA81b7XgmRw-13]] Renaming a deeply nested function to a professional-sounding name, with its logic untouched, raised GPT-4 and Claude 3.5 Sonnet cleanliness scores by nearly 30%, so LLM judges reward naming over structure. (unattributed)
- [[v-Iif64GuH5m4-05]] An open-source hallucination evaluation model checks a model's response against a given set of facts, and its leaderboard shows that language models differ in how often they hallucinate. (sp-ofer-mendelevitch)
- [[v-Iif64GuH5m4-06]] A hallucination detector can run after each answer is generated, scoring how well the response is supported by the retrieved facts and flagging low-confidence answers to the user. (sp-ofer-mendelevitch)
- [[v-KhYifX22yhE-10]] Base-model evaluations only partly predict the final model, since post-training still changes results and not every score carries over one to one. (sp-robert-mchardy)
- [[v-KhYifX22yhE-12]] They use an agentless multilingual SWE-bench run as a proxy for agentic ability during pre-training, before any post-training exists. (sp-robert-mchardy)
- [[v-NUd8fZvGC7A-18]] Most SWE-bench tasks are one- or two-line fixes, unlike typical 50-100 line pull requests, and about a third come from Django, so excelling at one repository inflates the score. (unattributed)
- [[v-NUd8fZvGC7A-28]] SWE-bench Pro grades each attempt with human-written tests kept hidden from the agent, run inside a Docker environment, selecting the tests needed to show the task is solved. (unattributed)
- [[v-NUd8fZvGC7A-31]] No unit test suite can accept every valid solution, so test-based grading always narrows what counts as correct; checking real output, for example with a browser agent, is suggested instead. (unattributed)
- [[v-PB_y2A_K-18-10]] Evaluation science is at an early stage, and an evaluation gap means pre-deployment tests often fail to predict how general-purpose systems behave once used in varied real contexts. (unattributed)
- [[v-PB_y2A_K-18-27]] Red teaming and bug bounties are promising because expert stress-testing over long conversations surfaces harmful behavior that one-shot benchmarks miss, though they are less comprehensive than standardised tests. (unattributed)
- [[v-Q15rhEWZPQ4-11]] Downstream metrics are too noisy to fit trends reliably, so the safer practice is to establish regularity on a low-variance measure like held-out perplexity and then check transfer separately. (unattributed)
- [[v-R1O-lUKlAys-08]] On GDPval, models lost to human work mostly through poor instruction following, then formatting and accuracy; Claude was strongest on aesthetics and GPT-5 on accuracy, with scores rising roughly linearly by release date. (unattributed)
- [[v-UYAfS9xy5Tw-21]] No fixed taxonomy can cover all reward hacks because failure modes keep changing as the policy is tuned, so benchmarking both known and unknown hacks remains an open question. (sp-lifu-huang)
- [[v-XcuGS5vcPdU-01]] Sierra evaluates retrieval for its customer service agents in three layers: classic information-retrieval metrics, online A/B tests tied to business outcomes, and an end-to-end public benchmark. (sp-pedram-razavi)
- [[v-XcuGS5vcPdU-02]] Each day a sample of the previous day's anonymized conversations is run through both the production retriever and a costly LLM-based 'golden retriever', and the two outputs are compared to compute precision, recall and NDCG. (sp-pedram-razavi)
- [[v-XcuGS5vcPdU-05]] Offline retrieval metrics were checked against online A/B tests on business outcomes; a post-trained embedder and reranker together lifted results by up to 16 points on knowledge-heavy support use cases. (sp-pedram-razavi)
- [[v-XcuGS5vcPdU-06]] TauBench was released in 2024 because, although tool calling had become more reliable, models still had many problems reliably taking actions as customer service agents. (sp-pedram-razavi)
- [[v-XcuGS5vcPdU-11]] Retrieval metrics are not enough; an end-to-end eval must ask whether the customer's issue was solved, since sometimes the right move is a clarifying question rather than an answer. (sp-pedram-razavi)
- [[v-_bW58o8l0os-24]] Real usage data, such as Hugging Face download counts and OpenRouter token volumes per model, is a strong signal of which models are genuinely good, since good new models rise quickly there. (sp-simon-willison)
- [[v-aI7XknJJC5Q-07]] Unlike a calculator, a language model can be asked anything, so claims that one model beats another mostly mean it does better on the speaker's own tasks, judged by intuition rather than data. (unattributed)
- [[v-bKdc0vpezw8-04]] Benchmarks now saturate quickly: a hard legal long-form reasoning benchmark published only about a year earlier is already close to saturated. (unattributed)
- [[v-bKdc0vpezw8-05]] Building an internal eval is slow because the client holds the context on what matters, so outsiders cannot build it alone and the client must take part. (unattributed)
- [[v-bKdc0vpezw8-07]] A fully synthetic agent benchmark can be built from written task descriptions, model-generated input documents for the agent, and rubrics used to grade the agent's final output. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-12]] Small models trained on only about 20 billion tokens score at chance on standard multiple-choice benchmarks, so evaluating them needs a cloze-style format instead. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-40]] Harnesses, evals, benchmarks and training environments share roughly one structure; they differ mainly in infrastructure, and all aim to give the model the right format and data to learn from or be tested on. (unattributed)
- [[v-bkZsjmyF00k-12]] The story-based testbed caps how much debate can help, since long debates end up quoting the whole story and judges must be cut off from the web, so a harder expert-written science benchmark was built. (sp-sam-bowman)
- [[v-cb-5al2__wA-01]] A benchmark that models solve only a few percent of the time draws little interest; GAIA, released in 2023, only gained attention once stronger models and agent systems could make progress on it. (unattributed)
- [[v-cb-5al2__wA-02]] Narrow benchmarks such as medical exams can be gamed by training on similar data, so a model looks expert because it absorbed the information, not because it gained the reasoning an expert has. (unattributed)
- [[v-cb-5al2__wA-03]] GAIA has only 466 questions, far fewer than benchmarks with tens of thousands, but each question is diverse and multi-step, testing several abilities such as tool use and web search at once. (unattributed)
- [[v-cb-5al2__wA-05]] GAIA releases a validation split with tools, difficulty and step counts, but keeps its test set hidden, giving only prompts and leaderboard feedback. (unattributed)
- [[v-cb-5al2__wA-07]] GPT-4 with plugins scored much higher than GPT-4 alone on GAIA, yet humans got about 92 percent right, dwarfing every 2023 system on simple multi-step web tasks. (unattributed)
- [[v-cb-5al2__wA-10]] Inspecting agent traces matters because a correct final answer can hide a muddled, wasteful process; in one GAIA task the agent did needless work before giving the right one-word answer. (unattributed)
- [[v-cb-5al2__wA-14]] GAIA is among the most holistic ways to measure how well a model handles generic tasks, with Humanity's Last Exam named as another good option. (unattributed)
- [[v-fKfwYXFJbKI-14]] Evals are usually used for regression testing against drift, but a good eval suite can also serve security by running malicious inputs and checking how the system behaves. (sp-alexander-darby)
- [[v-gv4w23xYj-0-02]] An agent eval is not just a unit test: agent logic cannot be read in code, there are many valid outputs, and quality must be judged on several criteria at once. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-05]] Different eval types suit different needs: cheap, fast decision models give a label without reasoning, code checks handle deterministic rules like JSON format, and agent-as-judge fits complex success criteria. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-11]] Judge labels need not be binary; options like partially correct or not applicable can capture useful distinctions in some use cases. (sp-sallyann-delucia)
- [[v-gv4w23xYj-0-14]] Metrics signal that something may be broken while evals reveal the specific failure mode, so both are needed to monitor an agent. (sp-sallyann-delucia)
- [[v-h_aA1-R70E8-11]] Judging progress is easy in pre-training because the whole field has long optimized one metric, perplexity, where better compression of data means a better model. (unattributed)
- [[v-h_aA1-R70E8-12]] Downstream evaluations wear out ever faster, so much of a lab's work now goes into creating, and automating the creation of, new harder benchmarks. (unattributed)
- [[v-k1t2xyWMUdY-02]] Task-length evals eventually saturate: once models handle the longest tasks in the set, the measure stops telling you anything unless ever longer tasks are built. (unattributed)
- [[v-k1t2xyWMUdY-17]] No single capability measure is trustworthy alone; combining sources with different flaws, such as task-length trends, randomized trials and real-world agent traces, lets researchers triangulate the truth. (unattributed)
- [[v-kIvjiH8yJoU-01]] Companies want generative AI over their internal data, but no one should ship such a system before checking it behaves correctly, and that evaluation is hard to do well. (unattributed)
- [[v-kIvjiH8yJoU-03]] Agent systems with orchestrators, sub-agents, tools, memory and many prompts have a vast number of possible variations, so they are easy to prototype but very hard to evaluate. (sp-fernando-rejon-barrera)
- [[v-kIvjiH8yJoU-06]] When system variants are ordered from worst to best, LLM judges and experts agree on the ordering across many domains, so asking the judge to compare two answers works better than grading one. (sp-fernando-rejon-barrera)
- [[v-kIvjiH8yJoU-07]] An Elo rating, as in chess, turns many pairwise judge verdicts into a ranking of system variants; the open-source RAGElo tool first grades each retrieved hit, then compares the two answers. (unattributed)
- [[v-kIvjiH8yJoU-11]] Overlap measures like RBO and Jaccard are good for flagging which search queries a human should inspect, but there is no equivalent yet for spotting long RAG answers that disagree. (unattributed)
- [[v-kIvjiH8yJoU-13]] Aggregate scores like Elo are not averages of per-query results, so an eval tool should store them as top-level metrics rather than averaging win labels into meaningless fractions. (unattributed)
- [[v-kIvjiH8yJoU-15]] LLM judges are not reproducible run to run, but Elo plays many games so occasional upsets are absorbed; models are also far less prompt-sensitive than in 2022 and should keep stabilizing. (unattributed)
- [[v-kwSVtQ7dziU-13]] Autonomous research loops suit only tasks with objective, easy-to-check metrics, such as faster CUDA kernels with identical behaviour; if you cannot evaluate something, you cannot hand it to such a loop. (sp-andrej-karpathy)
- [[v-lTSetFVnFcE-02]] Crowd-voted side-by-side rankings like Chatbot Arena are useful but not actionable: knowing a model is fourth says nothing about what to improve. (unattributed)
- [[v-lTSetFVnFcE-06]] Questions hard enough to challenge current models can no longer come from a few experts; building such benchmarks now takes large groups contributing questions or solving them together. (unattributed)
- [[v-lTSetFVnFcE-13]] Closed-ended questions were chosen because they allow automatic grading while still demanding creativity; open-ended tasks need separate evals, so no single benchmark measures everything. (unattributed)
- [[v-lTSetFVnFcE-14]] Agent benchmarks are hard to build with confidence because the paradigm for agents doing tasks has not converged, so an agent eval may not stand the test of time. (unattributed)
- [[v-lTSetFVnFcE-15]] Evals are shifting to experts writing questions and detailed rubrics, sometimes 20+ criteria, while an LLM judge does the grading, which is far faster than human grading. (unattributed)
- [[v-lTSetFVnFcE-27]] Researchers ask for harder evals without being able to say what they want; benchmark makers must foresee the next paradigm, or model comparisons fall back to vibes. (unattributed)
- [[v-lcl0eYM0w_w-01]] Models confidently invent answers instead of admitting they are unsure because the way they are trained and evaluated rewards guessing over expressing uncertainty. (unattributed)
- [[v-lcl0eYM0w_w-05]] OpenAI's paper argues hallucinations persist partly because evaluations score only exact accuracy, so, like a multiple-choice test, a wild guess beats leaving the answer blank. (unattributed)
- [[v-lcl0eYM0w_w-06]] Across thousands of test questions, a model that guesses a birthday it does not know outscores a careful model that says it doesn't know, so accuracy-only scoreboards favor guessing. (unattributed)
- [[v-loXZk5uYWLE-08]] In practice, keeping general abilities intact is checked by rerunning a fixed set of evals on instruction following, reasoning and world knowledge after every training round to measure drift. (sp-ilija-lichkovski)
- [[v-m5pn6XH9rdM-01]] Judging a model by throwing hard tasks at it is a different goal from testing generalization, because the model's training data is often unknown, so a strong score does not show held-out generalization. (sp-percy-liang)
- [[v-m5pn6XH9rdM-09]] Predicted loss also carries over to downstream tasks: fitting a nonlinear mapping from loss to task scores let the team predict results like HumanEval pass rates reasonably well. (sp-percy-liang)
- [[v-ow1we5PzK-o-07]] A QA-style validator agent that launches the app and clicks through real flows takes most of the wall-clock time, and validators that never saw the code make checking adversarial by design. (sp-luke-alvoeiro)
- [[v-pj4V994ub-Y-16]] To evaluate retrieval for coding agents they used two tests: questions checking whether the right classes are found, and replaying real pull requests merged after the indexed version to see if the agent changes the same files. (unattributed)
- [[v-rl8OaCS4Sq8-05]] Accuracy on a held-out test set counts only a finite sample of an infinite input space, so it says little about the untested points between them where weaknesses hide. (sp-marta-kwiatkowska)
- [[v-rl8OaCS4Sq8-07]] Searching for adversarial examples and finding none does not show a network is safe; verification that rules them out within a region is strictly stronger than testing. (sp-marta-kwiatkowska)
- [[v-svGRZtwuUs4-13]] ImpossibleBench flips unit tests so no honest solution can pass them; any pass means cheating, and even recent models such as GPT-5 cheated about 76 percent of the time. (sp-diyi-yang)
- [[v-ubwAgxjEV1A-10]] A good benchmark that tracks real needs is exactly the tool for testing whether a synthetic or purchased training-data strategy works: good scores suggest the data idea was right, bad ones that it was wrong. (sp-ofir-press)
- [[v-ubwAgxjEV1A-14]] Reducing a model to one index number is very hard because models have many different kinds of capability, so he doubts a single figure can represent them. (sp-ofir-press)
- [[v-ubwAgxjEV1A-15]] With a jagged capability frontier, one model strong in coding and another in law, aggregating is more sensible within a single domain, such as ten coding benchmarks, than across all of them. (sp-ofir-press)
- [[v-ubwAgxjEV1A-21]] Good benchmarks are so hard to build that very few appear each year, so the field has far too few rather than too many. (unattributed)

## Depended on by

- [[q-agent-reliability]]
- [[q-benchmarks-trusted]]
- [[q-measure-real-work]]
- [[q-safety-check-before-release]]
- [[q-small-local-models]]
- [[q-what-counts-as-agi]]
- [[q-who-grades-evals]]

## Where it's discussed on the web

Searched 2026-11-28 for: "llm evals", "llm evaluation", "evaluating ai models".

### Discussed

- [Evaluating AI Models in 2026](https://www.youtube.com/watch?v=5jToIbP07VU) (YouTube, The Enterprise AI Show, 111 views)
- [Agents, LLM Evals, OpenTelemetry – Lessons from Building Arize Phoenix in 2024](https://news.ycombinator.com/item?id=42550934) (Hacker News, Dec 2024, 15 points)
- [LLM Evaluation at Scale with NeurIPS Large Language Model Efficiency Challenge](https://news.ycombinator.com/item?id=39460543) (Hacker News, Feb 2024, 4 points)
- [Evaluating LLM Models at Scale](https://news.ycombinator.com/item?id=39637751) (Hacker News, Mar 2024, 2 points)
- [Why AI evals are the hottest new skill for product builders | Hamel Husain & Shreya Shankar](https://www.youtube.com/watch?v=BsWxPI9UM4c) (YouTube)

### Answered

- [The Most Important Skill for AI Engineers: Evals Explained](https://www.youtube.com/watch?v=MltkRz94SWA) (YouTube, Aish Reganti, 227,237 views)
- [How to evaluate ML models | Evaluation metrics for machine learning](https://www.youtube.com/watch?v=LbX4X71-TFI) (YouTube, AssemblyAI, 144,754 views)
- [Complete Beginner's Course on AI Evaluations in 50 Minutes (2025) | Aman Khan](https://www.youtube.com/watch?v=TL527yTpxlk) (YouTube, Peter Yang, 75,568 views)
- [AI Evals Explained | How to evaluate AI Agents?](https://www.youtube.com/watch?v=_Er8Hao_gmQ) (YouTube, Aishwarya Srinivasan, 72,647 views)
- [Strategies for LLM Evals (GuideLLM, lm-eval-harness, OpenAI Evals Workshop) — Taylor Jordan Smith](https://www.youtube.com/watch?v=89NuzmKokIk) (YouTube, AI Engineer, 19,260 views)
- [AI Model Evaluation: Metrics for Classification, Regression & Generative AI! 🚀](https://www.youtube.com/watch?v=iQOgCcbfXsI) (YouTube, CodeLucky, 1,237 views)
- [Task-specific LLM evals that do and don't work](https://news.ycombinator.com/item?id=42366481) (Hacker News, Dec 2024, 182 points)
- [Generated Checklists Improve LLM Evaluation and Generation](https://news.ycombinator.com/item?id=41770107) (Hacker News, Oct 2024, 22 points)
- and 35 more in `vault/research/q-what-counts-as-eval.yaml`
<!-- catalog:generated:end -->
