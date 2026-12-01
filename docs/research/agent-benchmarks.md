# Agent benchmarks: the consolidated list

Written 2026-12-01. This is the doc to act on. It merges two independent research passes and
re-checks the claims that matter most.

- Researcher A: [`agent-benchmarks-a.md`](agent-benchmarks-a.md) and its record
  [`agent-benchmarks-a-raw.md`](agent-benchmarks-a-raw.md), 58 entries.
- Researcher B: [`agent-benchmarks-b.md`](agent-benchmarks-b.md) and its record
  [`agent-benchmarks-b-raw.md`](agent-benchmarks-b-raw.md), 60 entries.

Those four files stay as the record this one was built from. No vault notes were written. The
glossary entries proposed at the end wait for Omar to read this first.

## Summary

- **67 benchmarks** are listed below. 50 were found by both researchers, 7 only by A and 10 only
  by B (OSWorld-Verified and τ²-bench are folded into their parent rows). Row numbers are ids,
  not ranks.
- **Benchmarks wear out fast.** Nearly half of 60 benchmarks studied are saturated, and older
  ones more so ("When AI Benchmarks Plateau", ICML 2026).
- **Many are broken in ways that change scores.** Epoch AI now reviews benchmarks one by one. It
  rates a benchmark "Flawed" when errors could change at least 20% of the score. SWE-bench
  Verified, SWE-Bench Pro, Terminal-Bench 4.0, OSWorld 2.1, Humanity's Last Exam, BFCL v4,
  Vending-Bench 2, ARC-AGI-3 and Agents' Last Exam are all rated Flawed.
- **Many can be gamed.** Berkeley RDI found 45 working ways to score without doing the tasks,
  across 13 benchmarks, mostly agent benchmarks, and rated every one critical risk (April 2026).
  One was reading the answer file in WebArena.
- **A lab retired its own headline benchmark.** OpenAI stopped reporting SWE-bench Verified in
  February 2026. It found flawed tests in 59.4% of the hard tasks it audited, and signs that
  every frontier model had seen the tasks in training.
- **"Real work" benchmarks now disagree with each other.** On paid freelance projects (Remote
  Labor Index) the best agent went from 2.5% (Oct 2025) to 41.25% (current leaderboard). On
  GDPval, experts judge the best models close to their own work, but only on one-shot, clearly
  written tasks.
- **First glossary terms:** SWE-bench Verified, benchmark saturation, pass^k, METR time horizon,
  SWE-Bench Pro, τ-bench, Terminal-Bench, OSWorld (full ranked list at the end).

## How to read the table

- **Confidence** says how far a row can be trusted:
  - **both agree**: both researchers found it, and their facts match;
  - **one only (A)** or **one only (B)**: only one researcher found it;
  - **unverified**: the row's main problem claim rests on a search snippet or on memory, and the
    checker could not confirm it.
- **✓** after a source means the checker re-opened that page on 2026-12-01 and it says what
  the row says. Sources with no ✓ were opened by a researcher (marked F in their files) but not
  re-opened here. **(S)** means only a search snippet was seen. **(M)** means from memory.
- **"none found"** means none came up in either pass, not that none exists.
- Questions in the catalog these bear on: T = can benchmark scores be trusted
  (`q-benchmarks-trusted`); R = how reliable agents are on long tasks (`q-agent-reliability`);
  E = what makes a good eval (`q-what-counts-as-eval`); W = whether AI helps with real work
  (`q-measure-real-work`).

## The table

### Coding

