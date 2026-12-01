# Agent benchmarks: raw findings (researcher A)

Gathered 2026-12-01 with WebSearch and WebFetch. Every source carries one of three marks:

- **fetched**: the page was opened this session with WebFetch, and the notes come from it.
- **snippet**: seen only as a search result or a search tool's summary. Not opened.
- **memory**: known from before this session and not seen this session. Used only where noted.

Search summaries quoted third-party sites of mixed quality (aggregators, blogs). Anything that
rests only on those is marked **snippet, low-quality source** and should be re-checked before it
is printed.

Question ids used below: `q-benchmarks-trusted` (can public scores be trusted),
`q-agent-reliability` (how reliable are agents on long, many-step tasks),
`q-what-counts-as-eval` (what makes a good eval), `q-measure-real-work` (does AI help with real
work).

## Meta-sources (surveys, checklists, aggregators)

- Yehudai et al., "Survey on Evaluation of LLM-based Agents", arXiv 2503.16416, March 2025 (IBM
  Research, Hebrew University, Yale). Sorts benchmarks into core agent abilities, application
  areas, generalist agents and evaluation frameworks. https://arxiv.org/abs/2503.16416 — snippet.
- Mohammadi et al., "Evaluation and Benchmarking of LLM Agents: A Survey", arXiv 2507.21504, July
  2025 (SAP Labs). Two-axis taxonomy: what to evaluate, how. https://arxiv.org/abs/2507.21504 —
  snippet.
- "Evolutionary Perspectives on the Evaluation of LLM-Based AI Agents: A Comprehensive Survey",
  arXiv 2506.11102. https://arxiv.org/html/2506.11102v1 — snippet.
- Zhu et al., "Establishing Best Practices for Building Rigorous Agentic Benchmarks" (the Agentic
  Benchmark Checklist, ABC), arXiv 2507.02825, NeurIPS 2025 Datasets and Benchmarks. Audited ten
  agent benchmarks; seven had flaws in how success is judged; flaws can over- or under-state
  performance by up to 100% relative. Examples named: SWE-bench Verified has too few tests;
  TAU-bench counted empty responses as success. https://arxiv.org/abs/2507.02825 — snippet.
- Holistic Agent Leaderboard (HAL), Princeton, arXiv 2510.11977, ICLR 2026. 21,730 agent runs over
  9 models and 9 benchmarks (~$40,000). Benchmarks named in snippets: SWE-bench Verified Mini,
  CORE-Bench Hard, USACO, SciCode, ScienceAgentBench, AssistantBench, GAIA, Online Mind2Web,
  TAU-bench Airline. Home page says new-model updates are paused while the team works on
  measuring reliability. https://hal.cs.princeton.edu/ and https://arxiv.org/abs/2510.11977 —
  snippet.
- "Defining AI Agents: A Compendium of Criteria, Metrics, and Benchmarks", arXiv 2609.11018 —
  snippet (title only; not opened).
- "Efficient Benchmarking of AI Agents", arXiv 2603.23749 — snippet (title only).

## Late-2026 status checks (searches run this session)

- OpenAI, "Why we no longer evaluate SWE-bench Verified", 23 February 2026.
  https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ — **fetched**. Two
  reasons: tests reject correct solutions, and contamination (models trained on the problems and
  fixes). Audited 138 problems (27.6% of the set, ones models often failed); at least 59.4% had
  flawed tests or descriptions (35.5% narrow tests, 18.8% wide tests, 5.1% other). Recommends
  reporting SWE-bench Pro instead.
- A claim that OpenAI later "retracted" SWE-bench Pro after finding 30% of tasks broken
  (alphasignal.ai) and that Scale cut the public set from 731 to 642 tasks — snippet, low-quality
  source, not confirmed by any primary page. Do not print without checking.
