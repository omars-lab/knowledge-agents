# What percent of jobs can AI agents automate? Studies built on occupation data (researcher A)

The question: "What percent of roles (jobs) can AI agents automate?" The owner remembers a study
that used US government data on occupations and their tasks, which is very likely O*NET. O*NET is
the Department of Labor's database of about 900 to 1,000 occupations, with the tasks, skills and
work activities of each.

This document covers the study he most likely means, the other studies of the same kind, and what
they add up to. Every source, and whether it was fetched or seen only as a snippet, is in
`job-automation-studies-a-raw.md`. Gathered 2026-11-30 to 2026-12-01.

## The short answer

No study measures what share of whole jobs AI agents can fully do. The studies measure how much
of the *work inside* jobs is exposed:

- By wage value or tasks, most estimates put roughly a tenth to a quarter of US work technically
  within reach of today's AI. The MIT/Oak Ridge Iceberg Index gives 11.7% of wage value, and
  Goldman Sachs about 25% of work.
- McKinsey is the high outlier. It finds 57% to 70% of work time automatable in theory, but it
  counts robots and every technically automatable hour, and its pages could be read only as
  snippets here.
- Jobs where most of the work could be handed over are a single-digit share. Goldman Sachs puts
  substitution at 7% of US jobs.
- Agents doing work end to end score lower still. One agent-specific index finds about 2.5% of
  task time fully delegable, and the best agent finished 2.5% to 15.8% of real freelance
  projects.
- Real-world effects on employment so far are small, and concentrated in hiring of workers aged
  22 to 25.

## The study he most likely means: the Iceberg Index (MIT and Oak Ridge National Laboratory)

"The Iceberg Index: Measuring Skills-centered Exposure in the AI Economy", Chopra, Raskar,
Balaprakash and others, arXiv 2510.25137 (Oct to Nov 2025). Fetched.

Why this one:

- **Government data.** It is built on O*NET (923 occupations, "32,000+ skills"), BLS employment
  and wage data (about 134M workers), and Census ACS county data (151M workers). It was also
  co-run by a Department of Energy laboratory.
- **About agents.** Its AI side is "over 13,000 production-ready AI tools" from Model Context
  Protocol servers, Zapier and OpenTools, which are the tools AI agents call. It also simulates
  every worker as an agent on the Frontier supercomputer.
- **Recent and widely reported as a share of jobs.** Fortune and others ran it as "AI can already
  replace 11.7% of the US workforce".

What it actually says:

- **Iceberg Index: 11.7%.** About $1.2 trillion of the US wage bill is in skills that existing AI
  tools can technically perform. This is a share of wage value, not of jobs or headcount.
- **Surface Index: 2.2%.** About $211 billion is where AI adoption is already visible, mostly tech
  jobs. The authors' point is that the hidden part is "fivefold larger", in administrative,
  financial and professional work.
- **About 16% of classified labour tasks** can technically be done by current AI systems.

Its own limits:

- It says it "captures technical exposure ... not displacement outcomes or adoption timelines" and
  "does not predict job losses".
- It assumes skills transfer fully between settings, which makes the figure an upper bound.
- It covers digital work only, so physical work counts as not exposed.
- The tool-to-skill mapping is done by an LLM and validated only by correlation.
- Anthropic provided API credits.

**Other candidates, in order:**

1. **Stanford "Future of Work with AI Agents" (WORKBank, June 2025).** It is also about agents
   and O*NET, and it got wide coverage. But it measures what workers *want* automated, not a
   share of jobs. Its best-known number is that workers welcome automation for 46.1% of tasks.
2. **OpenAI and University of Pennsylvania "GPTs are GPTs" (March 2023).** The classic O*NET
   study, behind "80% of workers could have at least 10% of tasks affected". It is about LLMs,
   not agents.
3. **McKinsey "Agents, robots, and us" (Nov 2025).** It says "about 57 percent of current US
   work hours" could in theory be automated, split between agents and robots. It uses O*NET-style
   work activities, but McKinsey's own model, not a public dataset.

