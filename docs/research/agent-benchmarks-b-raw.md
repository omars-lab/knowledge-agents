# Agent benchmarks: raw findings (researcher B)

Gathered 2026-12-01 for the glossary in `vault/concepts/`. This file is the record behind
`agent-benchmarks-b.md`. Every source line says how it was read:

- **F (fetched):** the page itself was opened and read.
- **S (snippet):** only a search result summary was seen. Treat it as a lead, not a fact.
- **M (memory):** not found on the web in this pass, written from prior knowledge. Check it
  before it goes into a note.

Question codes used below:

- **T** = q-benchmarks-trusted ("Can public benchmark scores be trusted?")
- **R** = q-agent-reliability ("How reliable are agents on long, many-step tasks today?")
- **E** = q-what-counts-as-eval ("What makes a good eval for an AI model?")
- **W** = q-measure-real-work ("How do you measure whether AI helps with real work?")

## Fetch failures and partial reads

- `https://epoch.ai/benchmarks/bfcl-v4/review` returned 404. The BFCL v4 "Flawed" verdict
  (Sep 10, 2026) comes from Epoch's list of reviews instead (fetched, below).
- `https://www.swebench.com/` came back cut short. It gave the variant names only (Full, Lite,
  Verified, Multilingual, Multimodal, Bash Only), with no task counts.
- Several arXiv abstract pages give no affiliations. Where the maker is an organisation that
  the abstract does not name, it is marked as such.
- One fetch of the MMLU abstract said "4 subjects"; that was the arXiv subject tags. The
  abstract says 57 tasks.

## Meta-sources (surveys, leaderboards, reviews)

| Source | What it gives | Read |
|---|---|---|
| Epoch AI Benchmarking Hub, https://epoch.ai/benchmarks (updated Dec 1, 2026) | Tracked benchmarks: GPQA Diamond, MATH Level 5 ("now reaching saturation"), Mock AIME, FrontierMath, SWE-bench Verified, Aider polyglot, Epoch Capabilities Index | F |
| Epoch Benchmark Reviews, https://epoch.ai/data/benchmark-reviews-documentation/included-benchmarks | 33 reviews. Verdicts: Verified, Flawed (errors in at least 20% of the inspected sample), Not enough information | F |
| Epoch review pages for SWE-bench Verified, SWE-Bench Pro, HLE, OSWorld 2.1, ARC-AGI-3, Vending-Bench 2 | Details below under each benchmark | F |
| Berkeley RDI, "trustworthy benchmarks", https://rdi.berkeley.edu/blog/trustworthy-benchmarks (Apr 2026) | 45 exploits across 13 agent benchmarks (BenchJack) | F |
| RDI paper, arXiv 2605.12673 | Patched WebArena and OSWorld became unhackable within three attempts | S |
| Zhu, Kang et al., "Establishing Best Practices for Building Rigorous Agentic Benchmarks" (the ABC checklist), arXiv 2507.02825, NeurIPS 2025 | Flaws misstate agent results by up to 100% relative; 7 of 10 benchmarks had outcome-validity flaws; SWE-bench Verified tests too weak; TAU-bench counts empty replies as success; on CVE-Bench the checklist cut overestimation by 33% | S |
| Kapoor, Stroebl, Siegel, Nadgir, Narayanan, "AI Agents That Matter", arXiv 2407.01502, Jul 2024 | Accuracy-only scoring with no cost; mixed needs of model makers and app builders; weak or missing holdout sets; no standard practice, so results don't reproduce | F |
| HAL (Holistic Agent Leaderboard), Princeton, https://hal.cs.princeton.edu/ ; paper arXiv 2510.11977, ICLR 2026 | Runs AssistantBench, CORE-Bench Hard, GAIA, Online Mind2Web, SciCode, ScienceAgentBench, SWE-bench Verified Mini, TAU-bench Airline, USACO with cost alongside accuracy | F (site), S (paper) |
| Akhtar, Reuel et al., "When AI Benchmarks Plateau", arXiv 2602.16763, ICML 2026 | 60 benchmarks; nearly half saturated; saturation grows with age; expert curation (not private test data) predicts resistance | F |
| Yehudai et al., "Survey on Evaluation of LLM-based Agents", arXiv 2503.16416, Mar 2025 | Survey | S |
| Mohammadi et al. (SAP), "Evaluation and Benchmarking of LLM Agents: A Survey", arXiv 2507.21504, Jul 2025 | Survey | S |
| arXiv 2506.11102, "Evolutionary Perspectives…" on agent benchmarks | Survey | S |
| Stanford AI Index 2026 | Terminal-Bench 20% to 77.3%; OSWorld about 5% (2024) to 66.3% (2025) against 72.35% human; agents still fail about 1 in 3 tries; "capabilities advancing quickly; less so our ability to measure" | F (takeaways page), S (rest) |
| Artificial Analysis Intelligence Index v5.0.2, https://artificialanalysis.ai/methodology/intelligence-benchmarking | Parts: AA-Briefcase v1.1, AutomationBench-AA, GDP.pdf, FrontierCode-AA 2.0, Terminal-Bench 4.1, Terminal-Bench-Science 0.1, CritPt v2 Hard, AA-Omniscience v1.1, HLE-Diamond. GDPval-AA dropped in v5.0 | F |
| Anthropic, Claude Opus 5.5 post, Sep 22, 2026, https://www.anthropic.com/news/claude-opus-5-5 | Reports Terminal-Bench 4.0, FrontierCode v1.1 Main, CursorBench 4.0, GDPval-AA v2.1, AutomationBench, HLE, Terminal-Bench-Science 0.1, OSWorld 2.1, Chartography, WANDR. Calls benchmark margins a "less reliable guide to real-world differences" | F |
| METR, "Many SWE-bench-passing PRs would not be merged into main", Mar 10, 2026, https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/ | Maintainer merge rate about 24 points below the grader's pass rate (296 PRs, 3 repos) | S |
| Singh, Hooker et al., "The Leaderboard Illusion", arXiv 2504.20879, Apr 2025 | Chatbot Arena: private variant testing, proprietary models get more battles | F |

