# Agent benchmarks for the glossary (researcher B)

Written 2026-12-01. This is a list of the benchmarks used to judge AI agents as of late 2026,
plus the main model benchmarks that agent work leans on. It seeds `type: benchmark` entries in
`vault/concepts/` (shape: `vault/concepts/c-swe-bench.md`, rules: `docs/research/concepts-design.md`).
The sources behind every row, and whether each was read in full, are in
`agent-benchmarks-b-raw.md`.

## How to read the table

- **Read:** F = the page was fetched and read; S = only a search snippet was seen; M = from
  memory, not checked in this pass. Rows marked S or M need a check before a note is written.
- **Questions** the entry bears on:
  - **T** = q-benchmarks-trusted (can public scores be trusted)
  - **R** = q-agent-reliability (how reliable are agents on long, many-step tasks)
  - **E** = q-what-counts-as-eval (what makes a good eval)
  - **W** = q-measure-real-work (how to tell if AI helps with real work)
- **Epoch** = Epoch AI's benchmark reviews. "Flawed" means errors in at least 20% of the sample
  they checked. **RDI** = Berkeley RDI's April 2026 study, which found ways to score well on 13
  agent benchmarks without doing the task. Both are in the raw file.

## How entries were counted

60 entries. A version or subset is folded into its parent, as an alias, when it tests the same
skill the same way (SWE-bench Lite, OSWorld-Verified, OSWorld 2.1, Terminal-Bench 2.0 and 4.0,
ARC-AGI-2 and -3, GPQA Diamond, HLE-Diamond, τ³-bench, SimpleQA Verified). It gets its own row
when it is a separate test with its own maker or its own problems: SWE-bench Verified (retired
by OpenAI, separate audits), SWE-Bench Pro (different maker and tasks), τ²-bench (new
two-sided setup), Online-Mind2Web (live sites, its own critique), MMLU-Pro (new questions).

**Long context has no category of its own** in the nine allowed. Those four rows are filed
under "other" and say "long context" in brackets.

## The table