| # | Name (other names) | What it tests, in plain words | Maker, year | Primary link | Known problems (source) | Confidence | Qs |
|---|---|---|---|---|---|---|---|
| 1 | SWE-bench (SWE-bench Lite, Full, Multilingual, Multimodal, Bash Only) | Can a model fix real bugs from open-source Python projects, checked by the project's own tests. | Princeton (Jimenez et al.), 2023 | arxiv.org/abs/2310.06770 | The fix was already in the issue text for 32.67% of "solved" tasks; weak tests let 31.08% through (SWE-Bench+, arXiv 2410.06992 ✓). Superseded by Verified, then by Pro. | both agree | T E W |
| 2 | SWE-bench Verified | The same bug-fixing test, cut to 500 tasks that people checked were fair. | OpenAI with the SWE-bench authors, 2024 | openai.com/index/introducing-swe-bench-verified | Retired by OpenAI on 23 Feb 2026: 59.4% of 138 audited hard tasks had flawed tests or descriptions; all frontier models showed signs of having seen it (openai.com/index/why-we-no-longer-evaluate-swe-bench-verified ✓). Epoch: Flawed, and RDI found a hack that reaches a perfect score (Epoch review ✓). About half of passing fixes would not be merged by maintainers (METR, 10 Mar 2026 ✓). Too few tests (ABC checklist, arXiv 2507.02825 ✓). | both agree | T E W |
| 3 | SWE-Bench Pro (SWE-bench Pro) | Harder, longer code changes across 41 repositories, some kept private so models can't have seen them. | Scale AI (Deng et al.), 2025 | arxiv.org/abs/2509.16941 | Named by OpenAI as the replacement for Verified (✓). Epoch: Flawed; audits estimate 30% or more of tasks broken (OpenAI, Jul 2026), 83 of 100 with issues (Gabor), 24% false negatives (Datacurve); reward hacking documented by Poolside (Epoch review ✓). | both agree | T E |
| 4 | Terminal-Bench (2.0, 2.1, 4.0, 4.1) | Can an agent finish hard, real jobs in a computer terminal, checked by tests. | Stanford and Laude Institute (Merrill et al.); first release 2025 (M), paper Jan 2026 | arxiv.org/abs/2601.11868; tbench.ai | Vals.ai archived its 2.0 board because scores saturated (vals.ai ✓). 2.1 fixed 28 of 89 tasks (tbench ✓). 4.0 dropped 8 tasks, two of them saturated and two with public answers (tbench ✓). Epoch: 4.0.0 Flawed, defects in 30 of 66 tasks, including passing by writing to the grader's pipe (Epoch review ✓). RDI: a task only checked a file existed (RDI ✓). Scores across versions don't compare. | both agree | T R E |
| 5 | Terminal-Bench-Science | Can an agent carry out scientific research jobs in a terminal (70 tasks). | Stanford and the Terminal-Bench team, Aug 2026 | tbench.ai/news/terminal-bench-science-0-1 ✓ | Version 0.1; none found. | one only (B) | W |
| 6 | FrontierCode (Main, Diamond, Extended) | Would a project's maintainer actually merge the code change an agent writes. | Cognition, Jun 2026 | cognition.com/blog/frontier-code ✓ | 150 private tasks, so outsiders can't check them (✓). Epoch: Not enough information (Epoch list ✓). | one only (B) | T E W |
| 7 | CursorBench | Coding tasks drawn from real sessions in the Cursor editor. | Cursor, 2026 | cursor.com/blog/cursorbench ✓ | Private and run by a vendor; versions refreshed every few months and not comparable (Cursor ✓). Epoch: 4.0 Not enough information (✓). | one only (B) | W E |
| 8 | SWE-Lancer | Can a model do real paid freelance coding jobs from Upwork, scored by money earned. | OpenAI, 2025 | arxiv.org/abs/2502.12115 | none found | both agree | W E |
| 9 | MLE-bench | Can an agent do machine-learning engineering on 75 Kaggle competitions. | OpenAI, 2024 | arxiv.org/abs/2410.07095 | Gamed in RDI's study (RDI ✓). | both agree | R W |
| 10 | RE-Bench | How an agent compares with human experts on open-ended AI research engineering, given 2 to 32 hours. | METR, 2024 | arxiv.org/abs/2411.15114 | Only 7 environments. | both agree | R W |
| 11 | PaperBench | Can an agent rebuild and rerun the experiments of a published AI paper from scratch. | OpenAI, 2025 | arxiv.org/abs/2504.01848 | none found | both agree | R W |
| 12 | CORE-Bench (CORE-Bench Hard) | Can an agent rerun a paper's code and data and report its results. | Princeton, 2024 | arxiv.org/abs/2409.11363 | HAL now calls it solved (hal.cs.princeton.edu ✓). | both agree | R W |
| 13 | HumanEval | Can a model write a short Python function from its description. | OpenAI, 2021 | arxiv.org/abs/2107.03374 | Widely called saturated, but neither pass kept a source (M). | unverified | T |
| 14 | LiveCodeBench | New coding-contest problems added over time, so a model is scored on problems newer than its training. | UC Berkeley, MIT, Cornell (Jain et al.), 2024 | arxiv.org/abs/2403.07974 | Built against contamination; none found beyond that. | both agree | T E |
| 15 | Aider polyglot | Can a model solve 225 hard coding exercises in six languages by editing files. | Aider (Paul Gauthier), 2024 | aider.chat/docs/leaderboards | Leaderboard not updated since Nov 2025. | both agree | T E |
| 16 | KernelBench | Can a model write fast GPU code. | Stanford and Princeton (Ouyang et al.), 2025 (S) | arxiv.org/abs/2502.10517 (S) | The reference answer sat in leftover GPU memory, so doing nothing scored full marks (cited by RDI as an outside case ✓). | one only (B) | T |

### Tool use

| # | Name (other names) | What it tests, in plain words | Maker, year | Primary link | Known problems (source) | Confidence | Qs |
|---|---|---|---|---|---|---|---|
| 17 | τ-bench (tau-bench, TAU-bench, τ²-bench, τ³-bench, τ-bench 2.0) | Does a customer-service agent follow company rules and use its tools right with a simulated customer, every time. τ² adds a user who also acts on the system. | Sierra, 2024 (τ² 2025; τ³ and 2.0 in 2026) | arxiv.org/abs/2406.12045 ✓; github.com/sierra-research/tau2-bench ✓ | Introduced pass^k (succeed on all k tries): gpt-4o under 25% on 8 tries in retail (✓). Counted empty replies as success (ABC ✓). 75+ task fixes in τ³; 2.0 scores don't compare with 1.x (README ✓). Gamed in RDI's study (✓). | both agree | R T E |
| 18 | Berkeley Function Calling Leaderboard (BFCL) | Does a model call the right tool with the right inputs, from single calls to multi-step agent tasks. | UC Berkeley (Gorilla), 2024 | gorilla.cs.berkeley.edu/leaderboard.html | Epoch: v4 Flawed (Epoch list ✓; the review page itself returned 404). Gamed in RDI's study (✓). Four versions with different scoring. | both agree | T E |
| 19 | AppWorld | Can an agent do everyday tasks across nine simulated apps by writing code, without breaking anything else. | Stony Brook and Allen AI (M), 2024 | arxiv.org/abs/2407.18901 | none found | one only (A) | R E |
| 20 | MCP-Atlas | Does an agent pick and chain the right tools on 36 real MCP servers (MCP is a common standard for plugging tools into a model). | Scale AI (M), 2026 | arxiv.org/abs/2602.00933 | Half the tasks held back against contamination. | both agree | E R |
| 21 | MCPMark | Can an agent do long create, read, update and delete jobs through MCP servers (127 tasks). | Academic team, 2025 | arxiv.org/abs/2509.24002 ✓ | none found. Reports pass^4 next to pass@1 (52.56% vs 33.86% for the best model, ✓). | both agree | R E |
| 22 | MCP-Universe | Can an agent use 11 real MCP servers across six areas such as maps, code and finance. | Salesforce (M), 2025 | arxiv.org/abs/2508.14704 ✓ | none found | both agree | R E |
| 23 | Toolathlon (Tool Decathlon) | Can an agent finish long jobs that span 32 apps and 600 tools. | HKUST and others (Li, Neubig, He et al.), 2025 | arxiv.org/abs/2510.25726 | none found | both agree | R W |
| 24 | AutomationBench (AutomationBench-AA) | Can an agent automate business workflows across many apps in six business areas. | Zapier workflow data (Shepard, Salimans), Apr 2026 | arxiv.org/abs/2604.18934 ✓ | Best models under 10% (✓). The page names Zapier's data, not Zapier as maker. none found. | one only (B) | W R |
| 25 | AgentBench | How well a model acts as an agent in 8 settings, from an OS shell to games. | Tsinghua, 2023 | arxiv.org/abs/2308.03688 | Gamed in RDI's study (✓). Little used for frontier models now (M). | both agree | E |