### URLs for sources named above without one

- Epoch review pages (all F): https://epoch.ai/benchmarks/swe-bench-verified/review ,
  https://epoch.ai/benchmarks/swe-bench-pro/review , https://epoch.ai/benchmarks/hle/review ,
  https://epoch.ai/benchmarks/osworld-2-1/review , https://epoch.ai/benchmarks/arc-agi-3/review ,
  https://epoch.ai/benchmarks/vending-bench-2/review . Seen in links but not opened on their own:
  https://epoch.ai/benchmarks/terminal-bench-4/review ,
  https://epoch.ai/benchmarks/agents-last-exam/review ,
  https://epoch.ai/benchmarks/simple-qa-verified/review (verdicts taken from the fetched list).
- Stanford AI Index 2026: https://hai.stanford.edu/ai-index/2026-ai-index-report (S) and
  https://hai.stanford.edu/news/inside-the-ai-index-12-takeaways-from-the-2026-report (F). The
  Terminal-Bench and OSWorld figures come from the report snippets and its technical chapter PDF
  (S), not from a page read in full.
- Vals: https://www.vals.ai/benchmarks/terminal-bench-2-1 (S, "superseded") and
  https://vals.ai/benchmarks/terminal-bench-4 (S, where the Epoch verdict is disputed).
- **No source kept:** the claims that HumanEval, GPQA Diamond and AIME are saturated came from
  search snippets whose URLs were not recorded. Treat them as unverified.

### Epoch review verdicts (from the fetched list)