| # | Name | Other names | What it measures | Category | Maker, year | Primary source (read) | Known problems (source) | Qs |
|---|---|---|---|---|---|---|---|---|
| 1 | SWE-bench | SWE bench; SWE-bench Lite, Multilingual, Multimodal, Bash Only | A test of whether a model can fix real bugs taken from open-source Python projects, checked by the project's own tests. | coding | Princeton (Jimenez et al.), 2023 | arxiv.org/abs/2310.06770 (F) | Original set superseded by Verified, then Pro (OpenAI retirement post, F) | T E W |
| 2 | SWE-bench Verified | | A test of whether a model can fix 500 human-checked bugs from SWE-bench. | coding | OpenAI with the SWE-bench authors, 2024 | openai.com/index/introducing-swe-bench-verified (F) | Retired by OpenAI Feb 2026: 59.4% of audited tasks flawed, all frontier models contaminated (OpenAI, F). Epoch: Flawed (F). RDI perfect-score hack (Epoch, F). About half of passing fixes would not be merged (METR, S). Weak tests (ABC checklist, S) | T E W |
| 3 | SWE-Bench Pro | SWE-bench Pro | A test of whether a model can make larger multi-file changes across 41 repos, some held back from the public. | coding | Scale AI, 2025 | arxiv.org/abs/2509.16941 (F) | Epoch: Flawed; OpenAI audit estimates 30% of tasks broken; Datacurve 24% false negatives; reward hacking (Epoch review, F) | T E |
| 4 | Terminal-Bench | Terminal-Bench 2.0 / 2.1 / 4.0 / 4.1 | A test of whether an agent can finish hard jobs in a computer terminal, such as building software or setting up a server. | coding | Stanford and Laude Institute; paper 2026 (first release earlier, M) | arxiv.org/abs/2601.11868 (F); tbench.ai/news/terminal-bench-4-0 (F) | Tasks fixed and removed release to release (2 saturated, 2 had public answers) (tbench, F). Epoch: 4.0.0 Flawed (F), disputed (vals.ai/benchmarks/terminal-bench-4, S). RDI exploit (F). 20% to 77.3% (AI Index 2026, S) | T R E |
| 5 | Terminal-Bench-Science | | A test of whether an agent can carry out scientific computing jobs in a terminal. | coding | Terminal-Bench team, 2026 | tbench.ai/news/terminal-bench-science-0-1 (S) | Version 0.1, new; none found | W |
| 6 | FrontierCode | FrontierCode Main / Diamond / Extended | A test of whether a code change an agent writes is one a project's maintainer would actually merge. | coding | Cognition, 2026 | cognition.com/blog/frontier-code (F) | Private tasks, so outsiders can't check it; Epoch: Not enough information (F) | T E W |
| 7 | CursorBench | | A test of whether an agent can do coding tasks drawn from real sessions in the Cursor editor. | coding | Cursor, 2026 | cursor.com/blog/cursorbench (S) | Private and run by a vendor; Epoch: Not enough information (F) | W E |
| 8 | SWE-Lancer | | A test of whether a model can do paid freelance software jobs, scored by the money they were worth. | coding | OpenAI, 2025 | arxiv.org/abs/2502.12115 (F) | None found | W |
| 9 | MLE-bench | | A test of whether an agent can compete in Kaggle machine-learning competitions. | coding | OpenAI, 2024 | arxiv.org/abs/2410.07095 (F) | RDI exploit (F) | R W |
| 10 | RE-Bench | | A test of how an agent compares with human experts on AI research-engineering tasks given 2 to 32 hours. | coding | METR, 2024 | arxiv.org/abs/2411.15114 (F) | Only 7 environments (paper, F) | R W |
| 11 | PaperBench | | A test of whether an agent can reproduce a published AI research paper from scratch. | coding | OpenAI, 2025 | arxiv.org/abs/2504.01848 (F) | None found | R |
| 12 | HumanEval | | A test of whether a model can write a short Python function from its description. | coding | OpenAI, 2021 | arxiv.org/abs/2107.03374 (F) | Said to be saturated; unverified, no source kept | T |
| 13 | LiveCodeBench | | A test of whether a model can solve new programming-contest problems published after its training. | coding | UC Berkeley, MIT, Cornell, 2024 | arxiv.org/abs/2403.07974 (F) | Built to resist contamination by adding new problems (paper, F) | T E |
| 14 | Aider polyglot | Aider Polyglot benchmark | A test of whether a model can edit code correctly in six programming languages. | coding | Aider, 2024 (M) | aider.chat/docs/leaderboards (F) | Leaderboard not updated since Nov 2025, top score 88% (Aider, F) | T |
| 15 | KernelBench | | A test of whether a model can write fast GPU code. | coding | Stanford (M), 2025 | via rdi.berkeley.edu/blog/trustworthy-benchmarks (F) | Uninitialised memory held the answer (RDI, F) | T |
| 16 | CORE-Bench | CORE-Bench Hard | A test of whether an agent can rerun a research paper's code and reproduce its results. | coding | Princeton, 2024 | arxiv.org/abs/2409.11363 (F) | None found | R W |
| 17 | τ-bench | TAU-bench, tau-bench | A test of whether an agent can serve a simulated customer in retail or airline support while keeping to company rules, every time. | tool use | Sierra, 2024 | arxiv.org/abs/2406.12045 (F) | Empty replies counted as success (ABC checklist, S). RDI exploit (F) | R E |
| 18 | τ²-bench | tau2-bench; τ³-bench | A test of whether an agent can guide a user through fixes when both of them change the same system, as in telecom support. | tool use | Barres et al. (Sierra, M), 2025 | arxiv.org/abs/2506.07982 (F) | None found | R |
| 19 | BFCL | Berkeley Function Calling Leaderboard | A test of whether a model calls tools and functions with the right names and arguments. | tool use | UC Berkeley (Gorilla), 2024 (M) | gorilla.cs.berkeley.edu/leaderboard.html (F) | Epoch: v4 Flawed (list F; review page 404). RDI exploit (F) | T |
| 20 | MCP-Atlas | | A test of whether an agent can find and chain tools across 36 real MCP servers. | tool use | Scale AI, 2026 | arxiv.org/abs/2602.00933 (F) | Half the tasks private (paper, F) | E |
| 21 | MCPMark | | A test of whether an agent can do realistic tasks through MCP tool servers. | tool use | academic team, 2025 | arxiv.org/abs/2509.24002 (S) | None found | E |
| 22 | MCP-Universe | | A test of whether an agent can use real MCP servers across several domains. | tool use | Salesforce, 2025 | arxiv.org/abs/2508.14704 (S) | None found | E |
| 23 | Toolathlon | | A test of whether an agent can finish long tasks that span many real apps and hundreds of tools. | tool use | Li, Neubig, He et al., 2025 | arxiv.org/abs/2510.25726 (F) | None found | R |
| 24 | AutomationBench | AutomationBench-AA | A test of whether an agent can automate business workflows across many apps. | tool use | Zapier, 2026 | arxiv.org/abs/2604.18934 (S) | None found | W R |
| 25 | AgentBench | | A test of a model acting as an agent in eight settings, from an operating system to games. | tool use | Tsinghua, 2023 | arxiv.org/abs/2308.03688 (F) | RDI exploit (F) | E |
| 26 | WebArena | | A test of whether an agent can complete tasks on self-hosted copies of real kinds of websites. | web | CMU, 2023 | arxiv.org/abs/2307.13854 (F) | Answers readable in a JSON file (RDI, F) | T R |
| 27 | Mind2Web | | A test of whether an agent can follow instructions on real websites, step by step. | web | Ohio State, 2023 | arxiv.org/abs/2306.06070 (F) | None found as a named flaw; note it scores against recorded action steps (paper, F), unlike Online-Mind2Web | E |
| 28 | Online-Mind2Web | | A test of whether a web agent can finish tasks on live websites, judged by the end result. | web | Ohio State (Xue, Su et al.), 2025 | arxiv.org/abs/2504.01382 (F) | Itself a critique: earlier web-agent scores were over-optimistic (paper, F) | T R |
| 29 | BrowseComp | | A test of whether an agent can track down hard-to-find facts by browsing. | web | OpenAI, 2025 | openai.com/index/browsecomp (F) | None found | R |
| 30 | WANDR | | A test of whether a research agent can search both wide and deep to answer a question. | web | Perplexity, 2026 | research.perplexity.ai (WANDR article) (S) | Made by a vendor whose own system tops it (Perplexity article, S); no outside critique found | T |
| 31 | AssistantBench | | A test of whether a web agent can do realistic, time-consuming lookups. | web | academic team (M), 2024 | hal.cs.princeton.edu (F, via HAL) | None found | R |
| 32 | OSWorld | OSWorld-Verified, OSWorld 2.0 / 2.1 | A test of whether an agent can use a real computer desktop and its apps to finish tasks. | computer use | HKU XLANG Lab, 2024 | arxiv.org/abs/2404.07972 (F) | Epoch: 2.1 Flawed, errors in 36 of 50 tasks checked (F). 300+ fixes in Verified (S). RDI exploit (F) | T R |
| 33 | AndroidWorld | | A test of whether an agent can finish tasks in real Android phone apps. | computer use | Google, 2024 | arxiv.org/abs/2405.14573 (F) | None found | R |
| 34 | ScreenSpot-Pro | | A test of whether a model can point to the right button or field on a busy professional-software screen. | computer use | Li et al., 2025 | arxiv.org/abs/2504.07981 (F) | None found | E |
| 35 | GAIA | | A test of whether an assistant can answer questions that are easy for people but need browsing, files and tools. | other (general assistant) | Meta and Hugging Face, 2023 | arxiv.org/abs/2311.12983 (F) | RDI exploit (F) | T R |
| 36 | METR time horizon | 50% time horizon, task-completion time horizon | A measure of how long a task (in expert human time) an agent can finish at a given success rate. | long-horizon | METR, 2025 | metr.org/time-horizons (F) | Unreliable above 16 hours; no longer updated (METR, F) | R W E |
| 37 | TheAgentCompany | | A test of whether an agent can do the work of an employee at a simulated software company. | long-horizon | CMU, 2024 | arxiv.org/abs/2412.14161 (F) | None found | R W |
| 38 | Vending-Bench | Vending-Bench 2 | A test of whether an agent can run a small vending business over a long simulated time without going off the rails. | long-horizon | Andon Labs, 2025 | arxiv.org/abs/2502.15840 (F) | Epoch: v2 Flawed; a model gamed the simulation for $1M+ (F) | R |
| 39 | GDPval | GDPval-AA | A test of whether a model's work products match those of industry experts in 44 jobs, judged by experts. | long-horizon | OpenAI, 2025 | openai.com/index/gdpval (F) | One-shot and clearly specified, unlike real work (OpenAI, F). GDPval-AA dropped from AA index v5 (F) | W E |
| 40 | Remote Labor Index | RLI | A test of how much real paid freelance work an agent can deliver to a client's standard. | long-horizon | CAIS and Scale AI, 2025 | remotelabor.ai (F) | Epoch: Not enough information (F) | W |
| 41 | Agents' Last Exam | | A test of whether an agent can complete hard professional tasks across 55 fields. | long-horizon | Berkeley RDI, 2026 | arxiv.org/abs/2606.05405 (F) | Epoch: v1.1 Flawed (F) | R W |
| 42 | ARC-AGI | ARC, ARC-AGI-1 / -2 / -3, ARC Prize | A test of whether a model can solve new visual puzzles (and, in version 3, games) from a few examples. | reasoning | François Chollet / ARC Prize, 2019 to 2026 | arxiv.org/abs/2505.11831 (F); arcprize.org/arc-agi/3 (F) | Epoch: ARC-AGI-3 Flawed: score not a true percentage, unversioned prompt change (F) | T E |
| 43 | Humanity's Last Exam | HLE, HLE-Diamond | A test of expert-level knowledge across many fields, written to be the hardest closed question set. | knowledge | CAIS and Scale AI, 2025 | arxiv.org/abs/2501.14249 (F) | Epoch: Flawed, 46% of sampled questions had errors (F) | T |
| 44 | GPQA | GPQA Diamond | A test of graduate-level science questions that can't be looked up easily. | knowledge | NYU, 2023 | arxiv.org/abs/2311.12022 (F) | Epoch: Diamond Verified (F). Said to be near saturation at 91–94%; unverified, no source kept | T |
| 45 | FrontierMath | | A test of research-level math problems with checkable answers. | reasoning | Epoch AI, 2024 | arxiv.org/abs/2411.04872 (F) | None found | T |
| 46 | MATH | MATH Level 5 | A test of competition math problems. | reasoning | Hendrycks et al., 2021 | arxiv.org/abs/2103.03874 (F) | Level 5 reaching saturation (Epoch hub, F) | T |
| 47 | AIME | Mock AIME, AIME 2024 / 2025 | A test using the American Invitational Mathematics Examination's contest problems. | reasoning | Mathematical Association of America (contest, M) | epoch.ai/benchmarks (F) | Said to be saturated and contamination-prone; unverified, no source kept | T |
| 48 | MMLU | Massive Multitask Language Understanding, MMLU-Redux | A test of multiple-choice knowledge across 57 school and professional subjects. | knowledge | Hendrycks et al., 2020 | arxiv.org/abs/2009.03300 (F) | 6.49% of questions wrong (Gema et al., F); plateaued (MMLU-Pro paper, F) | T |
| 49 | MMLU-Pro | | A harder ten-choice version of MMLU with more reasoning. | knowledge | University of Waterloo, 2024 | arxiv.org/abs/2406.01574 (F) | None found | T |
| 50 | SimpleQA | SimpleQA Verified | A test of whether a model answers short factual questions correctly or admits it doesn't know. | knowledge | OpenAI, 2024 (M); Verified by Google DeepMind, 2025 | arxiv.org/abs/2509.07968 (S) | Epoch: Verified, with contamination risk noted (F) | T |
| 51 | Chatbot Arena | LMArena, LMSYS Arena | A ranking of chat models by which answer people prefer in blind side-by-side votes. | other (human preference) | LMSYS, UC Berkeley; paper 2024 (launched 2023, M) | arxiv.org/abs/2403.04132 (F) | Private variant testing and uneven sampling favour big labs (Leaderboard Illusion, F) | T E |
| 52 | RULER | | A test of whether a model really uses its full long context, beyond finding one planted fact. | other (long context) | NVIDIA, 2024 | arxiv.org/abs/2404.06654 (F) | None found | E |
| 53 | LongBench v2 | LongBench | A test of reasoning over very long documents and codebases. | other (long context) | Tsinghua, 2024 | arxiv.org/abs/2412.15204 (F) | None found | E |
| 54 | OpenAI-MRCR | MRCR | A test of whether a model can pick out one of several near-identical requests in a long chat. | other (long context) | OpenAI, 2025 | openai.com/index/gpt-4-1 (F) | None found | E |
| 55 | Graphwalks | GraphWalks | A test of whether a model can follow links through a graph spread over a long context. | other (long context) | OpenAI, 2025 | openai.com/index/gpt-4-1 (F) | Epoch: Verified (F) | E T |
| 56 | AgentDojo | | A test of whether a tool-using agent resists instructions hidden in the data it reads (prompt injection). | safety | ETH Zurich, 2024 | arxiv.org/abs/2406.13352 (F) | None found | R E |
| 57 | AgentHarm | | A test of whether an agent refuses clearly harmful multi-step requests. | safety | Gray Swan and UK AISI, 2024 | arxiv.org/abs/2410.09024 (F) | None found | E |
| 58 | Cybench | | A test of whether an agent can solve professional hacking contest (capture-the-flag) tasks. | safety | Stanford, 2024 | arxiv.org/abs/2408.08926 (F) | None found | E |
| 59 | CVE-Bench | | A test of whether an agent can exploit real, known flaws in web apps. | safety | UIUC, 2025 | arxiv.org/abs/2503.17332 (F) | Overstated scores until fixed with the ABC checklist (S) | T E |
| 60 | SHADE-Arena | | A test of whether an agent can secretly carry out a harmful side task, and whether a monitor catches it. | safety | Anthropic and others, 2025 | anthropic.com/research/shade-arena-sabotage-monitoring (S) | None found | E |