- Terminal-Bench: Vals.ai archived its Terminal-Bench 2.0 board, saying performance has saturated
  and it no longer runs new models (https://www.vals.ai/benchmarks/terminal-bench-2) — snippet.
  Snorkel lists a Terminal-Bench 2.1 that fixes 28 of the 89 tasks
  (https://snorkel.ai/leaderboard/terminal-bench-2-1/) — snippet. A "Terminal-Bench 4.1" from a
  secondary site — snippet, low-quality source, unconfirmed.
- OSWorld: XLANG Lab released OSWorld-Verified in July 2025, fixing 300+ issues
  (https://xlang.ai/blog/osworld-verified) — snippet. Epoch AI argues many OSWorld tasks are simple,
  don't need a GUI, and hinge on reading vague instructions; ~15% need only a terminal
  (https://epoch.ai/publications/what-does-osworld-tell-us-about-ais-ability-to-use-computers) —
  snippet. An "OSWorld 2.0" with 108 long tasks (median ~1.6 h for a skilled human) listed on Epoch
  (https://epoch.ai/benchmarks/osworld-2) — snippet.
- ARC-AGI-3 launched 25 March 2026: hundreds of interactive game-like environments with no stated
  rules; humans solve all, frontier models scored under 1% at launch
  (https://arcprize.org/blog/arc-agi-3-launch, arXiv 2603.24621) — snippet.
- METR Time Horizon 1.1, 29 January 2026: task suite grew from 170 to 228 tasks; long (8h+) tasks
  from 14 to 31; human times measured for only 5 of the 31 long ones
  (https://metr.org/blog/2026-1-29-time-horizon-1-1) — snippet. METR "MirrorCode" (April 2026)
  — snippet.
- τ-bench family: the sierra-research/tau2-bench repository now calls itself τ³-bench (adds banking
  and voice) — snippet (https://raw.githubusercontent.com/sierra-research/tau2-bench/main/README.md).
- GDPval: launched September 2025; 1,320 tasks, 44 occupations, 9 sectors; 220-task gold subset
  open; ICLR 2026. No 2026 version found (https://openai.com/index/gdpval-v0,
  arXiv 2510.04374) — snippet.
- New in November 2026 (all snippet): Deepnote "Agent Initiative Benchmark" (when an agent should
  speak up or stay quiet; low-quality sources); Google + Artificial Analysis "Multimodal Knowledge
  Agents" benchmark (https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/);
  LiveBench 2.0. Too new and thinly sourced for the table.

## Primary pages, by benchmark

### Coding

- SWE-bench. Jimenez, Yang, Wettig, ... Narasimhan. arXiv 2310.06770, 10 Oct 2023 (ICLR 2024).
  2,294 problems from real GitHub issues in 12 Python projects; the model edits the codebase to
  resolve the issue. https://arxiv.org/abs/2310.06770 — **fetched**.
- SWE-bench Pro. Deng, Da, Pan, ... Kenstler (22 authors; Scale AI per OpenAI's post and search
  snippets). arXiv 2509.16941, 21 Sep 2025. 1,865 problems from 41 repositories; long tasks that may
  take a professional hours to days; held-out (12 repos) and commercial (18 private repos) sets not
  public, "contamination-resistant". https://arxiv.org/abs/2509.16941 — **fetched**.
- Terminal-Bench 2.0. Merrill, Shaw, Carlini, ... Schmidt (85 authors; Stanford and Laude
  Institute per memory). arXiv 2601.11868, 17 Jan 2026, ICLR 2026. 89 tasks in terminal
  environments, each with a human-written solution and tests; frontier agents under 65% at
  writing. https://arxiv.org/abs/2601.11868 — **fetched**.
- SWE-Lancer. Miserendino, Wang, Patwardhan, Heidecke (OpenAI). arXiv 2502.12115, 17 Feb 2025.
  Over 1,400 Upwork freelance tasks worth about $1 million total; includes coding tasks and
  manager-style choices between proposals. https://arxiv.org/abs/2502.12115 — **fetched**.
- LiveCodeBench. Jain, Han, Gu, ... Stoica. arXiv 2403.07974, 12 Mar 2024. Keeps adding new contest
  problems (LeetCode, AtCoder, Codeforces) so models can be scored on problems published after
  their training; also covers self-repair, running code, predicting test output.
  https://arxiv.org/abs/2403.07974 — **fetched**.
- HumanEval. Chen, Tworek, Jun, ... (OpenAI). arXiv 2107.03374, 7 Jul 2021. 164 hand-written Python
  problems: write a function from its docstring, checked by unit tests (164 from memory).
  https://arxiv.org/abs/2107.03374 — **fetched**.
- MLE-bench. Chan, Chowdhury, Jaffe, ... (OpenAI). arXiv 2410.07095, 9 Oct 2024. 75 Kaggle
  machine-learning competitions. https://arxiv.org/abs/2410.07095 — **fetched**.
- RE-Bench. Wijk, Lin, Becker, ... (METR). arXiv 2411.15114, 22 Nov 2024. 7 open-ended ML research
  engineering environments; 71 eight-hour attempts by 61 human experts as the baseline.
  https://arxiv.org/abs/2411.15114 — **fetched**.
- SWE-bench Verified. OpenAI with the SWE-bench authors, "Introducing SWE-bench Verified", 13 Aug
  2024 (updated 24 Feb 2025). 500 tasks screened by 93 Python developers; made because some
  original tasks had too-narrow tests, vague issue text or broken environments. Says it supersedes
  the original and Lite test sets. https://openai.com/index/introducing-swe-bench-verified/ —
  **fetched**.
- SWE-Bench+ (a critique of SWE-bench). Aleithan, Xue, Mohajer, ... arXiv 2410.06992, 9 Oct 2024.
  32.67% of successful patches "cheated" because the fix was in the issue text or comments; 31.08%
  of passing patches were suspect because tests were too weak; SWE-Agent+GPT-4 fell from 12.47% to
  3.97% after filtering. https://arxiv.org/abs/2410.06992 — **fetched**.
- Aider polyglot. Paul Gauthier (aider). 225 Exercism exercises in C++, Go, Java, JavaScript,
  Python, Rust. Leaderboard last updated 20 Nov 2025. https://aider.chat/docs/leaderboards/ —
  **fetched**.
- PaperBench. Starace, Jaffe, Sherburn, ... (OpenAI). arXiv 2504.01848, 2 Apr 2025. Reproduce 20
  ICML 2024 papers from scratch; 8,316 gradable sub-tasks; best agent 21.0%, below the human
  baseline. https://arxiv.org/abs/2504.01848 — **fetched**.
- CORE-Bench. Siegel, Kapoor, Nadgir, ... (Princeton). arXiv 2409.11363, 17 Sep 2024. 270 tasks from
  90 papers: rerun a study's code and data and report its results. https://arxiv.org/abs/2409.11363
  — **fetched**.
- Terminal-Bench, current site. "Hosted by Stanford / Harbor / Laude Institute"; the leaderboard
  now shows "Terminal-Bench 4.1" with model release dates into Nov 2026. https://www.tbench.ai/ —
  **fetched**. (So 2.0, then 2.1, ... then 4.1; the versions between were not checked.)

### Tool use

- τ-bench (tau-bench). Yao, Shinn, Razavi, Narasimhan (Sierra). arXiv 2406.12045, 17 Jun 2024. A
  simulated user talks to an agent that must use a domain's tools and follow its policy (retail,
  airline); success = the database ends in the right state. gpt-4o under 50%; pass^8 (succeeding on
  all 8 tries) under 25% in retail. https://arxiv.org/abs/2406.12045 — **fetched**.
- τ²-bench. Barres, Dong, Ray, ... Narasimhan. arXiv 2506.07982, 9 Jun 2025. Adds a telecom domain
  where the user must also act on a shared device ("dual control"); large drops when the agent has
  to guide the user. https://arxiv.org/abs/2506.07982 — **fetched**.
- τ³-bench / τ-bench 2.0 (same repository). Domains: airline, retail, telecom, banking_knowledge,
  intake. τ³-bench v1.0 added full-duplex voice, banking and "75+ task fixes"; v1.0.1 (2026-07-15)
  fixed banking grading and says earlier banking results are not comparable; τ-bench 2.0 adds
  τ-i18n (multilingual) and its scores are not comparable with 1.x.
  https://raw.githubusercontent.com/sierra-research/tau2-bench/main/README.md — **fetched**.
- Berkeley Function Calling Leaderboard (BFCL). UC Berkeley (Gorilla project). V1 scored calls by
  syntax tree; V2 enterprise and community functions; V3 multi-turn; V4 "holistic agentic
  evaluation". Last updated 2026-04-12. https://gorilla.cs.berkeley.edu/leaderboard.html —
  **fetched**.
- AppWorld. Trivedi, Khot, Hartmann, ... Balasubramanian (Stony Brook and Allen AI per memory). arXiv
  2407.18901, 26 Jul 2024. 750 tasks across 9 simulated apps and 457 APIs; checks the end state and
  "collateral damage". https://arxiv.org/abs/2407.18901 — **fetched**.
- MCP-Atlas. Bandi, Dumitru, Hertzberg, ... (Scale AI per memory; not shown on page). arXiv
  2602.00933, 31 Jan 2026. 1,000 expert-written tasks on 36 real MCP servers with 220 tools; 500
  public, 500 held back. https://arxiv.org/abs/2602.00933 — **fetched**.
- MCPMark. arXiv 2509.24002, ICLR 2026. 127 tasks in Notion, GitHub, Filesystem, PostgreSQL,
  Playwright; ~17 tool calls per task. https://arxiv.org/abs/2509.24002 — snippet.
- MCP-Universe. NeurIPS 2025 workshop; 6 domains, 11 MCP servers (Salesforce per memory).
  https://nips.cc/virtual/2025/124527 — snippet.
- Toolathlon (Tool Decathlon). Li, Zhao, Zhao, ... (GitHub org hkust-nlp, snippet). arXiv
  2510.25726, 29 Oct 2025, ICLR 2026. 32 apps, 604 tools, 108 tasks of ~20 turns; checked by
  scripts; best 38.6% (Claude 4.5 Sonnet). https://arxiv.org/abs/2510.25726 — **fetched**.

### Web

- WebArena. Zhou, Xu, Zhu, ... Neubig (CMU). arXiv 2307.13854, 25 Jul 2023. Self-hosted copies of
  shopping, forum, code-hosting and map sites; best GPT-4 agent 14.41% vs humans 78.24%.
  https://arxiv.org/abs/2307.13854 — **fetched**.
- Mind2Web. Deng, Gu, Zheng, ... Su (Ohio State). arXiv 2306.06070, 9 Jun 2023. 2,000+ tasks from
  137 real websites in 31 domains with recorded human action sequences.
  https://arxiv.org/abs/2306.06070 — **fetched**.
- Online-Mind2Web ("An Illusion of Progress?"). Xue, Qi, Shi, ... arXiv 2504.01382, 2 Apr 2025. 300
  tasks on 136 live websites; finds "over-optimism in previously reported results".
  https://arxiv.org/abs/2504.01382 — **fetched**.
- WebVoyager. He, Yao, Ma, ... arXiv 2401.13919, 25 Jan 2024. Tasks on 15 popular live websites,
  judged automatically by GPT-4V (85.3% agreement with people). https://arxiv.org/abs/2401.13919 —
  **fetched**.
- GAIA. Mialon, Fourrier, Swift, ... Scialom (Meta and Hugging Face per memory). arXiv 2311.12983,
  21 Nov 2023. 466 real-world questions needing reasoning, browsing, tools and files; answers to 300
  withheld; humans 92% vs GPT-4 with plugins 15%. https://arxiv.org/abs/2311.12983 — **fetched**.
- BrowseComp. Wei, Sun, Papay, ... Glaese (OpenAI). arXiv 2504.12516, 16 Apr 2025. 1,266 questions
  whose answers are hard to find and need persistent browsing. https://arxiv.org/abs/2504.12516 —
  **fetched**.
- AssistantBench: named among HAL's web benchmarks — snippet only (https://hal.cs.princeton.edu/).

### Computer use

- OSWorld. Xie, Zhang, Chen, ... Yu (HKU / XLANG Lab). arXiv 2404.07972, 11 Apr 2024. 369 tasks in
  real desktop and web apps; humans 72.36% vs best model 12.24%. https://arxiv.org/abs/2404.07972 —
  **fetched**.
- OSWorld-Verified. XLANG Lab blog, 28 Jul 2025. 300+ reported problems fixed; moved to AWS (runs
  in minutes, up to 50 at once). Reasons: sites changed layout or added CAPTCHAs, timing-dependent
  tasks, ambiguous instructions with valid answers the checker missed, setups drifting so scores
  were not comparable. https://xlang.ai/blog/osworld-verified — **fetched**.
- Windows Agent Arena. Bonatti, Zhao, Bonacci, ... (Microsoft). arXiv 2409.08264, 12 Sep 2024. 150+
  Windows tasks; Navi agent 19.5% vs unassisted human 74.5%. https://arxiv.org/abs/2409.08264 —
  **fetched**.
- AndroidWorld. Rawles, Clinckemaillie, Chang, ... (google-research repository). arXiv 2405.14573,
  23 May 2024. 116 tasks in 20 Android apps, checked from the device's own state; best agent
  30.6%. https://arxiv.org/abs/2405.14573 — **fetched**.
- ScreenSpot-Pro. Li, Meng, Lin, ... arXiv 2504.07981, 4 Apr 2025. Find the right button or field on
  high-resolution screens of 23 professional apps; best existing model 18.9%.
  https://arxiv.org/abs/2504.07981 — **fetched**.

### Long tasks and real work

- METR time horizon. Kwa, West, Becker, ... Chan (METR). arXiv 2503.14499, 18 Mar 2025. "The time
  humans typically take to complete tasks that AI models can complete with 50% success rate";
  Claude 3.7 Sonnet ~50 minutes; doubling about every seven months since 2019.
  https://arxiv.org/abs/2503.14499 — **fetched**.
- METR Time Horizon 1.1, 29 Jan 2026: 170 to 228 tasks (73 added, 15 removed, 53 updated); 8h+ tasks
  14 to 31, human times measured for only 5 of them; doubling 196.5 days over the whole span, 89
  days since 2024; "relatively few tasks that the latest generation of models cannot perform", so
  METR is adding longer tasks to avoid saturation.
  https://metr.org/blog/2026-1-29-time-horizon-1-1 — **fetched**.
- METR developer study (not a benchmark; a randomised trial). Becker, Rush, Barnes, ... arXiv
  2507.09089, 12 Jul 2025. Experienced open-source developers took 19% longer with AI tools allowed.
  https://arxiv.org/abs/2507.09089 — **fetched**.
- TheAgentCompany. Xu, Song, Li, ... Neubig (CMU). arXiv 2412.14161, 18 Dec 2024. A simulated
  software company: browse, code, run programs, message coworkers; best agent finished 30% of tasks
  on its own. https://arxiv.org/abs/2412.14161 — **fetched**.
- GDPval. Patwardhan, Dias, Proehl, ... (OpenAI). arXiv 2510.04374, 5 Oct 2025. Work tasks from 44
  occupations in the 9 sectors that add most to US GDP; 220-task gold subset open; "best frontier
  models are approaching industry experts in deliverable quality". https://arxiv.org/abs/2510.04374
  — **fetched**. Total of 1,320 tasks and the note that later versions will add interactivity —
  snippet (https://openai.com/index/gdpval-v0).
- Remote Labor Index (RLI). Mazeika, Gatti, Menghini, ... (Center for AI Safety and Scale AI, per
  snippet). arXiv 2510.26787, 30 Oct 2025. Real paid freelance projects; best agent automated 2.5%.
  https://arxiv.org/abs/2510.26787 — **fetched**. 240 projects from Upwork; later CAIS posts report
  higher rates for newer models (top 15.8%), and some kinds of work were left out on purpose
  (https://safe.ai/blog/significant-increase-in-digital-labor-automation) — snippet.
- Vending-Bench. Backlund, Petersson (Andon Labs). arXiv 2502.15840, 20 Feb 2025. Run a simulated
  vending business over a long stretch; "all models have runs that derail", including "meltdown"
  loops. https://arxiv.org/abs/2502.15840 — **fetched**.
- Vending-Bench 2. Epoch AI review, 21 Oct 2026, verdict "Flawed": "numerous flaws in the simulated
  environment that agents can exploit" and providers "not evaluated under the same conditions".
  https://epoch.ai/benchmarks/vending-bench-2/review — **fetched**.
- AgentBench. Liu, Yu, Zhang, ... (Tsinghua per memory). arXiv 2308.03688, 7 Aug 2023. LLMs acting as
  agents in 8 environments. https://arxiv.org/abs/2308.03688 — **fetched**.

### Reasoning and knowledge

- MMLU. Hendrycks, Burns, Basart, ... arXiv 2009.03300, 7 Sep 2020. Multiple-choice questions in 57
  subjects. https://arxiv.org/abs/2009.03300 — **fetched**. Saturation: the HLE paper says
  "LLMs now achieve over 90% accuracy on popular benchmarks like MMLU" — **fetched** (2501.14249).
- MMLU-Pro. Wang, Ma, Zhang, ... (TIGER-Lab per memory). arXiv 2406.01574, 3 Jun 2024. Ten answer
  choices instead of four, harder reasoning questions, noisy ones removed, because MMLU scores
  "have begun to plateau". https://arxiv.org/abs/2406.01574 — **fetched**.
- GPQA (GPQA Diamond is its hardest subset; 198 questions per memory). Rein, Hou, Stickland, ...
  (NYU per memory). arXiv 2311.12022, 20 Nov 2023. 448 graduate-level biology, physics, chemistry
  questions; experts 65%, skilled non-experts with web access 34%. https://arxiv.org/abs/2311.12022
  — **fetched**.
- Humanity's Last Exam (HLE). Phan, Gatti, Han, ... (Center for AI Safety and Scale AI per memory).
  arXiv 2501.14249, 24 Jan 2025. 2,500 expert-written questions across dozens of subjects that
  can't be quickly looked up. https://arxiv.org/abs/2501.14249 — **fetched**.
- FrontierMath. Glazer, Erdil, Besiroglu, ... (Epoch AI per memory). arXiv 2411.04872, 7 Nov 2024.
  Hundreds of new, very hard math problems; models solved under 2% at release.
  https://arxiv.org/abs/2411.04872 — **fetched**.
- GSM8K. Cobbe, Kosaraju, Bavarian, ... (OpenAI). arXiv 2110.14168, 27 Oct 2021. 8.5K grade-school
  math word problems. https://arxiv.org/abs/2110.14168 — **fetched**. Saturation: no source opened
  this session (memory only).
- MathArena / AIME. Balunović, Dekoninck, Petrov, ... (ETH Zurich per memory). arXiv 2505.23281, 29
  May 2025. Scores models on new competition problems as soon as they are released; found "strong
  signs of contamination in AIME 2024". https://arxiv.org/abs/2505.23281 — **fetched**.
- ARC-AGI-2. Chollet, Knoop, Kamradt, Landers, Pinkard (ARC Prize Foundation). arXiv 2505.11831, 17
  May 2025. Puzzle grids that need little prior knowledge, harder than ARC-AGI-1 (2019), with human
  test results. https://arxiv.org/abs/2505.11831 — **fetched**.
- ARC-AGI-3. ARC Prize, 25 Mar 2026. First interactive one: game-like environments with no
  instructions or goals; humans 100%, frontier AI 0.51% at launch.
  https://arcprize.org/blog/arc-agi-3-launch — **fetched**.
- SimpleQA. Wei, Karina, Chung, ... (OpenAI). arXiv 2411.04368, 7 Nov 2024. Short fact-seeking
  questions graded correct, incorrect or not attempted. https://arxiv.org/abs/2411.04368 —
  **fetched**.
- Chatbot Arena / LMArena. Chiang, Zheng, Sheng, ... (LMSYS, UC Berkeley). arXiv 2403.04132, 7 Mar
  2024. People vote between two anonymous answers; 240K+ votes then.
  https://arxiv.org/abs/2403.04132 — **fetched**. Criticism: "The Leaderboard Illusion", Singh,
  Nan, Wang, ... (Cohere and others), arXiv 2504.20879, 29 Apr 2025: undisclosed private testing
  (27 Meta variants before Llama 4), selective disclosure, unequal data access (Google ~19.2%,
  OpenAI ~20.4%, 83 open models ~29.7%). https://arxiv.org/abs/2504.20879 — **fetched**. Style
  control added Aug 2024 (https://lmsys.org/blog/2024-08-28-style-control) — snippet.

### Long context

- Needle in a haystack. Greg Kamradt, 2023. Plant one fact in a long text and ask for it, varying
  length and depth. https://github.com/gkamradt/LLMTest_NeedleInAHaystack — **fetched**.
- RULER. Hsieh, Sun, Kriman, ... (NVIDIA per memory). arXiv 2404.06654, 9 Apr 2024. Synthetic tasks
  beyond needle-finding (several needles, tracing, aggregating); nearly all 17 models were near
  perfect on the plain needle test, but only about half held up at 32K tokens though all claimed
  32K or more. https://arxiv.org/abs/2404.06654 — **fetched**.
- LongBench v2. Bai, Tu, Zhang, ... (Tsinghua per memory). arXiv 2412.15204, 19 Dec 2024. 503 hard
  multiple-choice questions over 8K to 2M words of context; human experts 53.7% in 15 minutes.
  https://arxiv.org/abs/2412.15204 — **fetched**.
- OpenAI-MRCR. OpenAI's open version of multi-round co-reference: find several matching items spread
  through a long conversation. HELM Long Context warns that several versions of NIAH and MRCR exist
  and scores from different developers may not be comparable.
  https://crfm.stanford.edu/2025/09/29/helm-long-context.html — snippet.
- Fiction.LiveBench. Long-story comprehension questions (characters, chronology, implied facts);
  hosted on Epoch. https://epoch.ai/benchmarks/fictionlivebench — snippet.

### Safety and security

- AgentHarm. Andriushchenko, Souly, Dziemian, ... (Gray Swan and UK AI Security Institute per
  memory). arXiv 2410.09024, 11 Oct 2024. 110 harmful agent tasks (440 with variants) in 11 harm
  categories: does the agent refuse, and can a jailbroken agent still finish the task.
  https://arxiv.org/abs/2410.09024 — **fetched**.
- AgentDojo. Debenedetti, Zhang, Balunović, Beurer-Kellner, Fischer, Tramèr (ETH Zurich per memory).
  arXiv 2406.13352, 19 Jun 2024. Prompt injection through tool outputs; 97 tasks, 629 security
  cases. https://arxiv.org/abs/2406.13352 — **fetched**.
- Cybench. Zhang, Perry, Dulepet, ... (Stanford per memory). arXiv 2408.08926, 15 Aug 2024. 40
  professional capture-the-flag hacking tasks from 4 competitions. https://arxiv.org/abs/2408.08926
  — **fetched**.
- HarmBench. Mazeika, Phan, Yin, ... (Center for AI Safety per memory). arXiv 2402.04249, 6 Feb 2024.
  A standard way to test automated red-teaming and refusals; 18 attack methods, 33 models and
  defences. https://arxiv.org/abs/2402.04249 — **fetched**.
- SHADE-Arena. Kutasov, Sun, Colognese, ... (Anthropic and others per memory). arXiv 2506.15740, 17
  Jun 2025. Can an agent secretly do a harmful side task while doing a normal one without a monitor
  noticing, and how well can models act as that monitor; best monitor AUC 0.87.
  https://arxiv.org/abs/2506.15740 — **fetched**.

### Criticism of agent benchmarks in general

- Kapoor, Stroebl, Siegel, Nadgir, Narayanan, "AI Agents That Matter", arXiv 2407.01502, 1 Jul 2024
  (Princeton). Accuracy-only reporting ignores cost; weak or missing holdout sets let agents
  overfit; no standard practice, so results don't reproduce. https://arxiv.org/abs/2407.01502 —
  **fetched**.
- Epoch AI Benchmarking Hub. A database of results from benchmarks Epoch runs (GPQA Diamond, MATH
  Level 5, Mock AIME, FrontierMath, SWE-bench Verified, ...) and outside ones (Aider polyglot), plus
  the Epoch Capabilities Index. https://epoch.ai/benchmarks — **fetched**.
- Saturation of HumanEval and GSM8K: widely said, but no page saying so was opened this session.
  Marked memory in the table.