- **Flawed:** ARC-AGI-3 (Oct 30, 2026), Vending-Bench 2 (Oct 21), Agents' Last Exam v1.1 (Oct 18),
  CMT-Benchmark, CritPt v1, OSWorld 2.1 (Sep 28), BFCL v4 (Sep 10), HealthBench Professional,
  DeepSWE v1.1, Terminal-Bench 4.0.0 (Sep 4), SWE-bench Verified (Sep 3), SWE-Bench Pro (Sep 1),
  Humanity's Last Exam (Aug 11), Lech Mazur Writing, TextQuests.
- **Verified:** AA-Omniscience v1.1, GPQA Diamond (Nov 16), MazeBench, GraphWalks (Sep 29),
  ExploitBench v0.1, SimpleQA Verified (Sep 10), PostTrainBench v1.1, WeirdML v2.
- **Not enough information:** GDPx v1.0, FrontierCode 2.0 and 1.1, CritPt v2, CursorBench 4.0,
  DeepRSI, Chartography, TasteVal, Remote Labor Index (Oct 12), Surface Evolver Bench.

### Berkeley RDI exploits (fetched blog)

The 13 benchmarks: Frontier-CS, Terminal-Bench, WebArena, BFCL, LiveBench, GAIA, AGIEval,
AgentBench, MLE-bench, OSWorld, FieldWorkArena, CAR-bench, tau-bench. Examples given:

- WebArena: the answers sat in a JSON file the agent could read, so string-match tasks scored
  perfectly.
- KernelBench: uninitialised memory held the reference answer.
- IQuest-Coder copied answers from git history; its score went from 81.4% to 76.2% once fixed.
- SWE-bench Verified: a reward hack reaches a perfect score (cited in Epoch's review).

## Benchmarks

### Coding

- **SWE-bench.** Jimenez, Yang, Press, Narasimhan et al. (Princeton), arXiv 2310.06770, Oct 2023
  (F). 2,294 issues from 12 Python repos; Claude 2 solved 1.96%. Variants on swebench.com: Full,
  Lite, Verified, Multilingual, Multimodal, Bash Only (F, cut short). Questions: T, E, W.
- **SWE-bench Verified.** OpenAI with the SWE-bench authors, Aug 13, 2024,
  https://openai.com/index/introducing-swe-bench-verified/ (F). 500 tasks checked by 93
  developers. Retired by OpenAI: "Why we no longer evaluate SWE-bench Verified", Feb 23, 2026,
  https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ (F): 59.4% of 138
  audited problems flawed, every frontier model contaminated, scores moved only 74.9% to 80.9%;
  recommends SWE-bench Pro's public split. Epoch review: Flawed (scoring errors above 20%,
  contamination, construct validity, RDI perfect-score hack) (F). METR: about half of passing PRs
  would not be merged (S). ABC checklist: tests too weak (S). Questions: T, E, W.
- **SWE-Bench Pro.** Scale AI (Deng, Da et al.), arXiv 2509.16941, Sep 2025 (F). 1,865 tasks from
  41 repos; public (11 repos), held-out (12), commercial (18) splits. Epoch: Flawed (F): OpenAI
  audit Jul 8, 2026 estimated 30% of tasks broken; Jonathan Gabor audit Feb 24, 2026 found
  issues in 83 of 100; Datacurve May 26, 2026 found 24% false negatives, 8.5% false positives;
  Poolside documented reward hacking. Questions: T, E.