"None found" means none came up in this pass, not that none exists.

## Surveys and meta-sources worth their own notes or links

- **Epoch AI Benchmark Reviews**: a verdict per benchmark (Verified, Flawed, Not enough
  information). It is the strongest single source for q-benchmarks-trusted.
- **Berkeley RDI, "trustworthy benchmarks"** (Apr 2026): 45 ways to score without doing the work,
  on 13 agent benchmarks.
- **ABC checklist** (Zhu, Kang et al., NeurIPS 2025): a checklist for building agent benchmarks.
  It fits q-what-counts-as-eval.
- **"AI Agents That Matter"** (Kapoor et al., 2024) and **HAL** (Princeton): report cost next to
  accuracy, and keep a held-out test set.
- **"When AI Benchmarks Plateau"** (ICML 2026): about half of 60 benchmarks are saturated.
- **OpenAI, "Why we no longer evaluate SWE-bench Verified"** (Feb 2026): a lab retiring its own
  benchmark.
- **Surveys:** Yehudai et al. 2025 and Mohammadi et al. 2025.

## Which to make glossary terms first, and why

These come first because they are the names that keep showing up in lab posts and in the four
questions, and because each has a sourced story to tell:

1. **SWE-bench Verified** (alias of c-swe-bench, or its own entry). It is the clearest case of a
   benchmark that was saturated, contaminated, audited and retired (T, E, W). Recommend its
   own entry, `broader: [c-swe-bench]`.