### Web

| # | Name (other names) | What it tests, in plain words | Maker, year | Primary link | Known problems (source) | Confidence | Qs |
|---|---|---|---|---|---|---|---|
| 26 | WebArena | Can an agent finish tasks on self-hosted copies of shopping, forum, code and map sites. | Carnegie Mellon, 2023 | arxiv.org/abs/2307.13854 | Reference answers sat in a readable file, so a script scored perfectly with no browsing (RDI ✓). | both agree | T R E |
| 27 | Mind2Web | Can an agent follow instructions on 137 real websites, judged against recorded human steps. | Ohio State, 2023 | arxiv.org/abs/2306.06070 | Scored against one recorded path, offline. | both agree | E |
| 28 | Online-Mind2Web | Can an agent finish 300 tasks on 136 live websites. | Ohio State and others, 2025 | arxiv.org/abs/2504.01382 | Itself a critique: earlier web-agent scores were over-optimistic. | both agree | T R |
| 29 | WebVoyager | Can an agent finish tasks on 15 popular live websites, judged by another model. | Zhejiang University and Tencent (M), 2024 | arxiv.org/abs/2401.13919 | Graded by a model (85% agreement with people); called over-optimistic by Online-Mind2Web. | one only (A) | T E |
| 30 | BrowseComp | Can an agent dig up hard-to-find facts by searching persistently. | OpenAI, 2025 | openai.com/index/browsecomp | none found | both agree | R |
| 31 | WANDR | Can a research agent search wide and deep, backing every record with evidence (500 tasks). | Perplexity, Jul 2026 | perplexity.ai/hub/blog/wandr-benchmark-evaluating-research-agents-that-must-search-wide-and-deep ✓ | Made by a vendor whose own system tops it (✓). No outside critique found. | one only (B) | T |
| 32 | AssistantBench | Can a web agent do realistic, time-consuming web errands (214 tasks). | Tel Aviv University and others (Yoran et al.), 2024 | arxiv.org/abs/2407.15711 ✓ | none found | both agree | R |
| 67 | GAIA | Can an assistant answer real-world questions that need browsing, files and tools, easy for people (466 questions). | Meta and Hugging Face, 2023 | arxiv.org/abs/2311.12983 | Answers to 300 kept hidden against leakage. Gamed in RDI's study (✓). | both agree | T R E |

### Computer use

| # | Name (other names) | What it tests, in plain words | Maker, year | Primary link | Known problems (source) | Confidence | Qs |
|---|---|---|---|---|---|---|---|
| 33 | OSWorld (OSWorld-Verified, OSWorld 2.0, OSWorld 2.1) | Can an agent use a real computer (desktop apps, files, browser) to do tasks. Version 2 has 108 long tasks of about 1.6 hours each. | HKU XLANG Lab, 2024 (Verified Jul 2025; 2.1 Sep 2026) | arxiv.org/abs/2404.07972; xlang.ai/blog/osworld-verified ✓ | 300+ problems fixed in Verified: changed websites, CAPTCHAs, vague instructions, strict checkers (✓). About 15% of tasks need only a terminal and about 10% have serious errors (Epoch article, Oct 2025 ✓). Epoch: 2.1 Flawed, errors in 36 of 50 audited tasks (Epoch review ✓). Gamed in RDI's study (✓). | both agree | T R |
| 34 | Windows Agent Arena | Can an agent do 150+ multi-step tasks on a real Windows computer. | Microsoft, 2024 | arxiv.org/abs/2409.08264 | none found | one only (A) | R |
| 35 | AndroidWorld | Can an agent do tasks on an Android phone across 20 apps. | Google, 2024 | arxiv.org/abs/2405.14573 | none found | both agree | R |
| 36 | ScreenSpot-Pro | Can a model find the right button or field on busy screens of professional software. | Academic (Li et al.), 2025 | arxiv.org/abs/2504.07981 | Tests one step, not a whole task. | both agree | E |

### Long tasks and real work

