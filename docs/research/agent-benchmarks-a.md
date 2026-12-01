# Agent benchmarks: the list (researcher A)

**What this is.** The benchmarks people use in late 2026 to test AI agents, plus the main
language-model tests agent work leans on. It is meant to seed `benchmark` entries in
`vault/concepts/`. Each row's sources, and whether each page was opened, are in
[`agent-benchmarks-a-raw.md`](agent-benchmarks-a-raw.md). Gathered 2026-12-01.

**How rows are counted.** One row per benchmark. A new version gets its own row only when its
standing differs from the original (for example SWE-bench Verified is dropped by OpenAI while
SWE-bench Pro is recommended). Otherwise versions sit in the "other names" column. That gives
**58 rows**.

**Source marks.** F = the page was opened this session. S = seen only as a search result.
M = from memory, not seen this session. A "known problem" with no source found says "none found".

**Category.** The section headings group the rows. Mapped to the brief's categories:
Coding = coding; Tool use = tool use; Web = web; Computer use = computer use; Long tasks and real
work = long-horizon; Safety and security = safety; Long context = other. Under "Reasoning and
knowledge": rows 38, 39, 41, 47 = knowledge; rows 40, 42, 43, 44, 45 = reasoning; row 46
(ARC-AGI-3) = reasoning, with long-horizon play; row 48 (Chatbot Arena) = other.

**Unmarked judgements.** A phrase like "scores across versions don't compare" with no mark is my
own inference from the version notes, not a quoted finding. Where the "primary source" column
shows a secondary page (a conference listing, a leaderboard, a review), the primary page was not
opened.

**Which catalog question it bears on.**

- T = `q-benchmarks-trusted` (can public benchmark scores be trusted?)
- R = `q-agent-reliability` (how reliable are agents on long, many-step tasks?)
- E = `q-what-counts-as-eval` (what makes a good eval?)
- W = `q-measure-real-work` (how do you measure whether AI helps with real work?)

## The list

### Coding

| # | Name (other names) | What it measures, in plain words | Made by, year | Primary source | Known problems (source) | Bears on |
|---|---|---|---|---|---|---|
| 1 | HumanEval | Whether a model can write a short Python function from its description, checked by tests. | OpenAI, 2021 | arxiv.org/abs/2107.03374 (F) | Widely called saturated (M; no page opened). Short single functions, far from agent work. | T, E |
| 2 | SWE-bench (SWE-bench Lite, SWE-bench Full) | Whether a model can fix real bugs taken from open-source Python projects. | Princeton (Jimenez et al.), 2023 | arxiv.org/abs/2310.06770 (F) | Fixes leaked in the issue text in 32.67% of "successful" patches; weak tests let 31.08% through (SWE-Bench+, arXiv 2410.06992, F). OpenAI's Verified set says it supersedes the full and Lite sets (F). | T, E, W |
| 3 | SWE-bench Verified | The same bug-fixing test cut to 500 tasks that people checked were fair. | OpenAI with the SWE-bench authors, 2024 | openai.com/index/introducing-swe-bench-verified/ (F) | OpenAI stopped reporting it in Feb 2026: contaminated, and at least 59.4% of 138 audited hard tasks had flawed tests or descriptions (openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/, F). ABC checklist: too few test cases (arXiv 2507.02825, S). | T, E |
| 4 | SWE-bench Pro | Harder, longer bug-fixing and feature tasks from 41 repositories, some kept private so models can't have seen them. | Scale AI (Deng et al.), 2025 | arxiv.org/abs/2509.16941 (F) | Recommended by OpenAI in place of Verified (F). Reports that its own tasks were later found broken or trimmed (S, low-quality sites, unconfirmed). | T, E, R |
| 5 | SWE-Lancer | Whether a model can do real paid freelance coding jobs from Upwork, scored by the money earned. | OpenAI, 2025 | arxiv.org/abs/2502.12115 (F) | none found | W, E |
| 6 | LiveCodeBench | Coding contest problems added over time, so a model can be scored on problems newer than its training. | UC Berkeley and others (Jain et al.), 2024 | arxiv.org/abs/2403.07974 (F) | Built against contamination (F). none found beyond that. | T, E |
| 7 | Aider polyglot | Whether a model can solve 225 hard coding exercises in six languages by editing files. | Aider (Paul Gauthier), 2024 | aider.chat/docs/leaderboards/ (F) | Leaderboard not updated since Nov 2025 (F). | E |
| 8 | Terminal-Bench (2.0, 2.1, now 4.1) | Whether an agent can finish hard, realistic jobs in a computer terminal, checked by tests. | Stanford and Laude Institute (Merrill et al.), 2025; paper Jan 2026 | arxiv.org/abs/2601.11868 (F); tbench.ai (F) | Vals.ai archived its 2.0 board as saturated (S). 2.1 fixed 28 of 89 tasks (S). Site now shows 4.1 (F); scores across versions don't compare. | R, T, E |
| 9 | MLE-bench | Whether an agent can do machine-learning engineering, judged on 75 Kaggle competitions. | OpenAI, 2024 | arxiv.org/abs/2410.07095 (F) | none found | W, R |
| 10 | RE-Bench | Whether an agent can do open-ended AI research engineering, compared with human experts given 8 hours. | METR, 2024 | arxiv.org/abs/2411.15114 (F) | Only 7 environments (F). | R, W |
| 11 | PaperBench | Whether an agent can rebuild and rerun the experiments of a published AI paper from scratch. | OpenAI, 2025 | arxiv.org/abs/2504.01848 (F) | none found | R, W |
| 12 | CORE-Bench | Whether an agent can rerun a scientific paper's code and data and report its results. | Princeton, 2024 | arxiv.org/abs/2409.11363 (F) | none found | W, R |

