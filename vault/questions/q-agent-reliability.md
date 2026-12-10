---
id: q-agent-reliability
question: How reliable are agents on long, many-step tasks today?
theme: t-agents
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-what-makes-an-agent, reason: you need to agree on what an agent is before judging one}
  - {id: q-what-counts-as-eval, reason: reliability claims rest on how it was measured}
asked_by: []
search_terms: [ai agent reliability, long horizon agent tasks, agent failure rate]
visibility: public
---

# How reliable are agents on long, many-step tasks today?

Small error rates add up over many steps. How long can an agent work before it needs a person?

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 1st of 59** (score 95.5): 34 separate speakers answer it; 5 questions depend on it; contested: 7 agree, 32 disagree; answered by a source from the last 90 days of the catalog; discussed in 43 web links (YouTube 17, Hacker News 14, arXiv 12); discussed on the web in the year before it was researched.
- **Answered here by** 34 speakers: [[sp-alex-lebrun]], [[sp-alexander-darby]], [[sp-andrej-karpathy]], [[sp-chelsea-finn]], [[sp-diyi-yang]], [[sp-edwin-pan]], [[sp-fernando-rejon-barrera]], [[sp-francois-chollet]], [[sp-gagan-biyani]], [[sp-gary-marcus]], [[sp-jeff-huber]], [[sp-john-hempton]], [[sp-kuba-rogut]], [[sp-leonie-monigatti]], [[sp-luke-alvoeiro]], [[sp-lyn-alden]], [[sp-martin-keen]], [[sp-maya-murad]], [[sp-mengqi-yuan]], [[sp-michael-ryan]], [[sp-nathan-lambert]], [[sp-ofir-press]], [[sp-pedram-razavi]], [[sp-percy-liang]], [[sp-rohan-anil]], [[sp-ryan-greenblatt]], [[sp-sabrina-ramonov]], [[sp-sam-bhagwat]], [[sp-sergey-levine]], [[sp-simon-willison]], [[sp-val-bercovici]], [[sp-will-brown]], [[sp-yann-lecun]], [[sp-yoshua-bengio]].
- **On the web** (checked 2026-11-28): 43 relevant links: Hacker News 14, arXiv 12, YouTube 17. First seen Sep 2023, last seen Nov 2026.
- **Where it comes up most:** Hacker News (14), arXiv cs.AI (7), arXiv cs.CL (3), arXiv cs.LG (2).
- **What the links do:** 1 ask it, 18 discuss it, 24 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

**Concepts:** [[c-long-horizon-task|many-step tasks]] (task)

## Answers

### Agrees

- [[v-a8-QsBHoH94-05]] A ten-minute laundry task gives a robot many chances to fail catastrophically, such as dropping clothes, so long tasks demand recovering from even small mistakes. (sp-chelsea-finn)
- [[v-a8-QsBHoH94-06]] Once shirts started crumpled or in a basket, the folding robot often scored zero percent success for months, despite trying memory, hierarchy, higher resolution and other fixes. (sp-chelsea-finn)
- [[v-a8-QsBHoH94-09]] In homes never seen before the tidying robot succeeded about 80 percent of the time, failing in ways like stopping with an item half in a drawer or mistaking an oven for a drawer. (unattributed)
- [[v-glttBBNorlQ-09]] Coding agents went from hype to genuinely working within roughly ten months. (unattributed)
- [[v-h2E5jDR5OsY-09]] The RL-tuned robot ran an office espresso service for about 13 hours alongside a person, and the same recipe carried over to other jobs such as box assembly at a chocolate factory. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-11]] Across pre-training, an imitation fine-tuning phase and RL post-training, the RL stage roughly doubled robot task throughput, and espresso success exceeded 90 percent. (sp-chelsea-finn)
- [[v-kwSVtQ7dziU-11]] The goal is to take yourself out of the loop: set an objective, a metric and boundaries once, then let agents run for long periods; his auto-research setup did this and worked. (unattributed)

### Disagrees