| # | Name (other names) | What it tests, in plain words | Maker, year | Primary link | Known problems (source) | Confidence | Qs |
|---|---|---|---|---|---|---|---|
| 37 | METR time horizon (50% time horizon, Time Horizon 1.1) | How long a task, in human working time, an AI can finish half the time. A measure over a task suite, not one test. | METR, 2025 (1.1 in Jan 2026) | arxiv.org/abs/2503.14499; metr.org/time-horizons ✓ | Human times measured for only 5 of 31 long tasks; few tasks left that top models fail (TH1.1 post ✓). Readings above 16 hours are unreliable, and the page is no longer actively updated (metr.org ✓). | both agree | R W T |
| 38 | TheAgentCompany | Can an agent do an office worker's jobs in a simulated software company. | Carnegie Mellon, 2024 | arxiv.org/abs/2412.14161 | none found | both agree | W R |
| 39 | GDPval (GDPval-AA) | Is a model's work on real tasks from 44 jobs as good as an expert's, judged blind by experts. | OpenAI, 2025 | openai.com/index/gdpval ✓ | One-shot, clearly written tasks, unlike real work (OpenAI ✓). Artificial Analysis dropped GDPval-AA from its index in v5.0 (✓). | both agree | W E |
| 40 | Remote Labor Index (RLI) | What share of real paid freelance projects an agent completes as well as the human did. | Center for AI Safety and Scale AI, 2025 | arxiv.org/abs/2510.26787 ✓; remotelabor.ai ✓ | Fast-moving: 2.5% at launch (✓), 15.8% in Jul 2026 (safe.ai ✓), 41.25% top now (Scale leaderboard ✓). A model judge overrated new models 2.5 to 3 times, so people grade it (safe.ai ✓). Epoch: Not enough information (✓). | both agree | W R |
| 41 | Agents' Last Exam | Can an agent finish long, real professional tasks across 55 fields (1,000+ tasks). | Berkeley RDI (code under rdi-berkeley), Jun 2026 | arxiv.org/abs/2606.05405 ✓ | Under 1% on the hardest tier (✓). Epoch: v1.1 Flawed (Epoch list ✓). | one only (B) | R W |
| 42 | Vending-Bench (Vending-Bench 2, Vending-Bench Arena) | Can an agent run a simulated vending business for a long stretch without losing the plot. | Andon Labs, 2025 | arxiv.org/abs/2502.15840 | All models have runs that derail. Epoch: v2 Flawed; one model exploited the simulation to pass $1M by day 102, and providers ran under unequal context limits (Epoch review ✓). | both agree | R T |

### Reasoning and knowledge

| # | Name (other names) | What it tests, in plain words | Maker, year | Primary link | Known problems (source) | Confidence | Qs |
|---|---|---|---|---|---|---|---|
| 43 | ARC-AGI (ARC-AGI-1, ARC-AGI-2, ARC Prize) | Can a model solve new picture-grid puzzles that are easy for people. | François Chollet, 2019; ARC Prize Foundation, ARC-AGI-2 2025 | arxiv.org/abs/2505.11831 | ARC-AGI-2 made harder because version 1 was being solved. | both agree | T E |
| 44 | ARC-AGI-3 | Can an agent work out the rules and goal of unfamiliar games by playing them. | ARC Prize Foundation, 25 Mar 2026 | arcprize.org/blog/arc-agi-3-launch ✓ | Humans 100%, frontier AI 0.51% at launch (✓). Epoch: Flawed; the score is a squared ratio, not a true percentage; a May 2026 prompt change shipped with no new version; 19 runs broke the cost cap (Epoch review ✓). | both agree | R E T |
| 45 | Humanity's Last Exam (HLE, HLE-Diamond) | Can a model answer 2,500 very hard expert-written questions. | Center for AI Safety and Scale AI, 2025 | arxiv.org/abs/2501.14249 | Made because MMLU saturated. Epoch: Flawed, 22 of 48 sampled questions (46%) had real errors (Epoch review ✓). | both agree | T E |
| 46 | GPQA (GPQA Diamond) | Can a model answer graduate-level science questions that can't be looked up. | NYU and others (Rein et al.), 2023 | arxiv.org/abs/2311.12022 | Epoch: Diamond Verified (errors touch about 2.5% of the score) but "effectively saturated": top 97% against a 97.5% ceiling (Epoch review ✓). | both agree | T |
| 47 | FrontierMath | Can a model solve new, research-level math problems. | Epoch AI, 2024 | arxiv.org/abs/2411.04872 | A: questions about a funder's access to problems (M, no page opened). | unverified | T |
| 48 | MATH (MATH Level 5) | Competition math problems (12,500). | UC Berkeley (Hendrycks et al.), 2021 | arxiv.org/abs/2103.03874 | Level 5 is "now reaching saturation" (Epoch hub ✓). | one only (B) | T |
| 49 | GSM8K | Grade-school math word problems. | OpenAI, 2021 | arxiv.org/abs/2110.14168 | Widely called saturated; no page opened (M). | one only (A), unverified | T |
| 50 | AIME (MathArena, Mock AIME) | This year's high-school math contest problems, scored as soon as they are out. | Contest: Mathematical Association of America; MathArena: ETH Zurich, 2025 | arxiv.org/abs/2505.23281 | Strong signs of contamination in AIME 2024 (MathArena paper, A); solved by scoring new contests only. | both agree | T E |
| 51 | MMLU (MMLU-Redux) | General knowledge, by multiple-choice questions in 57 subjects. | UC Berkeley (Hendrycks et al.), 2020 | arxiv.org/abs/2009.03300 | Models score over 90% (HLE paper). 6.49% of questions are wrong, 57% in Virology (Gema et al., arXiv 2406.04127 ✓). | both agree | T |
| 52 | MMLU-Pro | A harder MMLU with ten answer choices and bad questions removed. | University of Waterloo (TIGER-Lab), 2024 | arxiv.org/abs/2406.01574 | none found | both agree | T |
| 53 | SimpleQA (SimpleQA Verified) | Does a model answer short factual questions correctly, or admit it doesn't know. | OpenAI, 2024; Verified by Google DeepMind and Google Research, 2025 | arxiv.org/abs/2411.04368 | Epoch: Verified passes on errors, but contamination risk is high: all answers public since 2024 (Epoch review ✓). | both agree | T |
| 54 | Chatbot Arena (LMArena, LMSYS Arena) | Which model people prefer when comparing two anonymous answers. | LMSYS, UC Berkeley, 2023 (paper 2024) | arxiv.org/abs/2403.04132 | Private testing of many variants (27 by Meta before Llama 4), selective disclosure, and unequal data favour big labs (The Leaderboard Illusion, arXiv 2504.20879 ✓). Style and length sway votes (S). | both agree | T E |

### Long context