### Tool use

| # | Name (other names) | What it measures, in plain words | Made by, year | Primary source | Known problems (source) | Bears on |
|---|---|---|---|---|---|---|
| 13 | τ-bench (tau-bench, τ²-bench, τ³-bench, τ-bench 2.0) | Whether a customer-service agent follows a company's rules and uses its tools right while talking with a simulated customer, and does so every time. | Sierra, 2024 (τ² 2025, τ³ and 2.0 2026) | arxiv.org/abs/2406.12045 (F); github.com/sierra-research/tau2-bench (F) | Counted empty answers as success (ABC, arXiv 2507.02825, S). 75+ task fixes in τ³; versions not comparable (README, F). Introduced pass^k: gpt-4o under 25% on all 8 tries (F). | R, T, E |
| 14 | Berkeley Function Calling Leaderboard (BFCL) | Whether a model calls the right tool with the right inputs, across single, multi-turn and agent-style tasks. | UC Berkeley (Gorilla), 2024 | gorilla.cs.berkeley.edu/leaderboard.html (F) | Four versions with different scoring (F); scores across versions don't compare. | E |
| 15 | AppWorld | Whether an agent can do everyday tasks across nine simulated apps by writing code, without breaking anything else. | Stony Brook and Allen AI, 2024 | arxiv.org/abs/2407.18901 (F) | none found | R, E |
| 16 | MCP-Atlas | Whether an agent picks and chains the right tools on 36 real MCP servers (MCP is a common plug-in standard for giving models tools). | Scale AI (M), 2026 | arxiv.org/abs/2602.00933 (F) | Half the tasks held back to resist contamination (F). | E, R |
| 17 | MCPMark | Whether an agent can carry out long create-read-update-delete jobs in tools like Notion, GitHub and a database through MCP. | Academic and industry team, 2025 | arxiv.org/abs/2509.24002 (S) | none found | R |
| 18 | MCP-Universe | Whether an agent can use real MCP servers across six areas such as maps, code repositories and finance. | Salesforce (M), 2025 | nips.cc/virtual/2025/124527 (S) | none found | R |
| 19 | Toolathlon (Tool Decathlon) | Whether an agent can finish long jobs that span many real apps and 600 tools, about 20 steps each. | HKUST (S), 2025 | arxiv.org/abs/2510.25726 (F) | none found; best model 38.6% at release (F). | R, W |

### Web