If he remembers "agents" and "about 12%", it is the Iceberg Index. If he remembers "80%" or "a
fifth of workers", it is GPTs are GPTs. If he remembers "workers want" or "green light / red
light", it is Stanford.

## Kinds of measure

The numbers below are not comparable without this:

- **Exposure:** AI could touch a task (speed it up, help with it). Says nothing about
  replacement.
- **Automation or substitution:** AI could do the task, or most of the job, without a person.
- **Augmentation:** AI helps a person do the task.
- **Observed use:** people really use AI for the task (chat logs).
- **Outcome:** what actually happened to jobs and hiring.

The unit also changes the answer: a share of tasks, of workers, of hours, of wages, or of
occupations. So does the threshold, such as "at least 10% of tasks" against "at least 50%".

## The studies

There are 22 studies plus a group of benchmarks (number 23). Number 21 is a paper about method,
not a new estimate.

The "limits" for most studies are the authors' own caveats. Outside criticism was found only for
Frey and Osborne (the OECD and Coelli and Borland), the AIOE, and the Iceberg Index's press
framing. For the rest, none was looked for in depth, so no outside criticism here does not mean
none exists.

Kinds: E = exposure, A = automation, Aug = augmentation, U = observed use, O = outcome.

| # | Study | Date | Data | Kind | LLM or agents | Headline |
|---|---|---|---|---|---|---|
| 1 | Iceberg Index (MIT, ORNL) | Oct 2025 | O*NET, BLS, ACS, 13k AI tools | E (technical) | Agents and tools | 11.7% of wage value |
| 2 | Future of Work with AI Agents (Stanford) | Jun 2025 | O*NET 29.2, 1,500 workers, 52 experts | Desire and capability | Agents | Workers want automation for 46.1% of tasks |
| 3 | GPTs are GPTs (OpenAI, UPenn) | Mar 2023 | O*NET 27.2, 19,265 tasks | E | LLMs | 80% of workers have at least 10% of tasks exposed; 19% have at least 50% |
| 4 | Anthropic Economic Index | Feb 2025 | 4M Claude chats to O*NET | U, A versus Aug | LLM chat | 36% of occupations use AI in at least a quarter of tasks |
| 5 | Labor market impacts (Anthropic) | Mar 2026 | Claude use plus Eloundou | U, O | LLM | No rise in unemployment; Programmers 75% covered |
| 6 | Working with AI (Microsoft) | Jul to Dec 2025 | 200k Copilot chats, O*NET 29.0 | U | LLM chat | Relative scores only; top 0.38 |
| 7 | Future of Employment (Frey, Osborne) | 2013 | O*NET 2010, 702 occupations | A (probability) | Pre-LLM | 47% of US jobs at high risk |
| 8 | Risk of Automation (OECD) | 2016 | PIAAC worker survey | A | Pre-LLM | 9% of jobs |
| 9 | Goldman Sachs | Mar 2023 | O*NET, ESCO | A, Aug | Generative AI | 25% of work; 7% of jobs substituted |
| 10 | McKinsey gen AI | Jun 2023 | McKinsey's own model of work activities | A (time) | Gen AI plus other | 60–70% of time |
| 11 | McKinsey "Agents, robots, and us" | Nov 2025 | McKinsey's own model of work activities | A (hours, theory) | Agents and robots | 57% of US work hours |
| 12 | IMF Gen-AI | Jan 2024 | AIOE plus complementarity, ISCO | E, Aug | AI | 40% of global jobs exposed; 60% in advanced economies |
| 13 | ILO refined index | May 2025 | 30k tasks, ISCO-08 | E | Gen AI | 25% of workers exposed; 3.3% highest |
| 14 | AIOE (Felten, Raj, Seamans) | 2021 | 52 O*NET abilities | E (relative) | AI | Relative score, no share |
| 15 | Webb | 2019/2020 | Patents to O*NET | E (relative) | AI | Aims at high-skill tasks |
| 16 | Suitability for machine learning (Brynjolfsson, Mitchell, Rock) | 2018 | 2,069 O*NET activities | E | Machine learning | Few jobs fully suitable |
| 17 | Brookings | Oct 2024 | OpenAI ratings, O*NET | E | Gen AI | 30% of workers have at least 50% of tasks exposed |
| 18 | Canaries in the Coal Mine (Stanford) | Aug 2025, rev. Aug 2026 | ADP payroll | O | Gen AI | Ages 22–25 in exposed jobs 19% behind |
| 19 | BLS exposure categories | Nov 2026 | 5 indexes, 831 occupations | E (categories) | AI | Categories only |
| 20 | Delegation Divide | Oct 2026 | O*NET 30.2, 146 countries | Delegability | Agents | 35% partly, 2.5% fully delegable |
| 21 | Who Counts as Exposed? | Nov 2026 | O*NET, 7 open models | Method | LLMs | Design choices move results |
| 22 | Coface and OEM | Apr 2026 | O*NET 923 occupations | A (task share) | Agents | 1 in 8 occupations above 30% |
| 23 | Benchmarks: GDPval, Remote Labor Index | 2025–2026 | Real work tasks | Capability | Agents | 2.5% to 15.8% of freelance projects done |