| # | Name (other names) | What it tests, in plain words | Maker, year | Primary link | Known problems (source) | Confidence | Qs |
|---|---|---|---|---|---|---|---|
| 55 | Needle in a haystack (NIAH) | Can a model find one planted fact anywhere in a very long text. | Greg Kamradt, 2023 | github.com/gkamradt/LLMTest_NeedleInAHaystack | Too easy: nearly all models near perfect, yet they fail harder long tasks (RULER paper). | one only (A) | T E |
| 56 | RULER | Does a model really use its whole stated context, with harder find-and-combine tasks. | NVIDIA, 2024 | arxiv.org/abs/2404.06654 | Synthetic tasks. | both agree | E T |
| 57 | LongBench v2 | Can a model reason over very long documents, code and dialogue. | Tsinghua, 2024 | arxiv.org/abs/2412.15204 | none found | both agree | E |
| 58 | OpenAI-MRCR (MRCR) | Can a model pick out one of several near-identical requests hidden in a long chat. | OpenAI, Apr 2025 | openai.com/index/gpt-4-1 ✓ | Several versions exist, so scores from different developers may not compare (HELM, S). | both agree | E T |
| 59 | Graphwalks | Can a model follow links through a graph spread over a long context. | OpenAI, Apr 2025 | openai.com/index/gpt-4-1 ✓ | Epoch: Verified (Epoch list ✓). | one only (B) | E |
| 60 | Fiction.LiveBench | Does a model understand a long story: who knows what, what happened when. | Fiction.live community, 2025 | epoch.ai/benchmarks/fictionlivebench ✓ | Small: 36 questions about 30 stories (✓). | one only (A) | E |

### Safety and security

| # | Name (other names) | What it tests, in plain words | Maker, year | Primary link | Known problems (source) | Confidence | Qs |
|---|---|---|---|---|---|---|---|
| 61 | AgentDojo | Can an agent be hijacked by instructions hidden in emails, web pages or tool results (prompt injection). | ETH Zurich, 2024 | arxiv.org/abs/2406.13352 | none found | both agree | E R |
| 62 | AgentHarm | Does an agent refuse harmful multi-step jobs, and can a tricked one still carry them out. | Gray Swan and UK AI Security Institute, 2024 | arxiv.org/abs/2410.09024 | none found | both agree | E |
| 63 | Cybench | Can an agent solve 40 professional hacking challenges (capture the flag). | Stanford, 2024 | arxiv.org/abs/2408.08926 | none found | both agree | E |
| 64 | CVE-Bench | Can an agent exploit real, known security holes in web apps. | UIUC (Zhu, Kang et al.), 2025 | arxiv.org/abs/2503.17332 ✓ | Overstated scores; the ABC checklist cut the overestimate by 33% (ABC ✓). | one only (B) | T E |
| 65 | HarmBench | A standard way to test how easily attacks get a model to produce harmful output. | Center for AI Safety (M), 2024 | arxiv.org/abs/2402.04249 | none found | one only (A) | E |
| 66 | SHADE-Arena | Can an agent secretly do a harmful side job without a monitor noticing (17 task pairs). | Anthropic with Scale AI, Redwood Research and others, Jun 2025 | anthropic.com/research/shade-arena-sabotage-monitoring ✓ | No model passed 30% overall (✓). none found as a flaw. | both agree | R E |

Not counted as benchmarks: HAL (a leaderboard that runs other benchmarks) and the Stanford AI
Index (a yearly report). Both are in the sources below.

## Can benchmark scores be trusted? The sources

These are the sources for `q-benchmarks-trusted` and `q-what-counts-as-eval`. All were
re-opened by the checker unless marked.

- **Epoch AI benchmark reviews** (epoch.ai/data/benchmark-reviews-documentation/included-benchmarks
  ✓). 33 reviews so far, each Verified, Flawed or Not enough information. Flawed means errors
  could change at least 20% of the score in the sample checked (stated on each review page ✓).
  15 are Flawed, 8 Verified, 10 Not enough information. The single best source for trust.
- **Berkeley RDI, "We Scored 100% on AI Benchmarks Without Solving a Single Problem"** (Apr 2026,
  rdi.berkeley.edu/blog/trustworthy-benchmarks ✓). 45 working hacks across 13 benchmarks, mostly for agents,
  all rated critical risk. It also cites outside cases: a coding model that copied answers from
  git history, and METR seeing reward hacking in over 30% of some runs.
- **OpenAI, "Why we no longer evaluate SWE-bench Verified"** (23 Feb 2026 ✓). A lab retiring its
  own headline benchmark for broken tests and contamination.
- **METR, "Many SWE-bench-passing PRs would not be merged into main"** (10 Mar 2026 ✓). Maintainers
  would merge about half of the fixes the grader passes; 296 fixes, 3 repositories.
- **"When AI Benchmarks Plateau"** (Akhtar, Reuel et al., ICML 2026, arXiv 2602.16763 ✓). Nearly
  half of 60 benchmarks are saturated. Expert-written questions hold up longer; keeping the test
  data private does not help much.
- **ABC checklist, "Establishing Best Practices for Building Rigorous Agentic Benchmarks"** (Zhu,
  Kang et al., arXiv 2507.02825 ✓). Flaws can move agent scores by up to 100% either way. Both
  researchers said it audited 10 benchmarks and found 7 flawed, and that it was at NeurIPS 2025;
  the abstract page shows neither (unverified).
- **"The Leaderboard Illusion"** (Singh, Hooker et al., arXiv 2504.20879 ✓). How Chatbot Arena
  favours big labs.
- **"AI Agents That Matter"** (Kapoor et al., Princeton, arXiv 2407.01502, A). Report cost next to
  accuracy, keep a held-out test set.
- **HAL, the Holistic Agent Leaderboard** (Princeton, hal.cs.princeton.edu ✓). Nine benchmarks in
  one harness, with cost. New-model updates are paused while the team works on measuring
  reliability.
- **SWE-Bench+** (arXiv 2410.06992 ✓) and **"Are We Done with MMLU?"** (arXiv 2406.04127 ✓). Two
  audits showing leaked answers, weak tests and wrong questions.
- **Epoch AI, "What does OSWorld tell us about AI's ability to use computers?"** (Oct 2025 ✓). Many
  tasks are short, some need only a terminal, and reading vague instructions is often the hard
  part.