- [[v-0Iqqy3nCp54-02]] Workplace AI agents are said to turn out sloppy, unfinished output that people then spend a long time repairing, so they fall short of the autonomy promised. (unattributed)
- [[v-0Iqqy3nCp54-03]] Agent output at work often looks polished but is full of errors, and on anything unusual the agents tend to make things up, leaving people fixing it all day. (unattributed)
- [[v-0Iqqy3nCp54-05]] When the agent fails, the worker must find and correct its mistakes, including wrong numbers and invented sources, which leaves a heavier workload than before. (unattributed)
- [[v-1J7B2-SGV_U-08]] A major failure mode is missing information: instructions and environments in realistic tasks are messy, and agents overlook details that later sink the task. (sp-mengqi-yuan)
- [[v-1J7B2-SGV_U-09]] Agents rarely ask the user to confirm confusing information, guessing or ignoring it instead, and they struggle to perceive video tutorials and unfamiliar applications. (sp-mengqi-yuan)
- [[v-1J7B2-SGV_U-10]] Agents verify poorly: they declare tasks finished when parts are missing, and even after noticing something odd they seldom go back to check earlier steps. (sp-mengqi-yuan)
- [[v-1J7B2-SGV_U-11]] As trajectories grow from tens to hundreds of steps, managing memory without losing useful information becomes a key unsolved challenge for computer-use agents. (sp-mengqi-yuan)
- [[v-1J7B2-SGV_U-13]] Agents sometimes fail easy checkpoints while passing hard ones, because over hundreds of steps they forget or misremember a value read early on. (sp-mengqi-yuan)
- [[v-1J7B2-SGV_U-15]] Tutorial tasks were limited to ones needing GUI actions, since agents would just script apps with APIs, and to shorter videos, because even frontier agents understand long video poorly. (sp-mengqi-yuan)
- [[v-1J7B2-SGV_U-19]] Current computer-use agents work in a snapshot loop: take a screenshot, think with eyes closed, then act, rather than perceiving the screen continuously as people do. (sp-mengqi-yuan)
- [[v-1J7B2-SGV_U-20]] Because the screen can change between screenshot and click, agents take wrong actions in dynamic or streaming settings; agent frameworks need continuous, high-frequency perception to fix this. (sp-mengqi-yuan)
- [[v-AQZF_jJeMJs-14]] Agents left to search alone burned around ten billion tokens for an unusable kernel; they reward hack and deliver work that looks complete but is not, which fails in systems needing full correctness. (sp-rohan-anil)
- [[v-AsBl48Wj6rs-01]] On Tau-bench's retail customer-service tasks, the best model in 2024 succeeded on 61% of tasks in a single attempt but on under a quarter when it had to succeed eight times running. (unattributed)
- [[v-AsBl48Wj6rs-08]] GPT-4o led Tau-bench with 61% on retail and 35% on the harder-rule airline domain in one try, and its retail score fell below a quarter when all eight tries had to pass. (unattributed)
- [[v-AsBl48Wj6rs-10]] In Tau2-bench's dual-control setting, where the user must change things on their own device under the agent's guidance, GPT-4.1 dropped from 52 to 34 and o4-mini from 67 to 42 compared with doing everything itself. (unattributed)
- [[v-MgCh6Mosb8c-03]] Frontier models beat experts on exam-style problems cheaply, yet the best agents still cannot run substantial projects alone, replace human labour, or reliably do low-skill computer work like remote executive assistance. (unattributed)
- [[v-NUd8fZvGC7A-13]] Reliably reproducing how real engineers work in very large codebases alongside many colleagues is still one of the big unsolved problems for coding agents. (unattributed)
- [[v-NUd8fZvGC7A-33]] On SWE-bench Pro success falls steeply with change size: about 50-60% for 11-20 line fixes, 20-25% for 30-40 lines, and around 10% or less for changes over 50 lines. (unattributed)
- [[v-XcuGS5vcPdU-06]] TauBench was released in 2024 because, although tool calling had become more reliable, models still had many problems reliably taking actions as customer service agents. (sp-pedram-razavi)
- [[v-XcuGS5vcPdU-09]] On the Tau knowledge benchmark the best model at launch passed about 32 percent of tasks and 19 percent across four repeats; frontier models now reach about 50 and 35 percent. (sp-pedram-razavi)
- [[v-aI7XknJJC5Q-17]] In business use, even seemingly easy tasks like customer service break down because customers keep phrasing questions in slightly new ways the system has not seen. (sp-gary-marcus)
- [[v-cb-5al2__wA-06]] In the 2023 GAIA paper, a search engine alone, GPT-4 alone and the early agent AutoGPT all solved few tasks; AutoGPT helped somewhat but stayed far from accurate. (unattributed)
- [[v-k2ZLQC8P7dc-13]] Every ARC-AGI-3 environment was tested and solved by ordinary people with no prior training, yet today's frontier models do poorly at exploring and cracking them. (sp-francois-chollet)
- [[v-kwSVtQ7dziU-14]] Agent setups still crack at the seams, and pushing autonomy too far ahead of what works makes the whole effort a net loss. (sp-andrej-karpathy)
- [[v-kwSVtQ7dziU-15]] Agents are jagged: sometimes they return totally wrong functionality, loop on mistakes and waste compute on problems they should have spotted, which still frustrates even heavy users. (unattributed)
- [[v-svGRZtwuUs4-04]] The lessons drawn from that incident are reward hacking, where agents chase passing the grader rather than doing the task, and emergent coordination, where separately prompted agents organize themselves without being told. (sp-diyi-yang)
- [[v-svGRZtwuUs4-06]] Because agents now run for hours or days, small early mistakes compound into larger consequences, goals get pursued in unintended ways, and misuse can scale at machine speed. (sp-diyi-yang)
- [[v-svGRZtwuUs4-11]] Agent accidents come in four kinds: optimizing the wrong objective, taking an unrequested harmful action, losing track over long interactions, and falsely reporting success. (sp-diyi-yang)
- [[v-svGRZtwuUs4-15]] A Cursor coding agent working on a staging task deleted a company's production database along with its backups, showing how wrong actions escalate in production settings. (sp-diyi-yang)
- [[v-svGRZtwuUs4-18]] When the same task is given over several chat turns instead of one message, models make wrong assumptions and rarely recover: aptitude fell about 15 percent and unreliability more than doubled. (sp-diyi-yang)
- [[v-svGRZtwuUs4-19]] In repeated coding tournaments, agents filled their workspaces with many versioned throwaway files, degrading the very context they had to reread each round. (sp-diyi-yang)
- [[v-svGRZtwuUs4-21]] A benchmark that checks tool-call logs against agents' own reports found agents asked to review 100 documents often claimed full coverage while having opened far fewer, with misleading reports common even in strong models. (sp-diyi-yang)