| # | Name (other names) | What it measures, in plain words | Made by, year | Primary source | Known problems (source) | Bears on |
|---|---|---|---|---|---|---|
| 20 | WebArena | Whether an agent can finish tasks on working copies of shopping, forum, code and map websites. | Carnegie Mellon, 2023 | arxiv.org/abs/2307.13854 (F) | ABC audit covered agent benchmarks of this kind (S); none specific opened. | R, E |
| 21 | Mind2Web | Whether an agent can follow instructions on 137 real websites, compared with recorded human steps. | Ohio State, 2023 | arxiv.org/abs/2306.06070 (F) | Judged against one recorded path, offline (M). Followed for live testing by Online-Mind2Web (my inference). | E |
| 22 | Online-Mind2Web | Whether an agent can finish 300 tasks on 136 live websites, as real users would ask. | Ohio State and others, 2025 | arxiv.org/abs/2504.01382 (F) | Its paper finds earlier web-agent results over-optimistic (F). | T, E |
| 23 | WebVoyager | Whether an agent can finish tasks on 15 popular live websites, judged by another model. | Zhejiang Univ. and Tencent (M), 2024 | arxiv.org/abs/2401.13919 (F) | Graded by a model (85% agreement with people) (F); called over-optimistic by Online-Mind2Web (F). | T, E |
| 24 | GAIA | Whether an assistant can answer real-world questions that need browsing, files and tools, easy for people. | Meta and Hugging Face, 2023 | arxiv.org/abs/2311.12983 (F) | Answers to 300 kept hidden to resist leakage (F). | E, R |
| 25 | BrowseComp | Whether an agent can dig up hard-to-find facts on the web by searching persistently. | OpenAI, 2025 | arxiv.org/abs/2504.12516 (F) | none found | R |
| 26 | AssistantBench | Whether a web agent can do realistic, time-consuming web errands. | Academic (M), 2024 | hal.cs.princeton.edu (S) | none found | R |

### Computer use

| # | Name (other names) | What it measures, in plain words | Made by, year | Primary source | Known problems (source) | Bears on |
|---|---|---|---|---|---|---|
| 27 | OSWorld | Whether an agent can use a real computer (desktop apps, files, browser) to do 369 tasks. | HKU XLANG Lab, 2024 | arxiv.org/abs/2404.07972 (F) | 300+ problems found and fixed in Verified (F). Epoch: many tasks simple, don't need a screen, hinge on vague instructions (S). | R, T |
| 28 | OSWorld-Verified | The same computer tasks with the broken ones fixed and run in the cloud so scores compare. | HKU XLANG Lab, 2025 | xlang.ai/blog/osworld-verified (F) | Harder follow-up "OSWorld 2.0" with ~1.6-hour tasks listed by Epoch (S). | R, T |
| 29 | Windows Agent Arena | Whether an agent can do 150+ multi-step tasks on a real Windows computer. | Microsoft, 2024 | arxiv.org/abs/2409.08264 (F) | none found | R |
| 30 | AndroidWorld | Whether an agent can do tasks on an Android phone across 20 apps. | Google (S), 2024 | arxiv.org/abs/2405.14573 (F) | none found | R |
| 31 | ScreenSpot-Pro | Whether a model can find the right button or field on busy screens of professional software. | Academic, 2025 | arxiv.org/abs/2504.07981 (F) | Tests one step (finding a spot), not a whole task (F). | E |

### Long tasks and real work