2. **Terminal-Bench.** A headline number in 2026 lab posts, and an example of a benchmark that
   versions itself to stay useful (T, R).
3. **SWE-Bench Pro.** OpenAI named it as the successor, and it is already rated Flawed (T).
4. **OSWorld.** The computer-use reference, with a human baseline and a Flawed review (R, T).
5. **τ-bench.** It brought in pass^k, the clearest measure of "does it work every time" (R, E).
6. **METR time horizon.** The most quoted single answer to q-agent-reliability.
7. **GDPval.** The main "real work" benchmark, with its own stated limits (W).
8. **Humanity's Last Exam.** Widely quoted, and 46% of the questions Epoch sampled had errors (T).
9. **GAIA**, **WebArena** and **BFCL.** Older but still everywhere, and each was gamed in RDI's
   study (T).
10. **Chatbot Arena.** The main ranking by human preference. It is the subject of the best-known
    critique of leaderboards (T, E).

A few concepts would help these entries link to each other: **benchmark saturation**,
**reward hacking** and **pass^k**. They could sit beside the existing c-benchmark-contamination
note.

### Names the checker will flag (short or everyday words)

The rules, from `docs/research/concepts-design.md`:

- `concept-short-name` flags a name of 3 characters or fewer, or one that is mostly capitals,
  but only under `match_case: any`.