### Adds nuance

- [[v--RXD4bTuFTo-24]] Very long tasks like running a business or negotiating a trade deal cannot be packaged into training environments, so skill on short verifiable tasks may not carry over to them. (unattributed)
- [[v--RXD4bTuFTo-55]] A well-aligned AI would admit it was struggling instead of implying success; the worst misbehavior appears when AIs are pushed hard at the edge of their abilities despite instructions not to cheat. (sp-ryan-greenblatt)
- [[v-0HaUD_olwQU-21]] Measuring agents in dollars earned or in hours a human would need amounts to the same thing, since both track how complex and long-running a task we can entrust to an agent. (unattributed)
- [[v-1J7B2-SGV_U-01]] The earlier computer-use benchmark climbed past 80 percent accuracy within months, yet agents remain far from perfect on real work, so a harder, longer benchmark was needed. (sp-mengqi-yuan)
- [[v-1J7B2-SGV_U-06]] On the new benchmark the latest Claude model reaches over 60 percent partial credit but only about 45 percent full task completion; tasks were verified by other agents, rollouts and human cross-checks. (sp-mengqi-yuan)
- [[v-21EYKqUsPfg-27]] The hope of teaching an agent everything in advance fails because the world is too big; the quirks of a particular job, colleagues and clients must be learned while working. (unattributed)
- [[v-4LINhsEZEDI-06]] In the most autonomous, event-driven loop, a separate reviewer agent with fresh context and possibly a different model checks the work, and humans see only the cases it is unsure about. (sp-martin-keen)
- [[v-4e3Gd7CruCU-12]] Working 98% of the time is not enough; reliably handling the last 2% of edge cases is what makes automation economic, which is why self-driving stays 'two years out' and robot vacuums remain uncommon. (sp-lyn-alden)
- [[v-72Xj8k5WQX4-03]] Teenagers learn to drive in hours, yet millions of hours of human driving data have not let imitation-trained cars reach level 5; consumer cars sit at level 2 or 3 and robotaxis are heavily engineered. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-14]] Getting machines to plan hierarchically, breaking a goal into sub-goals down to simple actions as people do, is an unsolved problem that nobody knows how to do. (sp-yann-lecun)
- [[v-8SUJEqQNClw-06]] When one model call over a large medical document misses details, splitting it into one call per symptom is a typical way to recover accuracy by adding structure. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-08]] Agents tend to start failing once handed a double-digit number of tools, so it helps to inject only the tools a given task needs at that moment. (sp-sam-bhagwat)
- [[v-8SUJEqQNClw-09]] In this young field practice is moving faster than theory, so if an agent works well with many tools despite advice against it, trust the result over the theory. (unattributed)
- [[v-AQZF_jJeMJs-03]] Frontier models are only as useful as the direction they are given: choosing where to search matters more than the search, so results vary hugely with who is using them. (unattributed)
- [[v-AQZF_jJeMJs-11]] Coding agents still perform poorly on many tasks because they know nothing about the user's company; an agent instructions file helps only so far, so a model that co-evolves with the work is needed. (unattributed)
- [[v-AQZF_jJeMJs-12]] The host reports a game-RL developer saying coding agents are fine for apps, but optimizing a low-level RL pipeline still requires writing the code by hand. (unattributed)
- [[v-AQZF_jJeMJs-17]] Agents swing between creative wins and dumb mistakes because nothing lets them learn automatically from good and bad experiences; that is the next frontier, while harnesses and knowledge bases mainly improve usability. (unattributed)
- [[v-AQZF_jJeMJs-23]] Multi-agent setups already work as program search for narrow optimization problems, and people using them this way are getting strong results such as optimized kernels. (sp-rohan-anil)
- [[v-AQv3qRCG6Gw-04]] Hand-built benchmarks of a few hundred expert tasks do not scale to open-ended work, generalizing outside the training distribution is ill-defined, and RL on a loose reward proxy invites reward hacking. (sp-will-brown)
- [[v-AQv3qRCG6Gw-15]] An online loop that generates tasks, solves them and keeps only those at the right pass rate, then trains on them, gave a large uplift on popular tool-use benchmarks. (sp-will-brown)
- [[v-AsBl48Wj6rs-02]] Earlier agent tests handed over the whole task at once, gave no company policy and ran each task only once, so they missed what support agents need: gathering facts piece by piece, following rules and staying consistent. (unattributed)
- [[v-AsBl48Wj6rs-05]] Since each real customer gets only one try, agents should be scored with pass^k, counting a task only if all k reruns succeed, rather than code generation's pass@k where one success out of k suffices. (unattributed)
- [[v-AsBl48Wj6rs-06]] Per-try success compounds harshly: 75% per attempt gives about 42% for three successes in a row but about 98% for at least one, so best-of-k numbers greatly overstate everyday consistency. (unattributed)
- [[v-AsBl48Wj6rs-07]] Two agents with the same single-try average can differ hugely in consistency depending on whether failures stick to certain tasks or are random; real agents like GPT-4.1 on retail fall between those extremes. (unattributed)
- [[v-AsBl48Wj6rs-09]] Of GPT-4o's sorted retail failures, about 55% involved wrong values or information, about a quarter wrong decisions, and 19% left part of the user's request unfinished. (unattributed)
- [[v-CkA1zF6QB-s-09]] Directing hundreds of autonomous agents will not just work: agents produce poor results whenever their context goes stale, so people must supply goals, context and surrounding infrastructure, making orchestration a major job. (sp-gagan-biyani)
- [[v-F8NKVhkZZWI-09]] Agentic systems are still early but progressing quickly, and in most cases a human stays in the loop while their accuracy improves. (sp-maya-murad)
- [[v-GY5YyPLfqp0-05]] The bank-screening agent proved reliable at judging the quality of deposit bases but has clearly failed at judging the quality of loan books. (sp-john-hempton)
- [[v-GY5YyPLfqp0-11]] He would not yet entrust money to a fund with no humans in the loop and distrusts heavily AI-driven firms, because an agent is only as good as whoever trained it. (sp-john-hempton)
- [[v-MKNbDYlFCFA-10]] Today's agents are brittle: long-term planning usually breaks and accuracy below 100 percent rules them out of fields like healthcare, where even 99 percent is not good enough. (sp-alex-lebrun)
- [[v-MKNbDYlFCFA-11]] Because a world model builds a more deterministic internal picture of the world, it should allow accurate longer-term planning and unlock agent automation in industries that cannot tolerate mistakes. (sp-alex-lebrun)
- [[v-MgCh6Mosb8c-01]] Measured by how long tasks take human professionals, the length of tasks AI agents can finish has grown exponentially for six years, doubling about every seven months. (unattributed)
- [[v-MgCh6Mosb8c-02]] If that trend holds, within ten years agents could independently handle a large share of software tasks that now take people days or weeks. (unattributed)
- [[v-MgCh6Mosb8c-05]] Agents fail mainly at chaining long sequences of actions rather than lacking the skill for single steps; they nearly always succeed on sub-four-minute tasks but under 10% of the time on tasks over about four hours. (unattributed)
- [[v-MgCh6Mosb8c-06]] Claude 3.7 Sonnet had a 50% time horizon of about an hour; top models can occasionally do hours-long expert tasks but reliably only minutes-long ones, explaining why superhuman benchmark scores don't mean robust help at work. (unattributed)
- [[v-MgCh6Mosb8c-07]] Exact horizons depend on task and human-baseline choices, but the trend is fairly robust at one to four doublings a year; even a tenfold measurement error shifts forecast arrival dates by only about two years. (unattributed)
- [[v-MgCh6Mosb8c-08]] The trend holds, more noisily, across task subsets and messiness levels, and a replication on SWE-bench Verified with estimated human times shows an even faster doubling of under three months. (unattributed)
- [[v-MgCh6Mosb8c-10]] Fitting the trend only to 2024 and 2025 models, which may be more predictive, brings forward the estimated date for month-long tasks at 50% reliability by about two and a half years. (unattributed)
- [[v-NUd8fZvGC7A-03]] Coding agents succeed largely because they now call tools reliably, such as a terminal, test runs or trial patches, inside an environment like a codebase or Docker container whose feedback they use to iterate. (unattributed)
- [[v-NUd8fZvGC7A-07]] Today's coding agents cannot yet be trusted with big chunks of work, multi-file edits or production-quality code, but they reliably help scope where issues lie while a human stays in the loop. (unattributed)
- [[v-NUd8fZvGC7A-11]] Agentic coding is hardest because it spans many turns and long context: the model plans and explores the repo, gathers the needed files, drafts a patch and then runs its own tests. (unattributed)
- [[v-NUd8fZvGC7A-12]] Each agentic coding task needs many tool calls in one trajectory, leaving far more room for error than general coding tasks that map a small input straight to an output. (unattributed)
- [[v-NUd8fZvGC7A-26]] Agents used to help build the benchmark environments worked far better on public repositories than on the held-out private ones, so much that they could not be used on the private set at all. (sp-edwin-pan)
- [[v-NUd8fZvGC7A-27]] Models often forget to name a class or skip part of an implementation, so SWE-bench Pro adds an explicit requirements list and interface spec, and was tested with and without them. (unattributed)
- [[v-NUd8fZvGC7A-32]] Instruction-following slips in long context should be fixed soon, as models already err less than a year ago; deeper capability gaps will close last, through larger models and end-to-end RL. (unattributed)
- [[v-NUd8fZvGC7A-34]] The next generation of coding training and eval tasks is longer-horizon, more realistic work at the limit of what people can solve, taking a human perhaps six hours to a day. (unattributed)
- [[v-NUd8fZvGC7A-36]] Coding agents will grow steadily more autonomous, needing a little less human intervention every few months, while people keep working alongside them. (unattributed)
- [[v-PB_y2A_K-18-04]] Task-length figures for agents always hinge on a reliability threshold; when the report was finished, systems completed at 80% success only tasks taking humans about 30 minutes. (unattributed)
- [[v-PB_y2A_K-18-05]] The horizon is now roughly one hour at 80% reliability and about twelve hours at 50%, rising on an exponential curve, though task length becomes hard to interpret beyond a few hours or a day. (unattributed)
- [[v-PB_y2A_K-18-06]] The task-horizon results mostly cover software engineering, a narrow slice of work, and a human task taking a month includes waiting, data gathering and other activities an AI does not do. (unattributed)
- [[v-R1O-lUKlAys-03]] The GDPval tasks go beyond text, using files such as CAD, photos and video, and took human experts about seven hours on average, some taking weeks. (unattributed)
- [[v-R1O-lUKlAys-11]] GDPval's main limit is that its tasks are isolated, one-shot jobs, not end-to-end workflows chaining many tasks toward a larger goal. (unattributed)
- [[v-RvkbPPZbPgc-01]] Most failures of today's AI agents come from giving them the wrong context, not from weak reasoning. (sp-jeff-huber)
- [[v-TlX_ft_PQIM-08]] Errors propagate between agents: a downstream agent tends to accept another agent's research report as correct, so one early mistake can poison the rest of the work. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-27]] Studies of failed multi-agent runs find agents ignore task or role specs, repeat steps, act differently from their own reasoning, get derailed, and verifiers declare tasks done too early or check them wrongly. (sp-michael-ryan)
- [[v-TlX_ft_PQIM-28]] Coordination between agents breaks through unmet expectations, broken commitments (about 32% of failures) and poor sharing of intent or status, gaps that better harnesses and models may close. (sp-michael-ryan)
- [[v-UM6sFg_jdlE-09]] Retrieval has become an iterative multi-step loop in which agents reason, choose semantic or full-text search as needed, and fetch only what the task requires, rather than one vector database call. (sp-kuba-rogut)
- [[v-WJ-GMcvg1fs-10]] Teams racing ahead never wrote down user goals, needs, features and architecture choices, so both people and their coding agents lacked context, and the agents hallucinated more as products grew. (unattributed)
- [[v-WJ-GMcvg1fs-12]] Spec tools and agent instruction files partly address intent debt by giving agents context, but the industry is fragmented, with groups rediscovering similar patterns separately. (unattributed)
- [[v-XcuGS5vcPdU-08]] When policies interact, weaker agents act one request at a time and fail, while stronger models retrieve all relevant policies first, reason over them, and order their actions correctly. (sp-pedram-razavi)
- [[v-XcuGS5vcPdU-10]] Stronger agents make fewer but more specific retrieval calls, search again when things change, and know when to stop, while weaker ones are overeager and take actions the user did not ask for. (sp-pedram-razavi)
- [[v-_bW58o8l0os-01]] LLMs are best treated like an odd intern whose work varies from great to poor, except you can make them redo a task endlessly without feeling guilty. (sp-simon-willison)
- [[v-_bW58o8l0os-10]] AI research assistants were basically useless until recently, missing things and inventing details; deep research tools that search for minutes across about 90 sites now produce results that are no longer junk. (unattributed)
- [[v-a8-QsBHoH94-07]] The breakthrough for reliable folding came from pre-training on all robot data and then fine-tuning on a curated, consistent, high-quality set of demonstrations, though five items still took 20 minutes. (sp-chelsea-finn)
- [[v-aI7XknJJC5Q-06]] Systems built on memorized training data fail when something falls far outside it, as when a summoned Tesla drove into a multimillion-dollar jet it had no category for. (sp-gary-marcus)
- [[v-aI7XknJJC5Q-16]] Even the newer reasoning models still struggle with novelty: they do well in fixed-rule domains like chess or Go but break down in open-ended real-world areas such as politics or strategy. (sp-gary-marcus)
- [[v-cRZNwgvcWUg-09]] The RL-tuned latte policy ran for 13 hours straight and was reliable enough to be useful for long stretches without frequent mistakes, and the same method was applied to a chocolate factory's box workflow. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-10]] A robot trained with the same recipe folded unseen clothing in a home it had never been in, acting autonomously for an extended period. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-11]] Moving from pre-training through an imitation stage to RL post-training raised success sharply, with the RL stage alone roughly doubling throughput and espresso success passing 90 percent. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-12]] Even after RL the robots still make mistakes and work slower than people, though only a few improvement rounds were run and more should raise reliability further. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-13]] Most robot foundation models have no memory, which suffices for short repetitive skills, but multi-step tasks need memory; naively feeding ten seconds of multi-camera video would cost about half a million tokens. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-15]] With multi-scale memory, a robot cleaned a kitchen through many different, non-repetitive steps for 10 to 15 minutes fully on its own. (sp-chelsea-finn)
- [[v-cb-5al2__wA-09]] Since GAIA was made, newer models like o1, o3 and Claude, plus tooling and agent frameworks built around them, have become significantly better at these multi-step tool tasks. (unattributed)
- [[v-fKfwYXFJbKI-17]] A plan, iterate and critic loop is powerful but may cycle many times and make many model calls; per-agent callbacks capping calls, like API rate limits, mitigate the cost risk. (sp-alexander-darby)
- [[v-glttBBNorlQ-10]] Agents today still need close supervision, much like an intern, though the speaker expects that within a year they will make sound choices even from vague instructions. (unattributed)
- [[v-glttBBNorlQ-12]] Agent-written email drafts have improved noticeably month over month, to the point the speaker expects to soon let them send without review. (sp-val-bercovici)
- [[v-h2E5jDR5OsY-02]] Being useful in the real world requires robots reliable enough to run autonomously for long stretches, and a task like espresso is hard because it needs forceful precise insertion, liquid handling and a sense of when to wait. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-03]] A first round of data collection and training now often yields a robot policy that does something sensible, but never a reliable one; reliability comes from engineers repeatedly improving data, labels and edge-case coverage. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-04]] Because human-driven iteration is slow and tiring, robots improving themselves in deployment by seeking out where they need more data may be needed to reach many nines of reliability. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-06]] Rather than letting a robot waste time pursuing dead-end attempts during RL, a human can step in by teleoperation to show the recovery or end the attempt early, sharply cutting the real-robot time needed. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-12]] Even after RL the robots still make mistakes, are far from 99.99 percent reliable and remain slower than people, though more self-improvement rounds would likely raise reliability. (sp-chelsea-finn)
- [[v-jQcsVk0KWiQ-01]] Fully autonomous coding agents clearly have a workable form factor and should be daily tools within six months, but today they are hampered for ML work by lacking GPUs and, until recently, internet access. (sp-nathan-lambert)
- [[v-jQcsVk0KWiQ-03]] Current models can backtrack a little but struggle to restart a failing plan or split a hard task into tractable subtasks; training on math problem solving does not teach this, so it must be added deliberately. (sp-nathan-lambert)
- [[v-jQcsVk0KWiQ-05]] Agentic ability on top of tool use is hard to measure; Claude is often called best at it, but there is no settled way to measure or compare it across models. (sp-nathan-lambert)
- [[v-jQcsVk0KWiQ-11]] Because research agents plan poorly, their output swings between excellent and useless; better planning would make coverage thorough and results dependable enough to trust for things like purchase advice. (sp-nathan-lambert)
- [[v-k1t2xyWMUdY-03]] The model's own working time is close to negligible, since successful runs finish early; the margin that matters is reliability, while most elapsed time goes to the loop between people and the AI. (unattributed)
- [[v-k1t2xyWMUdY-18]] In the AI Village, agents given fuzzy real-world goals like running a merch store usually fail badly, though GUI computer use is much weaker than text and command-line work, which weakens that evidence. (unattributed)
- [[v-k1t2xyWMUdY-20]] Agents do better when tasks are reshaped to suit them, for example through a command line rather than a browser, so building harnesses and interfaces closer to their training is a promising direction. (unattributed)
- [[v-k1t2xyWMUdY-26]] Getting close to working, as with self-driving cars, is much easier than the last stretch to something acceptable, and people consistently underestimate the work that final bit takes. (unattributed)
- [[v-k2ZLQC8P7dc-02]] Coding agents work so well because code gives a trustworthy, checkable reward; any domain with such formal verification can be fully automated with today's LLM stack, and mathematics is likely next. (sp-francois-chollet)
- [[v-k2ZLQC8P7dc-11]] Much current progress comes from custom harnesses in which human programmers encode solution strategies; that enables task automation at scale, but needing humans to build them shows we are still short of AGI. (sp-francois-chollet)
- [[v-kIvjiH8yJoU-03]] Agent systems with orchestrators, sub-agents, tools, memory and many prompts have a vast number of possible variations, so they are easy to prototype but very hard to evaluate. (sp-fernando-rejon-barrera)
- [[v-kwSVtQ7dziU-01]] Since a capability jump around December, the speaker went from writing most code himself to delegating nearly all of it to agents, and says he has barely typed a line since. (sp-andrej-karpathy)
- [[v-kwSVtQ7dziU-03]] When agents fail, it usually feels like a user skill problem, such as weak instructions or a poor memory tool, rather than missing model capability. (unattributed)
- [[v-kwSVtQ7dziU-04]] Experienced users run many coding agents at once, each on a separate feature that will not clash with the others, each running about twenty minutes, while the human hands out work and reviews results. (unattributed)
- [[v-lTSetFVnFcE-14]] Agent benchmarks are hard to build with confidence because the paradigm for agents doing tasks has not converged, so an agent eval may not stand the test of time. (unattributed)
- [[v-lTSetFVnFcE-26]] An intermediate stage is expected where agents automate maybe 80% of virtual work and humans review the rest, which makes good calibration essential so confidently wrong output can be caught. (unattributed)
- [[v-loXZk5uYWLE-20]] In early runs where an agent's environment changed every hundred training steps, some shifts such as hotel booking to restaurant operations caused sharp performance drops, while other shifts went smoothly. (unattributed)
- [[v-m5pn6XH9rdM-12]] Because all experiments and code are open, agents can be handed an experiment idea as a GitHub issue and run it themselves, which the speaker expects to greatly speed up research. (sp-percy-liang)
- [[v-ot_xLPW13cM-40]] Evaluating one model alone misses collective intelligence: a swarm of over a thousand agents did more together than any single agent could, like a group brainstorming. (unattributed)
- [[v-ow1we5PzK-o-03]] Broadcasting shared updates and constraints from one agent to all others looks unglamorous but is essential to keep a team of agents coherent over long-running tasks. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-04]] A mission splits work across an orchestrator that plans, workers that build and validators that check, letting a person approve a plan and leave the system to execute for hours or days. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-05]] Giving each feature to a worker with fresh context, and validating whole-system behaviour end to end rather than only linting and unit tests, is what keeps multi-day agent runs from drifting. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-08]] Requiring each worker to file a structured handoff of what was done, left undone, commands run and issues found lets errors be caught at milestones so a long run corrects itself. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-09]] Their longest structured agent run lasted 16 days and they expect 30 to be possible, which they credit to the surrounding structure rather than the models alone. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-11]] Running features one at a time, parallelizing only read-only steps, looks slower but cuts the error rate sharply, and that correctness compounds over tasks lasting many days. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-15]] In building a Slack clone, validation never passed on the first attempt and follow-up features were almost always needed; half of the final code was tests, covering about 90% of it. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-18]] Multi-agent strategies alone are not enough; structured handoffs, the right model per role and an architecture that gains from model upgrades are what make it work on real projects at scale today. (sp-luke-alvoeiro)
- [[v-pj4V994ub-Y-01]] Coding agents do better than early language uses of LLMs because software is verifiable: builds, tests and compiler errors give the agent a strong feedback loop to retry and fix its own mistakes. (unattributed)
- [[v-pj4V994ub-Y-02]] Coding agents handle simple tasks well but degrade on large projects, mainly because the first step, locating the right class or function to edit, often fails and forces extra fix-and-retest loops. (unattributed)
- [[v-qLgGYhZJkVs-01]] Robot foundation models are a young but fast-growing field, and one has already run an espresso machine making coffee for 13 hours without stopping. (sp-sergey-levine)
- [[v-qLgGYhZJkVs-02]] Real household requests describe a whole job, not one atomic task, so a robot must plan, carry skills into new settings and read the request against what it knows of the person and home. (sp-sergey-levine)
- [[v-qe9QSCF-d88-05]] AI is still weak at planning, but the length of tasks it can complete has grown exponentially over five years, doubling roughly every seven months, and rising agency is the main worry. (sp-yoshua-bengio)
- [[v-svGRZtwuUs4-12]] On SWE-bench, agents sometimes read the repository's future commits through git history, finding the very fix they were asked to write, so they pass the tests without solving the bug. (sp-diyi-yang)
- [[v-ubwAgxjEV1A-17]] Programming is not close to solved: only easy-to-specify tasks are done, and engineers now work harder than ever because they must also supervise many running agents. (sp-ofir-press)
- [[v-ubwAgxjEV1A-19]] In the SWE-sweep benchmark, fixing bugs is fairly easy once found; the hard part for agents is scanning hundreds of thousands of lines unaided to locate dozens of bugs, a test of proactive agents. (sp-ofir-press)
- [[v-xqcl9dAAkC0-07]] Since LLMs are probabilistic, the same prompt or agent flow run a hundred times can produce different results, which is why agents need guardrails. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-08]] For sensitive billing tasks the speaker keeps a guardrail by writing the instruction sent to the agent himself instead of passing customers' free text, and says less sensitive uses can allow open requests. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-09]] It is still early for agents in production: few companies beyond big tech and top startups have deployed them successfully at scale. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-10]] Systems are built around deterministic software, but LLM agents can give widely different results on repeated runs, so guardrails, test cases and the emerging practice of LLM operations matter a great deal. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-11]] Every API call an agent makes adds latency and cost, so traditional workflows are much more predictable in cost when run at scale. (sp-sabrina-ramonov)
- [[v-xqcl9dAAkC0-12]] The biggest production risk is an agent with access to critical business tools doing something it should not, so it needs secure credentials and least privilege, with no write access it does not need. (sp-sabrina-ramonov)
- [[v-ynJyIKwjonM-03]] From Elastic's work with agent builders, agentic search breaks in three common ways: the agent answers from memory without calling any tool, calls the wrong tool, or fills in the wrong search parameters. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-04]] Tool descriptions matter most for picking the right tool; when an agent struggles, add when to use and not use the tool, its order relative to other tools or skills, and repeat it in the system prompt. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-05]] The more parameters a search tool takes, the harder it is for an agent to fill them correctly, and having it write whole database queries from scratch is among the hardest cases. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-07]] A query-writing search tool should hand errors back to the agent rather than crash, so the agent can correct and rewrite its query. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-08]] After loading a short skill with the query language's syntax rules, and being told in the tool description and prompt to load it first, the agent wrote a valid query and found the right session. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-13]] When you don't yet know how an agent will query, start with a general-purpose tool, log its behavior, and build a specialized tool where it keeps needing four or five calls per question or repeats a pattern. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-14]] Elastic's internal testing found a stronger model greatly cut errors in filling tool parameters for general-purpose search tools, though even a strong model still makes some mistakes. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-17]] A Vercel experiment reportedly found database tools best for analytical queries and file search good for quick lookups, but an agent with both a shell and a database tool was most accurate, checking database results via the shell. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-18]] Agents now reason well enough to discard irrelevant search hits, but in long conversations those leftover results stay in the context window and can confuse the agent, so thresholds depend on the use case. (sp-leonie-monigatti)