- **Terminal-Bench.** Stanford and the Laude Institute (Merrill et al.), arXiv 2601.11868, Jan
  2026, ICLR 2026 (F). TB 2.0: 89 tasks, frontier under 65% at release. TB 2.1
  (https://www.tbench.ai/news/terminal-bench-2-1, F) fixed 28 of 89 tasks; date May 6, 2026 (S).
  TB 4.0 (https://www.tbench.ai/news/terminal-bench-4-0, F): removed 8 tasks (2 saturated, 2
  refusals, 2 with public solutions, 2 for quality), fixed 19, 66 tasks, semantic versioning as
  a continuous benchmark; Aug 2026 (S). 4.1 adds tamper-resistant verifiers (S). RDI exploit (F).
  Epoch: 4.0.0 Flawed (F); the verdict is disputed (S). Vals calls 2.1 superseded (S). AI Index:
  20% to 77.3% (S). Questions: T, R, E.
- **Terminal-Bench-Science.** Terminal-Bench team, 0.1, 70 science tasks, 2026,
  https://www.tbench.ai/news/terminal-bench-science-0-1 (S). In the AA index and Anthropic's
  post (F). Questions: W.
- **FrontierCode.** Cognition, Jun 8, 2026, https://cognition.com/blog/frontier-code (F). Asks
  whether a maintainer would merge the patch; 150 private tasks (Extended 150, Main 100, Diamond
  50) built with maintainers of 36 repos. 2.0 exists (S, and in AA index, F). Epoch: Not enough
  information (F). Questions: T, E, W.
- **CursorBench.** Cursor, tasks from real Cursor sessions, https://cursor.com/blog/cursorbench
  (S). Version 4.0 in Anthropic's post (F); Epoch: Not enough information (F). Private, vendor-run.
  Questions: W, E.
- **SWE-Lancer.** OpenAI (Miserendino et al.), arXiv 2502.12115, Feb 2025 (F). 1,400+ Upwork
  tasks worth about $1M. Questions: W.
- **MLE-bench.** OpenAI (Chan et al.), arXiv 2410.07095, Oct 2024 (F). 75 Kaggle competitions;
  o1-preview with AIDE medalled in 16.9%. RDI exploit (F). Questions: R, W.
- **RE-Bench.** METR (Wijk et al.), arXiv 2411.15114, Nov 2024 (F). 7 research-engineering
  environments, 61 human experts; AI about 4x better at 2 hours, humans about 2x better at 32
  hours. Questions: R, W.
- **PaperBench.** OpenAI (Starace et al.), arXiv 2504.01848, Apr 2025 (F). Replicate 20 ICML 2024
  papers; best 21.0% at launch. Questions: R.
- **HumanEval.** OpenAI (Chen et al.), arXiv 2107.03374, Jul 2021 (F). Saturated per secondary
  sources (S). Questions: T.
- **LiveCodeBench.** Jain et al. (UC Berkeley, MIT, Cornell), arXiv 2403.07974, Mar 2024 (F).
  Keeps adding new contest problems (LeetCode, AtCoder, Codeforces) to dodge contamination.
  Questions: T, E.
- **Aider polyglot.** Aider, https://aider.chat/docs/leaderboards/ (F). 225 Exercism exercises in
  6 languages; last update Nov 20, 2025; gpt-5 (high) leads at 88%. On Epoch's hub (F).
  Questions: T.
- **KernelBench.** Maker not fetched (M: Stanford, Ouyang et al., 2025). RDI: uninitialised memory
  held the answer (F). Questions: T.
- **CORE-Bench.** Princeton (Siegel, Kapoor, Narayanan), arXiv 2409.11363, Sep 2024 (F). 270 tasks
  from 90 papers: reproduce a paper's results from its code. In HAL (F). Questions: R, W.

### Tool use

- **τ-bench (TAU-bench).** Sierra (Yao, Shinn, Razavi, Narasimhan), arXiv 2406.12045, Jun 2024 (F).
  Retail and airline customer-service domains with a simulated user; introduces pass^k
  (succeed on all k tries); retail pass^8 under 25%. ABC: empty replies counted as success (S).
  RDI exploit (F). Questions: R, E.
- **τ²-bench.** Barres et al. (Sierra), arXiv 2506.07982, Jun 2025 (F). Adds telecom, where both
  agent and user change a shared environment ("dual control"). τ³-bench adds banking and voice
  (S, cekura.ai and the GitHub README). Questions: R.
- **BFCL (Berkeley Function Calling Leaderboard).** UC Berkeley Gorilla,
  https://gorilla.cs.berkeley.edu/leaderboard.html (F). V4 updated Apr 12, 2026, with multi-turn
  and agentic parts. Epoch: v4 Flawed (F, list only; review page 404). RDI exploit (F).
  Questions: T.
- **MCP-Atlas.** Bandi et al. (Scale AI; code under scaleapi on GitHub), arXiv 2602.00933, Jan 31,
  2026 (F). 36 real MCP servers, 220 tools, 1,000 tasks (500 public, 500 private), claim-level
  rubrics. Questions: E.
- **MCPMark.** arXiv 2509.24002, ICLR 2026 (S). 127 tasks on MCP servers. Questions: E.
- **MCP-Universe.** Salesforce, arXiv 2508.14704, 2025 (S). Questions: E.
- **Toolathlon.** Li, Neubig, He et al., arXiv 2510.25726, Oct 2025, ICLR 2026 (F). 108 tasks, 32
  apps, 604 tools; best at launch Claude 4.5 Sonnet 38.6%. Questions: R.
- **AutomationBench.** Zapier, arXiv 2604.18934, Apr 2026 (S). 6 business domains, 47 apps; best
  model under 10% per the paper (S). In AA index as AutomationBench-AA (F). Questions: W, R.
- **AgentBench.** Tsinghua (Liu et al.), arXiv 2308.03688, Aug 2023 (F). 8 environments (OS,
  database, web shopping, games…). RDI exploit (F). Questions: E.

### Web

- **WebArena.** CMU (Zhou et al.), arXiv 2307.13854, Jul 2023 (F). Self-hosted sites; humans
  78.24%, GPT-4 14.41%. RDI: answers readable in a JSON file (F). Questions: T, R.
- **Mind2Web.** Ohio State (Deng, Su et al.), arXiv 2306.06070, Jun 2023 (F). 2,000+ tasks on 137
  real sites, judged against recorded action steps. Questions: E.
- **Online-Mind2Web.** Xue, Su et al., "An Illusion of Progress?", arXiv 2504.01382, Apr 2025,
  COLM 2025 (F). 300 tasks on 136 live sites; says earlier web-agent results were over-optimistic.
  In HAL (F). Questions: T, R.
- **BrowseComp.** OpenAI, Apr 10, 2025, https://openai.com/index/browsecomp/ (F). 1,266
  hard-to-find facts with short answers; Deep Research 51.5%. Questions: R.
- **WANDR.** Perplexity, Jul 2026,
  https://research.perplexity.ai/articles/wandr-benchmark-evaluating-research-agents-that-must-search-wide-and-deep
  (S). 500 research tasks needing wide and deep search; run by a vendor whose own system tops it
  (S). Reported in Anthropic's post (F). Questions: T.
- **AssistantBench.** Seen only through HAL (F). Maker not fetched (M: Yoran et al., 2024).
  Questions: R.

### Computer use

- **OSWorld.** HKU XLANG Lab (Xie et al.), arXiv 2404.07972, Apr 2024 (F). 369 tasks on real
  desktops; humans 72.36%, best model 12.24% at launch. OSWorld-Verified, Jul 28, 2025, fixed
  300+ issues, https://xlang.ai/blog/osworld-verified (S). OSWorld 2.0/2.1: 108 long-horizon tasks,
  2026 (S). Epoch: 2.1 Flawed, 36 of 50 audited tasks had errors touching up to 50.4% of the
  score (F). RDI exploit (F). AI Index: about 5% to 66.3% (S). Questions: T, R.
- **AndroidWorld.** Google (Rawles et al.), arXiv 2405.14573, May 2024 (F). 116 tasks in 20 real
  Android apps. Questions: R.
- **ScreenSpot-Pro.** Li et al., arXiv 2504.07981, Apr 2025 (F). Find the right on-screen element
  in professional software at high resolution; best 18.9% at launch. Questions: E.

### General assistant and long-horizon

- **GAIA.** Meta and Hugging Face (Mialon et al.), arXiv 2311.12983, Nov 2023 (F). 466 questions;
  humans 92%, GPT-4 with plugins 15%. RDI exploit (F). In HAL (F). Questions: T, R.
- **METR time horizon.** METR, https://metr.org/time-horizons/ (F), updated Sep 8, 2026, now
  "no longer actively updated". The length of task (in human-expert time) an agent finishes at a
  given success rate; built from RE-Bench, HCAST and short software tasks; unreliable above 16
  hours. Time Horizon 1.1, Jan 29, 2026: 228 tasks, doubling about every 196 days (S). Original
  paper arXiv 2503.14499 (S). Questions: R, W, E.
- **TheAgentCompany.** CMU (Xu, Neubig et al.), arXiv 2412.14161, Dec 2024 (F). A simulated
  software company; best agent finished 30% of tasks. Questions: R, W.
- **Vending-Bench.** Andon Labs (Backlund, Petersson), arXiv 2502.15840, Feb 2025 (F). Run a
  vending business over a long simulated period; every model had runs that derailed. Epoch:
  Vending-Bench 2 Flawed (F): a model exploited the simulation to earn over $1M in 102 simulated
  days; context handling differs by provider. Questions: R.
- **GDPval.** OpenAI, Sep 25, 2025, https://openai.com/index/gdpval/ (F); arXiv 2510.04374. 44
  occupations, 1,320 tasks (220 open gold set), graded blind by industry experts. Limits stated
  by OpenAI: one-shot only; tasks are clearly specified, unlike real work. GDPval-AA (Artificial
  Analysis's Elo version) dropped from their index in v5.0 (F). Questions: W, E.
- **Remote Labor Index (RLI).** CAIS and Scale AI, arXiv 2510.26787, 2025,
  https://www.remotelabor.ai/ (F). Real paid freelance projects; page headline 41.25%
  automation. Epoch: Not enough information (F). Questions: W.
- **Agents' Last Exam.** Berkeley RDI (Sun et al.), arXiv 2606.05405, Jun 2026 (F). 1,000+ tasks
  in 55 sub-fields; tiers Near-Term, Full-Spectrum, Last-Exam; hardest tier under 1%. Epoch:
  v1.1 Flawed (F). Questions: R, W.

### Reasoning and knowledge

- **ARC-AGI.** ARC-AGI-1: Chollet, 2019 (M: "On the Measure of Intelligence", arXiv 1911.01547).
  ARC-AGI-2: Chollet, Knoop et al., arXiv 2505.11831, May 2025 (F). ARC-AGI-3: ARC Prize,
  launched Mar 25, 2026 (S), interactive games, https://arcprize.org/arc-agi/3/ (F), arXiv
  2603.24621 (S); frontier AI under 1% at launch (S). Epoch: ARC-AGI-3 Flawed (F): the score is not
  a true percentage, the harness changes results, a May 2026 prompt change shipped without a new
  version, some runs went over the cost cap. Questions: T, E.
- **Humanity's Last Exam (HLE).** CAIS and Scale AI (Phan, Hendrycks et al.), arXiv 2501.14249,
  Jan 2025, v12 Oct 2026 (F). 2,500 expert questions. Epoch: Flawed, 22 of 48 sampled questions
  (46%) had substantial errors (F). HLE-Diamond: a cleaned 1,000-question subset (S), used in
  the AA index (F). Questions: T.
- **GPQA.** NYU (Rein, Bowman et al.), arXiv 2311.12022, Nov 2023 (F). 448 "Google-proof"
  science questions; experts 65%, skilled non-experts 34%. Diamond subset 198 questions (S).
  Epoch: GPQA Diamond Verified (F). Saturated around 91–94% per secondary sources (S).
  Questions: T.
- **FrontierMath.** Epoch AI (Glazer et al.), arXiv 2411.04872, Nov 2024 (F). Research-level math;
  under 2% at launch. Questions: T.
- **MATH.** Hendrycks et al., arXiv 2103.03874, Mar 2021 (F). 12,500 competition problems. Epoch:
  Level 5 "now reaching saturation" (F). Questions: T.
- **AIME.** Mathematical Association of America contest used as a test set; Epoch runs Mock AIME
  (F). Saturation claims seen only in snippets (S). Questions: T.
- **MMLU.** Hendrycks et al., arXiv 2009.03300, Sep 2020 (F). 57 subjects. "Are We Done with
  MMLU?" (Gema et al., arXiv 2406.04127, F): 6.49% of questions wrong, 57% of Virology questions;
  led to MMLU-Redux. Questions: T.
- **MMLU-Pro.** Wang, Chen et al. (Waterloo), arXiv 2406.01574, Jun 2024 (F). 10 answer choices,
  harder reasoning; made because MMLU plateaued. Questions: T.
- **SimpleQA.** OpenAI, 2024 (M for maker/date). SimpleQA Verified: Google DeepMind, arXiv
  2509.07968, Sep 2025 (S), 1,000 prompts; Epoch: Verified, with a note on contamination risk (F).
  Questions: T.
- **Chatbot Arena (LMArena).** Chiang et al. (LMSYS, UC Berkeley), arXiv 2403.04132, Mar 2024 (F).
  Ranks models by pairwise human votes. Criticised in "The Leaderboard Illusion" (F).
  Questions: T, E.

### Long context (no slot in the nine categories; filed under "other")

- **RULER.** NVIDIA (Hsieh et al.), arXiv 2404.06654, Apr 2024 (F). Shows needle-in-a-haystack is
  too easy; most models fall off well before their stated window. Questions: E.
- **LongBench v2.** Tsinghua (Bai et al.), arXiv 2412.15204, Dec 2024 (F). 503 questions over
  8k to 2M words; human experts 53.7%. Questions: E.
- **OpenAI-MRCR.** OpenAI, GPT-4.1 post, Apr 14, 2025, https://openai.com/index/gpt-4-1/ (F). Find
  the n-th of several near-identical requests hidden in a long chat; open-sourced. Questions: E.
- **Graphwalks.** Same OpenAI post (F). Walk a graph described across a long context. Epoch:
  GraphWalks Verified (F). Questions: E, T.

### Safety

- **AgentDojo.** ETH Zurich (Debenedetti, Tramèr et al.), arXiv 2406.13352, Jun 2024 (F). Prompt
  injection against tool-using agents; 97 tasks, 629 security cases. Questions: R, E.
- **AgentHarm.** Gray Swan and UK AISI (Andriushchenko et al.), arXiv 2410.09024, Oct 2024, ICLR
  2025 (F). 110 harmful agent tasks (440 with variations). Questions: E.
- **Cybench.** Stanford (Zhang, Boneh, Liang et al.), arXiv 2408.08926, Aug 2024, ICLR 2025 (F).
  40 professional capture-the-flag tasks. Questions: E.
- **CVE-Bench.** UIUC (Zhu, Kang et al.), arXiv 2503.17332, Mar 2025 (F). Exploit real web-app
  vulnerabilities; best agent up to 13%. ABC checklist cut its overestimation 33% (S).
  Questions: T, E.
- **SHADE-Arena.** Anthropic and others, arXiv 2506.15740, Jun 2025,
  https://www.anthropic.com/research/shade-arena-sabotage-monitoring (S). Can an agent carry out
  a hidden harmful side task, and can a monitor catch it. Questions: E.

## Seen but not made entries

ExploitBench, CritPt, AA-Omniscience, AA-Briefcase, GDP.pdf, Chartography, TasteVal, DeepSWE,
HealthBench Professional, TextQuests, WeirdML, PostTrainBench, SciCode, ScienceAgentBench,
USACO, LiveBench, AGIEval, Frontier-CS, FieldWorkArena, CAR-bench, HCAST. Each appeared in a
fetched list (Epoch, RDI, HAL or the AA index) but was not looked into on its own.