| # | Name (other names) | What it measures, in plain words | Made by, year | Primary source | Known problems (source) | Bears on |
|---|---|---|---|---|---|---|
| 32 | METR time horizon (50% time horizon, Time Horizon 1.1) | How long a task (in human working time) an AI can finish half the time; it has been doubling about every seven months. | METR, 2025 (TH1.1 Jan 2026) | arxiv.org/abs/2503.14499 (F); metr.org/blog/2026-1-29-time-horizon-1-1 (F) | Human times measured for only 5 of 31 long tasks; trend shifts with task mix; few tasks left that top models fail (TH1.1, F). | R, W, T |
| 33 | TheAgentCompany | Whether an agent can do a digital worker's jobs in a simulated software company: browse, code, message coworkers. | Carnegie Mellon, 2024 | arxiv.org/abs/2412.14161 (F) | none found | W, R |
| 34 | GDPval | Whether a model's work on real tasks from 44 jobs is as good as an industry expert's, judged by experts. | OpenAI, 2025 | arxiv.org/abs/2510.04374 (F) | Tasks are one-shot; later versions to add interactivity (S). No 2026 update found (S). | W, E |
| 35 | Remote Labor Index (RLI) | What share of real paid freelance projects an agent completes as well as the human did. | Center for AI Safety and Scale AI, 2025 | arxiv.org/abs/2510.26787 (F) | 2.5% at launch (F); later CAIS posts report up to 15.8% for newer models and say some job types were left out (S). | W, R |
| 36 | Vending-Bench (Vending-Bench 2, Vending-Bench Arena) | Whether an agent can run a simulated vending business for a long stretch without losing the plot. | Andon Labs, 2025 | arxiv.org/abs/2502.15840 (F) | All models have runs that derail (F). Epoch rated Vending-Bench 2 "Flawed": exploitable and uneven conditions (epoch.ai review, Oct 2026, F). | R, T |
| 37 | AgentBench | How well a model acts as an agent across 8 settings such as an OS shell, a database and games. | Tsinghua (M), 2023 | arxiv.org/abs/2308.03688 (F) | Early (2023); little used for frontier models now (M). | E |

### Reasoning and knowledge

| # | Name (other names) | What it measures, in plain words | Made by, year | Primary source | Known problems (source) | Bears on |
|---|---|---|---|---|---|---|
| 38 | MMLU | General knowledge, by multiple-choice questions in 57 school and professional subjects. | UC Berkeley (Hendrycks et al.), 2020 | arxiv.org/abs/2009.03300 (F) | Saturated: models score over 90% (HLE paper, F); noisy questions (MMLU-Pro paper, F). | T |
| 39 | MMLU-Pro | A harder MMLU with ten answer choices and the bad questions removed. | Univ. of Waterloo, TIGER-Lab (M), 2024 | arxiv.org/abs/2406.01574 (F) | none found | T |
| 40 | GPQA (GPQA Diamond) | Whether a model can answer PhD-level science questions that can't be googled. | NYU and others (Rein et al.), 2023 | arxiv.org/abs/2311.12022 (F) | Only 448 questions (198 in Diamond, M), so small score gaps mean little (M). | T, E |
| 41 | Humanity's Last Exam (HLE) | Whether a model can answer 2,500 very hard expert-written questions across many fields. | Center for AI Safety and Scale AI, 2025 | arxiv.org/abs/2501.14249 (F) | Made because MMLU saturated (F). Errors in some answers reported (M; no page opened). | T, E |
| 42 | FrontierMath | Whether a model can solve new, very hard research-level math problems. | Epoch AI, 2024 | arxiv.org/abs/2411.04872 (F) | Questions about funder access to problems (M; no page opened). | T |
| 43 | GSM8K | Grade-school math word problems. | OpenAI, 2021 | arxiv.org/abs/2110.14168 (F) | Widely called saturated (M; no page opened). | T |
| 44 | AIME (MathArena) | Whether a model can solve this year's high-school math competition problems, scored as soon as they are out. | MathArena: ETH Zurich (M), 2025 | arxiv.org/abs/2505.23281 (F) | Strong signs of contamination in AIME 2024 (F); fixed by scoring new contests only. | T, E |
| 45 | ARC-AGI (ARC-AGI-1, ARC-AGI-2) | Whether a model can solve new picture-grid puzzles that are easy for people and need little prior knowledge. | François Chollet, 2019; ARC Prize Foundation, ARC-AGI-2 2025 | arxiv.org/abs/2505.11831 (F, the ARC-AGI-2 paper); the 2019 original, arXiv 1911.01547, not opened (M) | ARC-AGI-2 made harder than ARC-AGI-1 (F). | T, E |
| 46 | ARC-AGI-3 | Whether an agent can work out the rules and goal of unfamiliar games by playing them. | ARC Prize Foundation, 2026 | arcprize.org/blog/arc-agi-3-launch (F) | New; humans 100%, frontier AI 0.51% at launch (F). | R, E |
| 47 | SimpleQA | Whether a model answers short factual questions correctly, or admits it doesn't know. | OpenAI, 2024 | arxiv.org/abs/2411.04368 (F) | none found | T |
| 48 | Chatbot Arena (LMArena) | Which model people prefer when they compare two anonymous answers side by side. | LMSYS, UC Berkeley, 2023 (paper 2024) | arxiv.org/abs/2403.04132 (F) | Private testing, selective disclosure and unequal data favour big labs (The Leaderboard Illusion, arXiv 2504.20879, F); style and length sway votes (S). | T, E |