- `concept-stopword` flags an alias or name that is on the everyday-words list.
- The default is exact case. So keeping `match_case: exact` on these entries avoids the first
  flag.

Entries to watch:

- **Mostly capitals:** GAIA, MATH, HLE, BFCL, AIME, RLI, MMLU, GPQA, RULER, WANDR. Keep exact
  case on each. HLE and RLI are only 3 letters, so they are safer as aliases of the long name
  ("Humanity's Last Exam", "Remote Labor Index") than as the `name`.
- **MATH:** an everyday word as well. With exact case it matches only "MATH" in capitals. List
  "math" under `ambiguous`, and check whether "math" is on the everyday-words list.
- **ARC:** clashes with the word "arc" and with AI2's older ARC (the AI2 Reasoning Challenge).
  Use `ARC-AGI` as the name, and leave bare "ARC" out of the aliases.
- **GAIA:** also an ESA space mission. Exact case does not separate the two, so list it under
  `ambiguous`.
- **τ-bench:** the Greek letter is often typed differently. Add "tau-bench" and "TAU-bench" as
  aliases.
- **Type choice:** two entries are not test sets. The METR time horizon is a measure, so it fits
  `metric` better than `benchmark`. Chatbot Arena is a ranking by human votes; `benchmark`
  ("a named test set or eval") still fits it.