### 1. The Iceberg Index (MIT, Oak Ridge National Laboratory)

Covered above. Fetched: the arXiv page and the report PDF.

### 2. Future of Work with AI Agents (Stanford SALT lab)

Shao, Zope, Jiang, Pei, Nguyen, Brynjolfsson, Diyi Yang, arXiv 2506.06576, June 2025. Fetched.

- **Data:** O*NET 29.2, filtered to 2,131 computer-based tasks in 287 occupations. The WORKBank
  database covers 844 tasks in 104 occupations, with 1,500 workers (7,016 ratings) and 52 AI
  experts.
- **Method:**
  - Workers say how much they want each task automated, and how much human involvement they
    want, on a five-level Human Agency Scale (H1 = AI alone, H5 = human essential).
  - Experts say what agents can do now.
  - Tasks are sorted into "Green Light" (wanted and possible), "Red Light" (possible, not
    wanted), "R&D Opportunity" (wanted, not yet possible) and "Low Priority".
- **Numbers:**
  - Workers are positive about automating 46.1% of tasks, mainly to free time for higher-value
    work (69.4% of those answers).
  - The most wanted level is equal partnership (H3), the top choice in 47 of 104 occupations.
  - Workers and experts agree on the level for only 26.9% of tasks.
  - 41.0% of Y Combinator AI start-ups work in the Low Priority or Red Light zones.
- **Kind:** about agents, but it measures desire and feasibility, not a share of jobs.
- **Limits:** a third of the eligible occupations; capability as of early 2025; workers may
  misjudge AI; inter-rater agreement is moderate (α about 0.5).

### 3. GPTs are GPTs (OpenAI and the University of Pennsylvania)

Eloundou, Manning, Mishkin, Rock, arXiv 2303.10130, March to August 2023. Fetched. Later
published in Science (2024), per the doi Brookings links; I did not open the Science page.

- **Data:** O*NET 27.2, with 1,016 occupations, 19,265 tasks and 2,087 detailed work activities;
  BLS employment.
- **Method:**
  - Each task is rated E0 (not exposed), E1 (an LLM alone halves the time at the same quality)
    or E2 (needs software built on an LLM).
  - Raters were both people and GPT-4.
  - The main measure, β, counts E1 fully and E2 half.
- **Numbers:**
  - "around 80% of the U.S. workforce could have at least 10% of their work tasks affected".
  - "approximately 19% of workers may see at least 50% of their tasks impacted".
  - About 15% of all tasks could be done "significantly faster at the same level of quality" with
    an LLM alone, rising to "47 and 56%" with software built on it.
- **Kind:** exposure, about LLMs. It explicitly does not separate help from replacement.
- **Limits:**
  - The authors flag the "subjectivity of the labeling" and GPT-4's sensitivity to the wording.
  - The annotators were not drawn from the occupations they rated.
  - It covers the US only, and capability, not adoption.

### 4. Anthropic Economic Index (first report)

Handa, Tamkin, McCain and others, Feb 2025, arXiv 2503.04761. Fetched.