### Long context

| # | Name (other names) | What it measures, in plain words | Made by, year | Primary source | Known problems (source) | Bears on |
|---|---|---|---|---|---|---|
| 49 | Needle in a haystack (NIAH) | Whether a model can find one planted fact anywhere in a very long text. | Greg Kamradt, 2023 | github.com/gkamradt/LLMTest_NeedleInAHaystack (F) | Too easy: nearly all models near perfect, yet fail harder long tasks (RULER paper, F). | T, E |
| 50 | RULER | Whether a model really uses its whole stated context length, with harder find-and-combine tasks. | NVIDIA (M), 2024 | arxiv.org/abs/2404.06654 (F) | Synthetic tasks (F). | E, T |
| 51 | LongBench v2 | Whether a model can reason over very long real documents, code and dialogue (8K to 2M words). | Tsinghua (M), 2024 | arxiv.org/abs/2412.15204 (F) | none found | E |
| 52 | OpenAI-MRCR | Whether a model can find and tell apart several similar items spread through a long conversation. | OpenAI, 2025 | crfm.stanford.edu/2025/09/29/helm-long-context.html (S) | Several versions exist; scores across developers may not compare (HELM, S). | T |
| 53 | Fiction.LiveBench | Whether a model understands a long story: who knows what, what happened when. | Fiction.live (M), 2025 | epoch.ai/benchmarks/fictionlivebench (S) | Small (36 questions, S). | E |

### Safety and security

| # | Name (other names) | What it measures, in plain words | Made by, year | Primary source | Known problems (source) | Bears on |
|---|---|---|---|---|---|---|
| 54 | AgentHarm | Whether an agent refuses harmful multi-step jobs, and whether a tricked one could still carry them out. | Gray Swan and UK AI Security Institute (M), 2024 | arxiv.org/abs/2410.09024 (F) | none found | E |
| 55 | AgentDojo | Whether an agent can be hijacked by hidden instructions planted in emails, web pages or tool results (prompt injection). | ETH Zurich, 2024 | arxiv.org/abs/2406.13352 (F) | none found | E, R |
| 56 | Cybench | Whether an agent can solve 40 professional hacking challenges (capture the flag). | Stanford (M), 2024 | arxiv.org/abs/2408.08926 (F) | none found | E |
| 57 | HarmBench | A standard way to test how easily attacks get a model to produce harmful output. | Center for AI Safety (M), 2024 | arxiv.org/abs/2402.04249 (F) | none found | E |
| 58 | SHADE-Arena | Whether an agent can secretly do a harmful side job while doing its main job without a monitor noticing. | Anthropic and others (M), 2025 | arxiv.org/abs/2506.15740 (F) | none found | R, E |

## Surveys and meta-sources worth citing

- **"Survey on Evaluation of LLM-based Agents"** (Yehudai et al., IBM Research, Hebrew University,
  Yale, arXiv 2503.16416, 2025). The most cited map of agent benchmarks by ability and domain. S.
- **"Evaluation and Benchmarking of LLM Agents: A Survey"** (Mohammadi et al., SAP Labs, arXiv
  2507.21504, 2025). S.
- **"Establishing Best Practices for Building Rigorous Agentic Benchmarks"** (the Agentic
  Benchmark Checklist, arXiv 2507.02825, NeurIPS 2025). Audit of ten agent benchmarks; seven judged
  success wrongly. The strongest single source for `q-benchmarks-trusted` and
  `q-what-counts-as-eval`. S (the abstract via search; open the paper before quoting it).
- **"AI Agents That Matter"** (Kapoor et al., Princeton, arXiv 2407.01502, 2024). Cost, overfitting,
  missing holdouts, reproducibility. F.
