# What share of US jobs can AI agents automate? (consolidated)

This is the doc to act on. It merges two independent research passes and a check of their key
sources:

- Researcher A: `job-automation-studies-a.md`, with sources in `job-automation-studies-a-raw.md`.
- Researcher B: `job-automation-studies-b.md`, with sources in `job-automation-studies-b-raw.md`.

The checker re-opened the sources behind every number that carries weight here, on 2026-12-01.
Where a number could not be re-opened, it is marked.

The question asked: "What percent of roles can AI agents automate? A study pulled US government
data on roles and their tasks." That government data is O*NET. O*NET is the US Department of
Labor's database of about 900 to 1,000 occupations and the tasks, skills and activities in each.

## The one-sentence answer

No study finds that AI agents can fully do more than a small share of US jobs today: the study
you most likely mean (MIT and Oak Ridge's Iceberg Index, built on O*NET and BLS data) finds that
today's AI tools overlap with skills worth 11.7% of US wages, which its authors say is not 11.7%
of jobs, and the best agent tested on real paid projects finished only 15.8% of them.

A shorter version for a card: *AI can do parts of most jobs but almost none of any job in full;
the "X% of jobs" headlines measure overlap, not replacement.*

## The study you most likely meant: the Iceberg Index

"The Iceberg Index: Measuring Skills-centered Exposure in the AI Economy". Chopra, Raskar,
Balaprakash and seven others, MIT and Oak Ridge National Laboratory. arXiv 2510.25137, first
posted 29 Oct 2025, revised 26 Nov 2025. Both researchers picked it first. The checker re-read the
abstract, the full report and the FAQ.

Why it fits the question:

- It is built on US government data: O*NET, BLS wages and the Census Bureau's county survey.
- It is about AI agents and the tools they call.
- The press reported it as a share of jobs. Fortune's headline said AI "can already replace
  nearly 12%" of the US workforce.

### What it did, step by step

1. **Mapped the human workforce.** It built a model of 151 million workers in 923 occupations and
   about 3,000 counties. Each occupation's skills come from O*NET, more than 32,000 in all.
   Employment and median wages come from the BLS wage survey (OEWS). Where people live and work
   comes from the Census Bureau's American Community Survey.
2. **Mapped the AI tools.** It listed more than 13,000 AI tools in use today. They come from
   Model Context Protocol servers (tools that AI agents call), the Zapier automation platform and
   the OpenTools directory.
3. **Matched tools to skills.** A language model read each tool's description and guessed which
   skills it can perform. It learned from 600 occupations' worth of labelled examples and was
   checked on 300 more. People then reviewed the output by hand. The report calls this a
   "semi-automated mapping pipeline".
4. **Scored each occupation.** A skill counts as automatable "if tools exist that language models
   can use". Each skill is weighted by how important and how common it is in the job. The result
   is turned into a share of the job's wage value.
5. **Added it up.** Across the US:
   - The **Iceberg Index is 11.7%** of wage value, about $1.2 trillion. This is mostly in office,
     finance and professional work.
   - The **Surface Index is 2.2%**, about $211 billion. This is where AI use is already visible,
     mostly in tech jobs.
   - The report also says current AI can technically do "approximately 16 percent" of
     classified labour tasks.
6. **Simulated it.** Each worker is an agent in a simulation run on Oak Ridge's Frontier
   supercomputer. States can use it to try out training and policy choices.

### What it does NOT claim

Its own FAQ is blunt:

- A score of 12% means "not 12% of jobs". It is a share of wage value.
- "It does not estimate job loss", job cuts or timing.
- Can a high score be read as automation? "No."
- It does not model whether employers adopt the tools, cost, law or public acceptance.

Its own limits:

- It assumes a skill shown in one job works in every job. The report calls that "an upper bound".
- It leaves out robots and physical work, because adoption data there is thin.
- It counts a skill as covered when a tool exists, not when the tool is used or works well.
- It is not peer reviewed, and it is checked only by correlation with other measures.
- One wording gap: the report says it captures tasks that are "technically automatable", while the
  FAQ says the score is not automation. The FAQ is the authors' later, more careful reading.
- Anthropic gave the team API credits.

### If it was not that one

| If he remembers... | It was probably |
|---|---|
| "AI agents" and "about 12%" | The Iceberg Index (above) |
| "80% of workers" or "19% of workers" | OpenAI and UPenn, "GPTs are GPTs" (2023) |
| "What workers want automated", green and red light zones | Stanford's "Future of Work with AI Agents" (WORKBank, 2025) |
| "57% of work hours", agents and robots | McKinsey, "Agents, robots, and us" (Nov 2025) |
| "47% of jobs" | Frey and Osborne, Oxford (2013) |

One point cuts against the Iceberg pick. He recalled task data. Iceberg scores O*NET *skills*.
"GPTs are GPTs" and WORKBank score O*NET *task statements*.

## Kinds of measure

The numbers only compare once you know which kind each is:

- **Exposure**: AI could touch a task, for example make it faster. It says nothing about
  replacing the person.
- **Use**: people really use AI for the task, seen in chat logs.
- **Full automation**: AI does the task, or the whole piece of work, without a person.
- **Outcome**: what actually happened to jobs and hiring.

The unit matters too. A share of tasks, hours or wages is always far above a share of whole jobs.

## Comparison table

Confidence key:

- **Both, re-checked**: both researchers found it and the checker re-opened the source.
- **Both**: both found it, but the checker did not re-open it.
- **One, re-checked**: only one researcher found it; the checker re-opened the source.
- **One-only**: only one researcher found it, not re-checked.
- **Unverified**: rests on a search snippet, a news story or memory.

| Study | Who, when | Data | Unit counted | Headline number | Kind | Confidence |
|---|---|---|---|---|---|---|
| Iceberg Index | MIT, Oak Ridge, Oct 2025 | O*NET skills, BLS wages, Census, 13,000+ AI tools | Wages | 11.7% of US wage value (2.2% visible today) | Exposure | Both, re-checked |
| GPTs are GPTs | OpenAI, UPenn (Eloundou et al.), Mar 2023 | O*NET 27.2: 1,016 occupations, 19,265 tasks | Workers; tasks | 80% of workers have at least 10% of tasks exposed; 19% have at least half. 15% of tasks faster with an LLM alone, 47% to 56% with software built on it | Exposure | Both, re-checked |
| Future of Work with AI Agents (WORKBank) | Stanford, Jun 2025 | O*NET 29.2 tasks; 1,500 workers, 104 occupations, 844 tasks | Tasks | Workers want automation for 46.1% of tasks | What workers want, and what experts judge possible | Both, re-checked |
| Agents, robots, and us | McKinsey Global Institute, Nov 2025 | About 800 US occupations; McKinsey's own model | Hours | 57% of US work hours in theory: 44% agents, 13% robots | Full automation, in theory | Both for 57%; split is one trade article (secondary) |
| Economic potential of generative AI | McKinsey, Jun 2023 | McKinsey's own model | Time | Work taking 60% to 70% of employees' time | Full automation, in theory | One-only, unverified (snippet) |
| Generative AI and economic growth | Goldman Sachs, Mar 2023 | O*NET (900+ US jobs), ESCO (Europe) | Work; jobs | Up to a quarter of work; 7% of US jobs substituted, 63% helped, 30% untouched | Full automation and help | Both, re-checked |
| The Future of Employment | Frey, Osborne (Oxford), 2013 | 702 US occupations, O*NET | Jobs | 47% of US jobs at high risk | Full automation (probability), before LLMs | Both, re-checked (abstract) |
| Risk of Automation in OECD countries | Arntz, Gregory, Zierahn (OECD), 2016 | PIAAC worker survey, 21 countries | Jobs | 9% of jobs | Full automation, before LLMs | Both, unverified (snippet) |
| Brookings | Kinder, Briggs, Muro, Liu, Oct 2024 | OpenAI's GPT-4 task ratings, 1,016 occupations | Workers | 30%+ of workers have half their tasks exposed; 85% have 10% | Exposure | Both, re-checked |
| IMF Gen-AI note | Cazzaniga et al., Jan 2024 | Felten's index plus a "helps or harms" index | Jobs | 40% of jobs worldwide exposed; 60% in rich countries, half of them may be hurt | Exposure | Both (fetched from a mirror) |
| ILO refined index | Gmyrek, Berg et al., May 2025 | 29,753 Polish occupation tasks | Workers | 1 in 4 workers exposed; 3.3% in the top group | Exposure | Both, re-checked |
| Anthropic Economic Index | Handa et al., Feb 2025 | 4M Claude chats matched to O*NET tasks | Occupations | 36% of occupations use AI for a quarter of tasks; 57% help vs 43% automation | Use | Both, re-checked (the "4% use it for three quarters" is not in the abstract) |
| Labor market impacts | Massenkoff, McCrory (Anthropic), Mar 2026 | Eloundou scores plus Claude use, CPS | Occupations | Programmers 75% covered; 30% of workers zero; no rise in unemployment | Use and outcome | Both, re-checked |
| Working with AI | Tomlinson et al. (Microsoft), Jul 2025 | 200k Bing Copilot chats, O*NET | Relative score | No share; top score 0.38 (media and communication) | Use | Both |
| Delegation Divide | Espinal Maya, Jiménez Londoño, Oct 2026 | O*NET 30.2, 18,796 tasks, 146 countries | Task time | 35.2% at least partly delegable to agents; 2.5% fully | Exposure and full automation | Both, re-checked |
| Remote Labor Index | Scale AI, Center for AI Safety, Oct 2025 and Jul 2026 | Real paid freelance projects | Projects | Best agent finished 2.5% at launch, 15.8% by 1 Jul 2026 | Full automation, tested | Both, re-checked |
| GDPval | OpenAI, Sep 2025 | 1,320 tasks from 44 occupations | Tasks | Best model as good as experts in "just under half" of tasks | Capability on single tasks | Both, re-checked (A's 40.6% and 49% are not confirmed) |
| Canaries in the Coal Mine | Brynjolfsson, Chandar, Chen (Stanford), Aug 2025, rev. Aug 2026 | ADP payroll | Young workers' jobs | Ages 22 to 25 in exposed jobs 19% behind | Outcome | Both, re-checked |
| BLS AI exposure categories | US Bureau of Labor Statistics, Nov 2026 | Five indexes, 831 occupations | Category | Low to Very high; no share given on the page | Exposure (relative) | One, re-checked (A) |
| Coface and OEM | Duthoit, Apr 2026 | 923 occupations split into tasks | Occupations | 1 in 8 occupations above 30% of tasks; 12% to 20% of work by country | Full automation, agent scenario | One, re-checked (A); the page does not name O*NET |
| Automation's Early Footprint | Cohere Labs, Sep 2026 | About 696k public agent tools matched to O*NET tasks | Tools; tasks | 2.6% of tools do a task end to end; 419 of 923 occupations show none | Use (tools that exist) | One (B); checker saw only news reports of it |
| Acemoglu, Simple Macroeconomics of AI | NBER, 2024 | Builds on Eloundou and Svanberg | Tasks | 4.6% of tasks affected in ten years; productivity up under 0.66% | Economic model | One (B); 4.6% secondary, 0.66% re-checked. B's 0.71% is wrong, the published figure is under 0.53% |
| AI Occupational Exposure | Felten, Raj, Seamans, 2021 | 52 O*NET abilities | Relative score | No share | Exposure | Both, unverified (snippet) |
| Suitability for machine learning | Brynjolfsson, Mitchell, Rock, 2018 | 2,069 O*NET activities | Tasks | Few if any jobs fully suitable | Exposure | One-only (A), unverified |
| Webb | 2019/2020 | AI patents matched to O*NET | Relative | AI aims at high-paid tasks | Exposure | One-only (A), unverified |
| Who Counts as Exposed? | Mouchel, Bouquet, Sheffi, Nov 2026 | O*NET, 7 open models | Method | Quiet design choices change who counts as exposed | Method | One-only (A), abstract |
| Beyond AI Exposure | Svanberg, Thompson et al. (MIT), Jan 2024 | Computer vision tasks | Wages | 23% of exposed wages worth automating at today's cost | Economic | One-only (B), unverified |
| Who Delegates to AI? | Lee, Cheon, Kim, Aug 2026 | 888k agent skill files on GitHub | Index | No share | Use | One-only (B), abstract |
| TheAgentCompany | Carnegie Mellon, Dec 2024 | Simulated software company | Tasks | Best agent did about 30% of tasks | Capability | One-only (B), unverified |

## Why the numbers differ

The figures run from 2.5% to 80%. They do not really conflict. They count different things.

1. **Exposure is not automation.** Most big numbers say AI could *touch* a task. The studies that
   split help from replacement (Goldman Sachs, the IMF, Anthropic) find more help than
   replacement.
2. **Tasks are not jobs.** A job is a bundle of tasks. Almost every job has some exposed tasks;
   very few have all of them. When the OECD redid Frey and Osborne task by task, 47% of jobs
   became 9%.
3. **The cut-off decides the headline.** The same OpenAI data gives 80% of workers at "10% of
   tasks exposed" and 19% at "half of tasks". Goldman's rule that a job is replaced at 50%
   exposure turns "two-thirds of jobs exposed" into 7% substituted.
4. **The unit changes.** Iceberg counts wages, McKinsey counts hours, Goldman counts jobs, OpenAI
   counts workers. Microsoft warns that its own share swings from about 0% to about 100% on the
   cut-off alone.
5. **Who rates matters.** People, GPT-4, experts, workers and chat logs all rate differently.
   Brookings' 30% is higher than OpenAI's 19% mainly because Brookings used GPT-4's ratings, while
   OpenAI's headline used its human raters (see below).
6. **Possible is not used, and used is not paid for.** What AI could do runs far above what people
   use it for. Anthropic finds Claude covers 33% of computer and maths tasks, against 94% judged
   possible. Acemoglu and Svanberg argue only a fraction of what is possible pays off.
7. **What is left out.** Iceberg leaves out robots, so physical work counts as unexposed. McKinsey
   counts robots, which is part of why it is the highest current figure.
8. **Agents move fast.** The Remote Labor Index went from 2.5% to 15.8% in about eight months.
   Every figure is a snapshot.

## What has actually happened to jobs so far

- **No broad rise in unemployment.** Anthropic (Mar 2026) finds "no systematic increase in
  unemployment" for highly exposed workers since late 2022. Stanford's Canaries paper finds no
  economy-wide job loss either.
- **Fewer young people hired.** Workers aged 22 to 25 in the most AI-exposed jobs are now 19%
  behind where they would be had they kept pace with peers in less-exposed jobs (Stanford, June
  2026 data).
  - The figure has grown. Earlier versions said 13% (July 2025 data) and 16% (September 2025
    data), on a slightly different measure. The paper itself states all three.
  - The gap comes mostly from less hiring, not from layoffs.
  - The authors call it descriptive, not proof that AI caused it.
- **Anthropic sees a weaker version of the same signal.** Young workers find jobs in exposed fields
  about 14% less often than in 2022. The authors say this is barely significant and has other
  possible explanations.

## Agreement and disagreement

### Where the two researchers agree, and the source backs them

- The Iceberg Index is the most likely study. Its 11.7% is a share of wage value, not of jobs.
- GPTs are GPTs: 80% and 19% of workers, O*NET 27.2, 1,016 occupations, 19,265 tasks.
- WORKBank: 46.1% of tasks, H3 (equal partnership) top in 47 of 104 occupations (45.2%), 26.9%
  worker and expert agreement.
- Goldman Sachs: 7% substituted, 63% helped, 30% untouched, on a 50% rule.
- Frey and Osborne 47%; the Remote Labor Index 2.5% to 15.8%; the Delegation Divide 35.2% and
  2.5%; the ILO 1 in 4 and 3.3%; Anthropic's 36% and 57/43 split.
- The overall reading: exposure is not job loss, and the real job effect so far is in hiring of
  young workers.

### Where they disagreed, and how it was settled

| Point | A said | B said | What the source shows |
|---|---|---|---|
| McKinsey's number | "57% to 70% of work hours" | "44% by agents (57% with robots)" | Not really a conflict. The Nov 2025 US report says 57% of hours, made of about 44% agents and 13% robots (trade press report of the exhibit; McKinsey's own site timed out). A's 60% to 70% is McKinsey's separate 2023 report. The 44% agents and 14% robots that A mentions is the Europe edition, which totals 58%. |
| McKinsey's "40% of jobs" | Not mentioned | Roles with the highest potential are about 40% of jobs | B's reading is confirmed by the same trade report. It is a share of jobs in high-potential roles, not jobs automated. |
| Brookings' 30% vs OpenAI's 19% | Measure not confirmed | Probably a broader measure that counts software (unconfirmed) | Neither was right. Brookings says it used GPT-4's ratings on a "midrange" measure. OpenAI's 19% uses the β measure with its human raters as the main result. The gap is mostly GPT-4 versus human raters. B's "broader measure" guess is not supported. |
| Canaries' first figure | 13% | 16% | Both right. The Aug 2026 paper says earlier versions headlined 13% (July 2025 data) and 16% (September 2025 data). The current headline is 19%. |
| Iceberg and physical work | "Digital work only" | "Excludes robotics" | Both right. The report says physical robotics is left out for lack of adoption data. |
| Iceberg's tool-to-skill matching | "Done by an LLM" | "An LLM decides" | Partly. A language model proposes the matches, and people review them by hand. |
| GDPval score | 40.6% (GPT-5) to 49% (Claude Opus 4.1) | "Just under half" | B's wording is confirmed. A's exact figures were not found on the pages re-opened. |
| Acemoglu's productivity figure | Not covered | Under 0.71% | The abstract says under 0.66%, and under 0.53% after an adjustment. 0.71% was not found. |

### What only one researcher found

- **Only A:** McKinsey 2023 (snippet), the BLS exposure categories (re-checked), Coface (re-checked),
  "Who Counts as Exposed?", Webb, Brynjolfsson 2018, and Iceberg's "about 16% of tasks" (re-checked
  in the report).