- **Data:** over 4 million Claude.ai conversations, mapped privately to O*NET tasks.
- **Numbers:**
  - "roughly 36%" of occupations use AI for at least a quarter of their tasks.
  - "approximately 4%" use it across three-quarters.
  - 57% of use is augmentation and 43% automation.
- **Kind:** observed use of one chat product.
- **Limits:** one product; not every chat is work; coding is over-represented.
- **Later reports:** the automation share rose to 45% by Nov 2025 (snippet).

### 5. Labor market impacts of AI (Anthropic)

Massenkoff and McCrory, 5 Mar 2026. Fetched.

- **Method:** combines what is theoretically possible (Eloundou's β) with what Claude is really
  used for at work. Automated use counts fully and assisted use counts half.
- **Numbers:**
  - Claude covers 33% of computer and maths tasks, against 94% theoretically feasible.
  - Programmers are 75% covered; customer service representatives and data entry keyers 67%.
  - About 30% of workers have no coverage at all.
  - "no systematic increase in unemployment for highly exposed workers since late 2022".
  - A weak sign of slower job-finding for workers aged 22 to 25 entering exposed jobs (about
    14%).
- **Kind:** observed use, plus early outcomes.

### 6. Working with AI (Microsoft Research)

Tomlinson, Jaffe, Wang, Counts, Suri, arXiv 2507.07935, July to December 2025. Fetched.

- **Data:** about 200,000 Bing Copilot conversations from 2024, matched to O*NET 29.0 work
  activities; 785 occupations covering 149.8M workers.
- **Numbers:**
  - Applicability scores are highest for media and communication workers (0.38), sales
    representatives (0.35) and information clerks (0.33), and lowest for forest and
    conservation workers (0.03).
  - The score tracks Eloundou closely (r = 0.73) and wages hardly at all (r = 0.13).
- **Kind:** observed use.
- **Its own warning:**
  - Reading automation or job loss into it "would be a mistake".
  - A "percent of tasks covered" figure swings from about 0% to about 100% depending on the
    threshold, so only relative comparisons are meaningful.

### 7. The Future of Employment (Frey and Osborne, Oxford)

Carl Benedikt Frey and Michael A. Osborne, Oxford Martin School, Sep 2013; journal version 2017.
Fetched: the abstract page.

- **Method:**
  - Experts labelled 70 occupations as automatable or not.
  - A machine-learning classifier extended the labels to 702 occupations, using O*NET variables
    for things machines find hard, such as dexterity, creativity and social intelligence. (The
    exact variable list is from memory.)
- **Number:** "about 47 per cent of total US employment is at risk".
- **Kind:** automation probability, before LLMs. The source of most "half of jobs" headlines.
- **Criticism:**
  - It treats every job in an occupation as identical.
  - The OECD's task-level redo (below) got 9%.
  - Later checks found it predicted actual job changes poorly (Coelli and Borland 2019,
    snippet).

### 8. The Risk of Automation for Jobs in OECD Countries (Arntz, Gregory, Zierahn)

OECD working paper 189, 2016. Snippet only.

- **Method:** reruns the question on what individual workers actually do (the PIAAC survey).
- **Numbers:** 9% of jobs are automatable, from 6% in Korea to 12% in Austria. The authors warn
  this "must not be equated with actual or expected employment losses".
- **Kind:** automation, before LLMs.
- It is the standard rebuttal to Frey and Osborne.

### 9. The Potentially Large Effects of AI on Economic Growth (Goldman Sachs)

Hatzius, Briggs, Kodnani, Pierdomenico, 26 Mar 2023. Fetched from a mirror; Goldman's own site
refused.

- **Data:** O*NET for more than 900 US occupations, and ESCO for more than 2,000 European ones.
- **Method:**
  - 13 of 39 O*NET work activities count as exposed, up to a middling difficulty level.
  - Physical and outdoor work is excluded.
- **Numbers:**
  - "roughly two-thirds of current jobs are exposed to some degree of AI automation".
  - "generative AI could substitute up to one-fourth of current work"; 18% of work globally.
  - "300mn full-time jobs" exposed worldwide.
  - "7% of current US employment being substituted by AI, 63% being complemented, and 30% being
    unaffected". Substituted means at least half the workload is exposed.
  - Most exposed: office and administrative work 46%, legal 44%. Least: construction 6%,
    maintenance 4%.
- **Kind:** the clearest split between automation and augmentation, for generative AI in
  general.
- **Limits:** a bank research note, not peer reviewed; the cut-offs are its own choice.

### 10. The economic potential of generative AI (McKinsey)

June 2023. Snippet only; McKinsey's pages timed out.

- **Numbers:**
  - Gen AI and other technologies "have the potential to automate work activities that absorb 60
    to 70 percent of employees' time today".
  - Half of today's work activities could be automated between 2030 and 2060, midpoint about
    2045.
- **Kind:** technical automation of time.
- **Limits:** McKinsey's model is not public.

### 11. Agents, robots, and us (McKinsey Global Institute)

Nov 2025. Snippet only.

- **Numbers:**
  - "about 57 percent of current US work hours" could in theory be automated with today's
    technology; McKinsey adds that this is "not a forecast of job losses".
  - More than 70% of skills are used in both automatable and non-automatable work. So the change
    is in how skills are used, more than in which jobs exist.
  - The European edition splits its total into about 44% agents and 14% robots; the US split was
    not confirmed.
- **Kind:** theoretical automation of hours, explicitly about agents.
- It is the highest current figure, because it counts all technically automatable hours, not
  whole jobs.

### 12. Gen-AI: Artificial Intelligence and the Future of Work (IMF)

Cazzaniga and others, Staff Discussion Note SDN/2024/001, Jan 2024. Fetched from a mirror.

- **Method:** Felten's exposure index, plus a complementarity index built from O*NET work context
  and skills, mapped to the international ISCO occupation codes.
- **Numbers:**
  - "Almost 40 percent of global employment is exposed to AI".
  - About 60% in advanced economies, of which "about half may be negatively affected".
  - 40% in emerging markets and 26% in low-income countries.
- **Kind:** exposure, split into likely help and likely harm.

### 13. Generative AI and Jobs: a refined global index (ILO)

Gmyrek, Berg and others, ILO Working Paper 140, May 2025. Fetched.

- **Data:** about 30,000 tasks from the Polish occupation classification, mapped to ISCO-08.
  Scored with a 1,640-person survey, expert rounds and an AI model.
- **Numbers:**
  - "one in four workers are in an occupation with some GenAI exposure".
  - "3.3% of global employment falls into the highest exposure category".
  - 34% in high-income countries against 11% in low-income ones.
- **Kind:** exposure. The ILO's reading is that most exposed jobs will be transformed, not
  removed.

### 14. AI Occupational Exposure (Felten, Raj, Seamans)

2021. Snippet only; no link to the paper was recovered.

- **Method:** links ten AI applications to 52 O*NET abilities through a crowd survey.
- **Result:** a relative ranking, not a percentage.
- Widely reused: the IMF and the BLS categories both use it.
- **Criticism:** it mostly captures how cognitive a job is.

### 15. The Impact of Artificial Intelligence on the Labor Market (Webb)

Michael Webb, 2019/2020. Snippet only.

- **Method:** matches verb-noun pairs in AI patents to O*NET task text.
- **Finding:** AI, unlike robots, is aimed at high-skill, high-wage tasks.

### 16. What Can Machines Learn? (Brynjolfsson, Mitchell, Rock)

AEA Papers and Proceedings 2018. Snippet only.

- **Method:** a "suitability for machine learning" rubric over 2,069 O*NET activities (18,156
  tasks, 964 occupations).
- **Finding:** most occupations have some suitable tasks, but few if any are fully suitable. The
  same "parts of many jobs, all of few" pattern the later studies find.

### 17. Generative AI, the American worker, and the future of work (Brookings)

Kinder, Briggs, Muro, Liu, Oct 2024. Fetched.

- **Data:** re-cuts OpenAI's task ratings (the Eloundou data) over 1,016 O*NET occupations.
- **Numbers:**
  - "more than 30% of all workers could see at least 50% of their occupation's tasks disrupted".
    "Disrupted" means the time drops by half.
  - "some 85% of workers could see at least 10%".
- **Kind:** exposure. Brookings says it does "not predict" effects and "doesn't necessarily mean
  the job will be lost".

### 18. Canaries in the Coal Mine? (Stanford Digital Economy Lab)

Brynjolfsson, Chandar, Chen; Aug 2025, revised 12 Aug 2026. Fetched.

- **Data:** ADP payroll records for millions of US workers.
- **Numbers:**
  - Overall employment shows no economy-wide displacement.
  - Workers aged 22 to 25 in AI-exposed jobs are 19% behind where they would be had they kept
    pace with less-exposed peers. The first version said 13%.
  - The gap comes mostly from less hiring, not layoffs.
- **Kind:** outcome. It is descriptive, not causal, and the gap shrinks when education is
  controlled for.

### 19. AI exposure categories (US Bureau of Labor Statistics)

BLS Employment Projections, page last modified 30 Nov 2026. Fetched.

- **What it is:** the government's own exposure measure.
- **Method:**
  - Combines five indexes: Felten; Eloundou; Eisfeldt and others; Anthropic's Massenkoff and
    McCrory; Microsoft's Tomlinson and others.
  - Places 831 occupations into Low, Moderate, High and Very high categories.
- **Caveats:** "Exposure does not imply job loss, productivity gains, automation probability, or
  wage effects", and it does not separate automation from augmentation.
- **Gaps:** the share of workers in each category is only in the spreadsheet, which I did not
  open. Oddly, the page calls AI "Super Intelligence or SI".

### 20. The Delegation Divide (open index of AI-agent delegability)

Espinal Maya and Jiménez Londoño, arXiv 2610.30752, Oct 2026. Fetched: the abstract.

- **Method:**
  - Two LLMs rate all 18,796 O*NET 30.2 tasks for how far each can be handed to an AI agent.
  - Agreement with human raters κ = 0.85.
  - Results are weighted by employment in 146 countries.
- **Numbers:**
  - About 35% of task time worldwide is at least partly delegable to agents in 2026.
  - About 2.5% is fully delegable.
  - 48.7% in high-income countries against 22.5% in low-income ones.
- **Kind:** the closest wording to the owner's question.
- **Limits:** a new preprint from a small team, not yet reviewed.

### 21. Who Counts as Exposed? (Mouchel, Bouquet, Sheffi)

arXiv 2611.18168, Nov 2026. Fetched: the abstract.

- **Method:** reruns O*NET exposure with seven open models.
- **Finding:** quiet design choices change who counts as exposed. Examples are crediting software
  that does not exist yet, or calibrating to Claude usage.
- It supports the main caution below.

### 22. From safe to exposed (Coface and the OEM)

Aurélien Duthoit, 1 Apr 2026. Fetched.

- **Method:** breaks the tasks of O*NET's 923 occupations into small actions, scored by rules,
  under an agent-based AI scenario.
- **Numbers:**
  - "approximately one in eight occupations" has more than 30% of its tasks exposed.
  - Country exposure runs from 12% of work content (Turkey) to nearly 20% (UK).
- **Its own caveat:** "deliberately rough and supply-side focused".

### 23. Benchmarks of real work (not O*NET studies, but a reality check)

- **OpenAI GDPval** (Sep 2025; snippet).
  - 1,320 tasks from 44 occupations, chosen with BLS data.
  - Expert graders preferred or tied with the best model 40.6% (GPT-5) to 49% (Claude Opus 4.1)
    of the time.
  - One-shot tasks only, not whole jobs.
- **Remote Labor Index** (Scale AI and the Center for AI Safety).
  - Real paid freelance projects, given to agents end to end.
  - The best agent completed 2.5% in Oct 2025 (snippet).
  - By 1 Jul 2026 the best was 15.8% (fetched).
- These are the only direct tests of agents doing whole pieces of paid work. They sit far below
  the exposure figures.

## Synthesis

**The numbers range from about 2% to 80%,** and almost all of the spread comes from what is being
counted:

| Figure | What it counts | Study |
|---|---|---|
| 2.5% | Task time fully delegable to agents | Delegation Divide |
| 2.5–15.8% | Paid freelance projects an agent finished end to end | Remote Labor Index |
| 7% | US jobs with at least half the workload substitutable | Goldman Sachs |
| 9% | Jobs automatable, task-level, pre-LLM | OECD |
| 11.7% | US wage value in skills today's AI tools can do | Iceberg Index |
| ~16% | Labour tasks current AI can technically do | Iceberg Index |
| 19% | Workers with at least half their tasks exposed (LLM β) | GPTs are GPTs |
| 25% | Share of work generative AI could substitute | Goldman Sachs |
| 25% | Workers in an occupation with some exposure | ILO |
| 35% | Task time at least partly delegable to agents | Delegation Divide |
| 36% | Occupations using Claude for at least a quarter of tasks | Anthropic |
| 40% / 60% | Jobs exposed, world / advanced economies | IMF |
| 47% | US jobs at high risk of computerisation (2013) | Frey and Osborne |
| 57% | US work hours automatable in theory | McKinsey 2025 |
| 80% | Workers with at least 10% of tasks exposed | GPTs are GPTs |

**Why they differ:**

1. **Exposure is not automation.** Most of the large numbers say AI could *touch* a task. The
   studies that separate help from replacement (Goldman Sachs, IMF, Anthropic) find more help
   than replacement.
2. **The unit matters.** A share of tasks, hours or wages is always far above the share of whole
   jobs. Almost every job has some exposed tasks; very few have all of them.
3. **The threshold matters.** "At least 10% of tasks" gives 80%; "at least 50%" gives 19% to 30%;
   "nearly all" gives low single digits. Microsoft shows a threshold alone can swing the answer
   from about 0% to about 100%.
4. **Capability is not use.** Theoretical estimates (Eloundou, Iceberg, McKinsey) run well above
   what people actually do (Anthropic: Claude covers 33% of computer tasks against 94% feasible).
5. **What is left out.** Physical work is mostly counted as unexposed. Crediting software or
   tools that are not built yet raises every figure ("Who Counts as Exposed?").
6. **Who rates.** Experts, crowd workers, GPT-4 or other LLMs, and the workers themselves all
   rate differently. Stanford found workers and experts agree on only 26.9% of tasks.
7. **Agents are newer than most of the data.** Only the Iceberg Index, Stanford, the Delegation
   Divide, Coface and McKinsey 2025 frame the question around agents. The benchmarks that test
   agents directly show a large gap between "exposed" and "done".

**What has actually happened so far:** no measurable rise in unemployment among exposed workers
(Anthropic 2026; Canaries finds no economy-wide displacement). The one consistent signal is less
hiring of workers aged 22 to 25 into exposed jobs (13% to 19% behind, Stanford Canaries).

## One-sentence answer

Most studies built on O*NET put the share of US work that today's AI could technically take over
at roughly a tenth to a quarter (MIT and Oak Ridge's Iceberg Index: 11.7% of wage value, not 11.7%
of jobs), but the share of whole jobs that could mostly be handed to AI is in single digits
(Goldman Sachs: 7%).

Supporting points:

- McKinsey's theoretical 57% to 70% of work hours is the high end, because it counts robots and
  all technically automatable time.
- Studies that count every job with *some* exposed tasks report 40% to 80%.
- When agents are tested on real work end to end, they complete only a small share of it
  (2.5% to 15.8% of freelance projects).
- Actual job losses so far are hard to detect, beyond less hiring of workers aged 22 to 25.

## Uncertain points to check

- McKinsey's 2023 and 2025 figures rest on snippets; the pages would not load.
- The Science 2024 version of GPTs are GPTs is confirmed only through the doi Brookings links.
- Brookings' 30% versus Eloundou's 19%: which exposure measure Brookings used was not confirmed.
- The BLS categories' share of employment in each category is in a spreadsheet I did not open.
- Arntz et al., Felten, Webb and Brynjolfsson 2018 rest on snippets.
- The Delegation Divide and Who Counts as Exposed? are recent preprints; only their abstracts
  were read.