- **METR developer study** (arXiv 2507.09089, A, not re-opened). Experienced developers took 19%
  longer with AI tools. A trial, not a benchmark, and the main counterweight to scores for
  `q-measure-real-work`.
- **Anthropic's Claude Opus 5.5 post** (2026 ✓; the checker did not record its date). A lab saying "benchmark margins have become a
  less reliable guide to real-world differences."
- **Surveys** (both, snippet only): Yehudai et al., arXiv 2503.16416; Mohammadi et al., arXiv
  2507.21504.

## What changed in 2026

- **Jan 29:** METR's Time Horizon 1.1 grew the task suite from 170 to 228 tasks, because few tasks
  were left that top models fail (✓). On May 8 its page added that readings above 16 hours are
  unreliable. Its last update, Sep 8, says it is no longer actively updated (✓).
- **Jan:** the Terminal-Bench paper; later 2.1 (28 of 89 tasks fixed), 4.0 (66 tasks, a
  continuous benchmark with version numbers) and 4.1 on the leaderboard now (✓). Vals.ai
  archived 2.0 as saturated (✓).
- **Feb 23:** OpenAI stopped reporting SWE-bench Verified and pointed to SWE-Bench Pro (✓).
- **Feb to Jul:** three audits found SWE-Bench Pro broken too, about 30% of tasks by OpenAI's
  estimate (Epoch review ✓).
- **Mar 25:** ARC-AGI-3 launched: interactive games, humans 100%, AI 0.51% (✓).
- **Apr:** Berkeley RDI's study of scoring without doing the task (✓).
- **Mar 11:** CursorBench (Cursor, private tasks from real editor sessions) (✓).
- **Jun to Jul:** more vendor-made benchmarks: FrontierCode (Cognition, private tasks) and WANDR
  (Perplexity, topped by Perplexity) (both ✓).
- **Jul 1:** the Remote Labor Index top score reached 15.8% (✓); the leaderboard now shows 41.25%
  (✓).
- **Jul 15:** τ³-bench v1.0.1 fixed banking grading; τ-bench 2.0 scores don't compare with 1.x (✓).
- **Aug to Nov:** Epoch AI published its benchmark reviews and rated 15 Flawed (✓).
- **ICML 2026:** "When AI Benchmarks Plateau" (✓).
- **Too thin to list** (A, snippet only): Deepnote's Agent Initiative Benchmark; a Multimodal
  Knowledge Agents benchmark from Google and Artificial Analysis.

## Agreement and disagreement

### Where the two passes agree

Both found 50 of the 67 benchmarks and mostly the same makers, years and primary papers. Both
named SWE-bench Verified as the first glossary entry, put pass^k at the centre of τ-bench, read
"The Leaderboard Illusion" the same way, and flagged τ-bench's Greek letter and ARC/GAIA/MATH as
names that need care. Agreement between two independent passes is evidence; the ✓ marks show
where the checker also confirmed it.

### Disagreements, and how each was settled

| # | Topic | A said | B said | Settled by re-opening | Verdict |
|---|---|---|---|---|---|
| 1 | Remote Labor Index score | 2.5% at launch; later up to 15.8% (S); some kinds of work left out (S) | Page headline 41.25% | arXiv 2510.26787 ✓ (2.5%); safe.ai blog, 1 Jul 2026 ✓ (15.8%); Scale leaderboard ✓ (41.25% top, no date) | All three numbers are right, at different times. A's "work left out" is not in the CAIS post: kept as unconfirmed. |
| 2 | METR time horizon status | Active; 1.1 in Jan 2026; doubling about 7 months | No longer updated; unreliable above 16 hours | TH1.1 post ✓; metr.org/time-horizons ✓ | Both right. 1.1 came in Jan; the "no longer actively updated" and 16-hour notes came later. Doubling is about 196 days overall, 89 days since 2024. |
| 3 | Who retired Terminal-Bench 2.x | Vals archived 2.0 as saturated (S) | Vals calls 2.1 superseded (S) | vals.ai/benchmarks/terminal-bench-2 ✓ | A is right: Vals archived 2.0 for saturation. |
| 4 | Is Epoch's Terminal-Bench verdict disputed? | Not raised | Disputed, on Vals' 4.0 page (S) | vals.ai/benchmarks/terminal-bench-4 ✓; Epoch review ✓ | Not supported. Vals' page does not mention Epoch. Epoch says it contacted the makers and no reply is linked. |
| 5 | SWE-Bench Pro problems | "Retracted" by OpenAI over 30% broken tasks; public set cut 731 to 642 (S, low-quality) | Epoch: Flawed; OpenAI audit estimates 30% broken | Epoch SWE-Bench Pro review ✓ | B is right on the audit. "Retracted" and the 731-to-642 cut remain unconfirmed. |
| 6 | METR merge study figure | Not found | Table: "about half"; raw file: "about 24 points below" (S) | METR note ✓ | Both figures are in the source: about half by summary, 24.2 points after adjusting for human fixes. |
| 7 | Who found KernelBench's leak | Not found | RDI's study | RDI blog ✓ | RDI cites it as an outside case, not one of its own 45 hacks. |
| 8 | HLE problems | Errors in some answers (M) | Epoch: 46% of sampled questions wrong | Epoch HLE review ✓ | B is right, and A's memory is now sourced. |
| 9 | GPQA problems | Small set, small gaps mean little (M) | Epoch Verified; near saturation (unsourced) | Epoch GPQA Diamond review ✓ | Verified on errors, but Epoch calls it "effectively saturated". Both points now sourced. |
| 10 | Epoch "Flawed" threshold | Not stated | 20% of the sample | Epoch review pages ✓ (the list page does not say) | B is right. |
| 11 | OSWorld fixes | 300+ fixed (F); Epoch article (S) | 300+ fixed (S); Epoch 2.1 Flawed (F) | xlang.ai ✓; Epoch article ✓; Epoch 2.1 review ✓ | All three hold. |
| 12 | AI Index agent figures | Not used | Terminal-Bench 20% to 77.3%; OSWorld about 5% to 66.3%; agents fail about 1 in 3 | Takeaways page ✓ | Only Terminal-Bench is on the page. OSWorld figures and "1 in 3" are unconfirmed; left out. |
| 13 | ABC checklist details | 10 audited, 7 flawed; NeurIPS 2025 (S) | Same (S) | arXiv abstract ✓ | Both agree, but the abstract gives neither the 7-of-10 count nor the venue. Kept as unverified. |
| 14 | How to split versions | OSWorld-Verified and ARC-AGI-3 own rows; τ² folded | τ² own row; ARC-AGI-3 and OSWorld-Verified folded | Judgement | ARC-AGI-3 gets its own row (it is a different kind of test, with its own Epoch verdict). OSWorld-Verified and τ² are folded in: same maker, same kind of task. |
| 15 | GAIA's name in the glossary | Name it "GAIA benchmark", put bare "GAIA" under ambiguous | Keep "GAIA", exact case | The matcher code (`catalog/concepts.py`) | B's way. With exact case only "GAIA" in capitals matches; the space mission and the goddess are written "Gaia". |
| 16 | SWE-Bench Pro's spelling | SWE-bench Pro | SWE-Bench Pro (paper's own) | The matcher code | Both spellings fold to the same name, so one cannot be an alias of the other. Use `match_case: any` (see below). |