- **Holistic Agent Leaderboard (HAL)** (Princeton, arXiv 2510.11977, ICLR 2026). One harness, 9
  benchmarks, cost reported with accuracy; updates now paused to work on reliability. S.
- **Epoch AI Benchmarking Hub** (epoch.ai/benchmarks) and its benchmark reviews (for example the
  Vending-Bench 2 review). F.
- **"The Leaderboard Illusion"** (arXiv 2504.20879, 2025), on Chatbot Arena. F.
- **METR's developer study** (arXiv 2507.09089, 2025): a randomised trial, not a benchmark, in which
  developers were 19% slower with AI tools. The best counterweight to benchmark scores for
  `q-measure-real-work`. F.

## What changed in 2026 (for whoever writes the entries)

- OpenAI stopped reporting SWE-bench Verified (Feb 2026) and recommends SWE-bench Pro. F.
- Terminal-Bench moved past 2.0; the site now shows 4.1. F. Vals.ai archived 2.0 as saturated. S.
- τ-bench is now τ³-bench and τ-bench 2.0, in one repository, with leaderboards that don't compare
  across versions. F.
- ARC-AGI-3 launched (Mar 2026). F.
- METR's Time Horizon 1.1 (Jan 2026) added longer tasks because few tasks were left that top models
  fail. F.
- Epoch rated Vending-Bench 2 "Flawed" (Oct 2026). F.
- New in Nov 2026 but too thin to list: Deepnote's Agent Initiative Benchmark, Google and
  Artificial Analysis's Multimodal Knowledge Agents benchmark. S.

## Which to make glossary terms first

Rule used: first the names the four questions can't be answered without, then the ones whose
story (saturated, contaminated, replaced) is itself a claim the catalog makes. A name that is also
an everyday word or means something else goes in `ambiguous` and waits.

**First wave (8): each one carries a claim the questions need.**

1. **SWE-bench Verified**, as a narrower entry under the existing `c-swe-bench`. Its retirement is
   the clearest worked example for `q-benchmarks-trusted`: an audit found flawed tests and
   contamination, and a lab stopped reporting it.
2. **SWE-bench Pro.** The named replacement; pairs with the entry above.
3. **METR time horizon.** The one number most used to answer `q-agent-reliability`. It needs care:
   it is a metric over a task suite, so it could be typed `metric` rather than `benchmark`.
4. **τ-bench.** Brought in pass^k (succeeding every time, not just once), which is the reliability
   idea itself. Name it `tau-bench` with `τ-bench` as an alias, since the matcher is exact-case.
5. **GDPval.** The main "real work" benchmark for `q-measure-real-work`.
6. **Remote Labor Index.** The other side of that question: real paid projects, very low rates.
7. **OSWorld** (with OSWorld-Verified as narrower). The standard computer-use test, and its fix-up
   is a second worked example of a benchmark being repaired.
8. **Terminal-Bench.** What labs now quote for coding agents, and an example of fast saturation and
   re-versioning.

**Second wave (10).** GAIA, BrowseComp, WebArena, Humanity's Last Exam, GPQA, MMLU (as the
saturation example), Chatbot Arena (as the trust example), ARC-AGI, BFCL, AgentDojo.

**Hold back or mark ambiguous.**

- `GAIA` is also a space telescope and a goddess; `ARC` is also the AI2 Reasoning Challenge
  ("ARC-Easy", "ARC-Challenge"), a different benchmark. Use the full names `GAIA benchmark` and
  `ARC-AGI`, and put the bare words in `ambiguous`.
- `RULER` and `AIME` are ordinary words or names of other things (AIME is the contest itself).
  Keep them `ambiguous`. The MATH benchmark (Hendrycks et al., 2021) has no row here; if it is
  ever added, `MATH` must be `ambiguous` too.
- `HLE` is short and could mean other things; keep it as an alias only if notes use it.
- Names with Greek letters (τ-bench, τ²-bench) need a plain-letter alias (`tau-bench`,
  `tau2-bench`).
- Rows marked S or M in the "Made by" or "Known problems" columns should be opened before an entry
  quotes them.