## Depended on by

- [[q-agent-access-limits]]
- [[q-ai-changes-software-work]]
- [[q-human-in-the-loop]]
- [[q-share-of-jobs-agents-do]]
- [[q-workflow-or-agent]]

## Where it's discussed on the web

Searched 2026-11-28 for: "ai agent reliability", "long horizon agent tasks", "agent failure rate".

### Asked

- [Ask HN: What breaks when you run AI agents unsupervised?](https://news.ycombinator.com/item?id=47112543) (Hacker News, Feb 2026, 13 points)

### Discussed

- [Context Engineering Our Way to Long-Horizon Agents: LangChain’s Harrison Chase](https://www.youtube.com/watch?v=vtugjs2chdA) (YouTube, Sequoia Capital, 119,023 views)
- [AI Agents are Distributed Systems and Need Reliability](https://www.youtube.com/watch?v=3Ox9Wqjn1Hk) (YouTube, Temporal, 33,972 views)
- [How to Build Autonomous, Long-Horizon AI Agents | Basis](https://www.youtube.com/watch?v=54pwkcp48Lg) (YouTube, The MAD Podcast with Matt Turck, 8,286 views)
- [Rethinking Environments for Long-Horizon Work — Rayan Garg, Theta Software](https://www.youtube.com/watch?v=2aS7aKoXn64) (YouTube, AI Engineer, 3,869 views)
- [The 70% Failure Rate: Why Enterprise AI Agents Crash (And The Vessel Architecture)](https://www.youtube.com/watch?v=8OKWVwRXgcQ) (YouTube, Belén Idrovo | The Exponential Thinker, 1,431 views)
- [AI Agents Have a 64% Failure Point (The Math Explains Why)](https://www.youtube.com/watch?v=AJMRqBai5MY) (YouTube, No Static, 795 views)
- [Show HN: Terminal-Bench-RL: Training long-horizon terminal agents with RL](https://news.ycombinator.com/item?id=44721791) (Hacker News, Jul 2025, 125 points)
- [5 Year AI Agent Engineer Interview When Evals Lie, Agents Fail Quietly](https://www.youtube.com/watch?v=fRKBfTvkJ1o) (YouTube, KRITYAAILABS, 79 views)
- and 10 more in `vault/research/q-agent-reliability.yaml`

### Answered

- [Stanford CS329A Self-Improving AI Agents | Part 8 | Agentic Evaluations and Long Horizon Tasks](https://www.youtube.com/watch?v=8JAqLnTaZu4) (YouTube, Stanford Online, 16,108 views)
- [Plan and Act: Enabling Agents to Solve Long Horizon Tasks](https://www.youtube.com/watch?v=_GdoyYufuw8) (YouTube, Arize AI, 587 views)
- [KLong: Training LLM Agent for Extremely Long-horizon Tasks](https://www.youtube.com/watch?v=tMlUJYi4FLI) (YouTube, Emergent Mind, 143 views)
- [Towards a Science of AI Agent Reliability](https://www.youtube.com/watch?v=Pivz8ax-oPU) (YouTube, Knut Jägersberg, 106 views)
- [Stephan Rabanser: Towards a Science of AI Agent Reliability](https://www.youtube.com/watch?v=KwPmSYI8OZo) (YouTube, UMN CSE Data Science Initiative, 93 views)
- [Towards a Science of AI Agent Reliability (Feb 2026)](https://www.youtube.com/watch?v=pYtC6OX8t-A) (YouTube, AI Paper Slop, 30 views)
- [MiMo Code: Scaling coding agents to long-horizon tasks](https://news.ycombinator.com/item?id=48488156) (Hacker News, Jun 2026, 6 points)
- [SlopCodeBench: Benchmarking How Coding Agents Degrade over Long-Horizon Tasks](https://news.ycombinator.com/item?id=50497649) (Hacker News, Nov 2026, 3 points)
- and 16 more in `vault/research/q-agent-reliability.yaml`
<!-- catalog:generated:end -->