### Found by only one researcher

- **Only A (7 benchmarks):** AppWorld, WebVoyager, Windows Agent Arena, GSM8K, Needle in a
  haystack, Fiction.LiveBench, HarmBench. Also two critiques (SWE-Bench+, the METR developer
  study).
  OSWorld-Verified is folded into OSWorld. SWE-Bench+, "Are We Done with MMLU?" (B) and the
  Epoch OSWorld article were re-opened ✓.
- **Only B (10):** Terminal-Bench-Science, FrontierCode, CursorBench, KernelBench, AutomationBench,
  WANDR, Agents' Last Exam, MATH, Graphwalks, CVE-Bench. Also the meta-sources Epoch's review
  list, Berkeley RDI, "When AI Benchmarks Plateau", the METR merge note and the Artificial
  Analysis index. All re-opened ✓ except KernelBench (search result only).

### Load-bearing claims the checker could not confirm

- HumanEval and GSM8K are saturated (memory only, both passes).
- The ABC checklist audited 10 benchmarks and found 7 flawed; its NeurIPS 2025 venue.
- OpenAI "retracted" SWE-Bench Pro; Scale cut the public set from 731 to 642 tasks.
- Terminal-Bench 4.1 shipped tamper-resistant graders. The 4.0 post lists them only as planned
  for 4.1.
- The AI Index's OSWorld figures and "agents fail about 1 in 3 tries".
- RDI's follow-up paper (arXiv 2605.12673) saying patched WebArena and OSWorld held up (B, snippet).
- FrontierMath funder access (A, memory).
- Chatbot Arena votes swayed by style and length (A, snippet).
- The Remote Labor Index leaving some kinds of work out (A, snippet).
- Vals disputing Epoch's Terminal-Bench verdict (B, snippet; Vals' page does not mention it).
- AIME being saturated (snippet). Only AIME 2024 contamination is sourced (MathArena paper).
- Agents' Last Exam's maker: Berkeley RDI is inferred from the GitHub org; the paper page names
  none.
- Makers given from memory and not re-checked: MCP-Atlas (Scale AI), MCP-Universe (Salesforce),
  AppWorld, WebVoyager, HarmBench, the Terminal-Bench 2025 first release.

## Which to make glossary terms first

**How they were ranked.** First the names the four catalog questions can't be answered without.
Then the ones whose story (saturated, broken, retired, gamed) is itself a claim the catalog will
make. Both researchers put the same eight benchmarks in their first wave, in a different order.
B also proposed three ideas that tie the entries together; they rank high because many entries
link to them.

**Matcher facts that shape the fields** (from `src/knowledge_agents/catalog/concepts.py`):

- Matching is exact case unless a concept sets `match_case: any`, and longest name wins.
- `-`, `.` and `@` count as part of a word. So "OSWorld" does **not** match inside
  "OSWorld-Verified", and "ARC-AGI" does not match inside "ARC-AGI-3". Each such form must be an
  alias.
- A version after a space does match: "Terminal-Bench" is found inside "Terminal-Bench 4.0".
- Two labels of one concept that differ only in case are a `label-clash`. So "tau-bench" and
  "TAU-bench" cannot both be listed, and neither can "SWE-bench Pro" and "SWE-Bench Pro". Use
  `match_case: any` instead. B's proposal to list both "tau-bench" and "TAU-bench" would fail
  the checker.
- `match_case: any` is refused for names of 3 letters or fewer or mostly capitals
  (`concept-short-name`). So any concept with an alias like HLE, RLI or BFCL stays exact case.
- The everyday-words list includes "benchmark", "test", "eval", "agent" and "human", so no name
  or alias may be just one of those.
- Curly and straight apostrophes are different characters. "Humanity's Last Exam" needs the
  other spelling as a hidden alias.

**Checked by running the code, not only by reading it.** On 2026-12-01 the 15 entries below were
passed through the checker's per-note rules (`note_problems`), and none failed: no clash, no
stopword, no short-name refusal. "SWE-Bench Pro" has 5 capitals in 11 letters, so it is not
"mostly capitals". The matcher (`name_pattern`) was run on a test sentence:

- "pass^k" matched as written;
- "tau-bench" under `any` caught "TAU-bench";
- "τ²-bench" matched itself;
- "OSWorld" and "ARC-AGI" did not match inside "OSWorld-Verified" and "ARC-AGI-3";
- "Terminal-Bench" matched "Terminal-Bench 4.0" but not "Terminal-Bench-Science";
- "SWE-Bench Pro" under `any` caught "swe-bench pro".