- **Only B:** Cohere's agent-tool study, "Who Delegates to AI?", TheAgentCompany, Acemoglu,
  Svanberg, and McKinsey's "40% of jobs" in high-potential roles.

These are kept and flagged in the table, not dropped and not trusted.

## What could not be confirmed

- **McKinsey's report itself.** mckinsey.com timed out for the page and refused the PDF. The 57%
  is confirmed by Fortune and others. The 44% and 13% split rests on one trade article.
- **Whether McKinsey uses O*NET.** No source re-opened says so.
- **The BLS share of workers in each category.** It sits in a spreadsheet; bls.gov refused a
  direct download.
- **OECD 9%, Felten, Webb, Brynjolfsson 2018, McKinsey 2023, Svanberg and TheAgentCompany.** All
  rest on snippets or memory, for both researchers.
- **Acemoglu's breakdown** (about 20% of tasks exposed, 23% of those worth automating). The 4.6%
  is confirmed only by news coverage.
- **Frey and Osborne's 70 hand-labelled occupations.** From memory; the abstract confirms only 702
  occupations and a "Gaussian process classifier".
- **WORKBank's "16 of 104 occupations" rated mostly agent-alone by experts** (B only), and
  **Anthropic's "4% use AI for three quarters of tasks"** (not in the abstract re-opened).
- **The Remote Labor Index's "more than quadrupled" quote** (B). 2.5% to 15.8% is about six
  times, so that wording is not used here.

## Proposed catalog question

None of the current questions covers this. The closest are `q-ai-layoffs-pay-off` (do firms that
replace staff with AI save money?) and `q-measure-real-work` (how do you measure whether AI helps
with real work?). This question sits beside them, under the adoption theme.

Proposed wording, for Omar to choose from. No vault note was written.

1. **"What share of US jobs can AI agents do on their own today?"** (recommended)
   - Body: *Studies built on the government's job and task data give anything from 2% to 80%.
     Which number answers what, and why do they differ so much?*
   - Theme: `t-adoption`. Depends on `q-measure-real-work`, because the answer rests on measuring
     what AI does at real work.
   - Search terms: `percent of jobs ai can automate`, `iceberg index mit`, `onet ai exposure`.
2. **"Is AI taking jobs yet, or only tasks?"**
   - Body: *Exposure studies say most jobs have tasks AI could do. Payroll data so far shows
     fewer young people hired, not mass layoffs.*
   - This one is about outcomes, so `q-ai-layoffs-pay-off` could depend on it.

Option 1 matches the owner's own question. Option 2 is the better follow-up once the first is
answered.