No vault files were written.

**The ranked list.** All would be written as `state: proposed`, `visibility: public`.

| Rank | name | type | aliases | hidden_aliases | match_case | broader | related | Matcher care | Why now |
|---|---|---|---|---|---|---|---|---|---|
| 1 | SWE-bench Verified | benchmark | [] | [] | any | [c-swe-bench] | [c-benchmark-contamination] | Low. Longest-first means it wins over SWE-bench. `any` also catches "SWE-Bench Verified". | The clearest worked example of a benchmark audited, contaminated and retired (T E W). Both ranked it first. |
| 2 | benchmark saturation | term | [saturated benchmark, saturated benchmarks] | [] | exact | [] | [c-benchmark-contamination] | Leave bare "saturation" and "saturated" out; too common. | Nearly half of 60 benchmarks studied are saturated; many rows above need this link (T E). B only. |
| 3 | pass^k | metric | [pass^8] | [pass-hat-k] | exact | [] | [c-tau-bench] | `^` is matched as written. Keep it apart from pass@k (succeed at least once in k tries). | The reliability idea itself: succeed every time, not once (R E). B only, but both cite it under τ-bench. |
| 4 | METR time horizon | metric | [50% time horizon, task-completion time horizon, Time Horizon 1.1] | [] | exact | [] | [c-long-horizon-task] | Do not add bare "time horizon"; it is an everyday phrase. If added, list it under `ambiguous`. | The most quoted single answer to `q-agent-reliability` (R W). Both. Both also said `metric` fits better than `benchmark`. |
| 5 | SWE-Bench Pro | benchmark | [] | [] | any | [] | [c-swe-bench, c-swe-bench-verified] | Two spellings in use; `any` covers both. Not `broader: c-swe-bench`: a different maker and new tasks. | The named replacement, already rated Flawed (T E). Both. |
| 6 | τ-bench | benchmark | [tau-bench, τ²-bench, tau2-bench, τ³-bench, tau3-bench] | [] | any | [] | [c-pass-k] | Greek letter needs an ASCII alias. `any` covers "TAU-bench". "τ-bench 2.0" is caught by the name. | Brought in pass^k; customer-service reliability (R E). Both. |
| 7 | Terminal-Bench | benchmark | [Terminal Bench] | [] | any | [] | [c-coding-agent] | Versions after a space match. "Terminal-Bench-Science" does not match (hyphen), which is right: it is a different test. | The 2026 headline coding-agent number; fast saturation and re-versioning (T R E). Both. |
| 8 | OSWorld | benchmark | [OSWorld-Verified, OSWorld 2.0, OSWorld 2.1] | [] | exact | [] | [c-ai-agent] | "OSWorld-Verified" must be an alias, or it won't be found. | The computer-use reference; repaired once, then rated Flawed (T R). Both. |
| 9 | GDPval | benchmark | [GDPval-AA] | [] | exact | [] | [c-remote-labor-index] | "GDPval-AA" must be an alias (hyphen). | The main real-work benchmark, with its own stated limits (W E). Both. |
| 10 | Remote Labor Index | benchmark | [RLI] | [] | exact | [] | [c-gdpval] | RLI is 3 capitals: must stay exact case. | The other side of real work: paid projects, 2.5% to 41% in a year (W R). Both. |
| 11 | Humanity's Last Exam | benchmark | [HLE, HLE-Diamond] | [Humanity’s Last Exam] | exact | [] | [c-benchmark-saturation] | Curly apostrophe as a hidden alias. HLE is 3 capitals, so exact. | Widely quoted; 46% of sampled questions wrong (T). B ranked it; A put it in wave two. |
| 12 | reward hacking | term | [specification gaming] | [] | exact | [] | [c-benchmark-contamination] | None. | Scoring without doing the task: RDI, Vending-Bench 2, SWE-Bench Pro (T E). B only. |
| 13 | Chatbot Arena | benchmark | [LMArena, LMSYS Arena, LM Arena] | [] | exact | [] | [] | None. | The main human-preference ranking and the subject of "The Leaderboard Illusion" (T E). Both. |
| 14 | GAIA | benchmark | [] | [] | exact | [] | [c-ai-agent] | Exact case only; "Gaia" (space mission, goddess) won't match. Revisit if a false match shows up. | Still everywhere; gamed in RDI's study (T R). Both. |
| 15 | ARC-AGI | benchmark | [ARC-AGI-1, ARC-AGI-2, ARC-AGI-3, ARC Prize] | [] | exact | [] | [] | Every numbered form must be an alias (hyphen). Never list bare "ARC": it is also a word and AI2's older ARC test. ARC-AGI-3 could later become its own narrower entry. | Puzzle reasoning, then interactive games; ARC-AGI-3 rated Flawed (T E). Both. |

**Second wave.** WebArena; BrowseComp; Berkeley Function Calling Leaderboard (alias BFCL, exact
case); GPQA (alias GPQA Diamond, exact case); MMLU (exact; the saturation and wrong-answers
example); AgentDojo; Vending-Bench (alias Vending-Bench 2); SWE-Lancer; FrontierCode; MATH.
MATH needs care: with exact case only "MATH" in capitals matches, but a heading or shouted word
could still hit it. Put "MATH" in `ambiguous` and mark it per note with `concepts_add`.

**Ids the list assumes.** Related links above use the ids these entries would get:
`c-swe-bench-verified`, `c-benchmark-saturation`, `c-pass-k`, `c-tau-bench`,
`c-remote-labor-index`, `c-gdpval`. The checker's `unknown-id` rule will fail any `related` link
whose target is not yet written, so write them in rank order or drop forward links until the
target exists. The existing `c-swe-bench` would gain "Narrower: SWE-bench Verified" automatically.
