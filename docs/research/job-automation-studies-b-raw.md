# Raw findings: studies that estimate how much work AI can do (researcher B)

These are the notes behind `job-automation-studies-b.md`, the question being: "What percent of roles
(jobs) can AI agents automate?" I collected them between 30 Nov and 1 Dec 2026.

How each source was read:

- **Fetched**: I opened the page or PDF and read the passage myself. Quotes marked this way are
  copied from it.
- **Snippet**: I only saw a search result snippet or another site's summary. The numbers are
  probably right, but nobody should quote them without opening the source.
- **Secondary**: the primary page would not load, so I took the numbers from news or law-firm
  write-ups that quote it.

There are 24 numbered sources. Item 4 updates item 3, so the design doc counts them as 23
studies.

Some short forms recur below:

- **O*NET** is the US Labor Department's occupation database. Each occupation has task statements,
  and those tasks roll up into "detailed work activities" (DWAs) and "intermediate work activities"
  (IWAs).
- **OEWS** (formerly OES) is the BLS count of employment and wages by occupation.
- **ESCO** is the EU's skills and occupations list. **ISCO** is the international occupation code
  list.

---

## 1. Eloundou, Manning, Mishkin, Rock: "GPTs are GPTs" (OpenAI, OpenResearch, UPenn)

- URL: https://arxiv.org/abs/2303.10130. v1 is dated 17 Mar 2023 and v5 21 Aug 2023. A journal
  version in *Science* (2024) is from memory and was not checked.
- **Fetched**: the abstract page and PDF pages 1 to 8.
- Data: O*NET 27.2, with 1,016 occupations, 19,265 tasks and 2,087 DWAs. Employment and wages come
  from BLS OES 2020/2021.
- Rubric, applied to each task and DWA:
  - **E0**: no exposure.
  - **E1**: direct exposure. Using ChatGPT or GPT-4 alone cuts the time a human needs for the task by
    at least 50%, at equal quality.
  - **E2**: exposed only through extra software built on the LLM.
  - **E3** (image capabilities) is folded into E2.
- The paper builds three measures from the rubric:
  - α = E1, the lower bound.
  - β = E1 + 0.5 × E2.
  - ζ = E1 + E2, the upper bound.
- Raters were human annotators familiar with LLMs, plus GPT-4 using the same rubric. GPT-4 agreed
  with the humans 80.8% of the time on α, 65.6% on β and 82.1% on ζ.
- Tasks roll up to an occupation as a weighted share, with core tasks counted twice.
- Quotes from the abstract and introduction:
  - "around 80% of the U.S. workforce could have at least 10% of their work tasks affected by the
    introduction of LLMs, while approximately 19% of workers may see at least 50% of their tasks
    impacted."
  - "about 15% of all worker tasks in the US could be completed significantly faster at the same
    level of quality" with the LLM alone.
  - "When incorporating software and tooling built on top of LLMs, this share increases to between
    47 and 56% of all tasks."
- The paper's own caveats:
  - It measures exposure "without distinguishing between labor-augmenting or labor-displacing
    effects".
  - "We do not make predictions about the development or adoption timeline".
  - The 50% time threshold is "somewhat arbitrary".
- Type: exposure to LLMs in general. Not specific to agents. Not a measure of automation.

## 2. Goldman Sachs: Hatzius, Briggs, Kodnani, Pierdomenico, "The Potentially Large Effects of Artificial Intelligence on Economic Growth (Briggs/Kodnani)"

- Global Economics Analyst, 26 Mar 2023.
- **Fetched**: PDF pages 1 to 11, from a public copy.
- Data:
  - O*NET task content for more than 900 US occupations and ESCO for more than 2,000 European ones.
  - 13 of O*NET's 39 work activities are marked as exposed to AI.
  - AI is assumed able to do activities up to difficulty level 4 on O*NET's 7-point scale.
- Method:
  - Each occupation gets an average weighted by importance and complexity.
  - Outdoor and physical occupations are set to zero.
  - Results are weighted by OEWS employment.
  - Europe uses ISCO and the Eurostat Labour Force Survey.
- Quotes:
  - "roughly two-thirds of current jobs are exposed to some degree of AI automation"
  - "generative AI could substitute up to one-fourth of current work"
  - "the equivalent of 300mn full-time jobs" exposed globally
  - "18% of work globally" could be automated
- Most exposed occupations have "a significant—but partial—share of their workload (25-50%)".
  Share of work exposed by sector: office and administrative 46%, legal 44%, construction 6%,
  maintenance 4%.
- Rule of thumb, applied per occupation:
  - 50% or more exposed: likely substitution.
  - 10–49%: complemented.
  - 0–9%: unaffected.
  - Result: "7% of current US employment being substituted by AI, 63% being complemented, and 30%
    being unaffected."
- Range across scenarios: 15–35% of work.
- Macro estimates: US labour productivity growth up "just under 1½pp" a year over ten years, and
  global GDP up 7%.
- Type: automation potential (labour saving) for generative AI. Not specific to agents.

## 3. Anthropic: Handa, Tamkin, McCain, Huang, Durmus et al., "Which Economic Tasks are Performed with AI? Evidence from Millions of Claude Conversations"

- URL: https://arxiv.org/abs/2503.04761. Released 10–11 Feb 2025 as the first Anthropic Economic
  Index report.
- **Fetched**: the abstract and the method sections.
- Data: about 4M Claude.ai Free and Pro conversations from Dec 2024 to Jan 2025, with about 1M used
  in each analysis.
- Method:
  - Clio, Anthropic's privacy-preserving tool, assigns each conversation to an O*NET task. It works
    down a tree of 12, then 474, then 19,530 tasks.
  - Tasks with fewer than 15 conversations or fewer than 5 accounts are dropped.
  - Accuracy against human checks was 95%, 91% and 86% at the three levels.
- Findings:
  - About 36% of occupations use AI for at least 25% of their tasks.
  - About 4% use it for at least 75% of their tasks.
  - 57% of use is augmentation (iterating on a task, learning, checking work) and 43% is automation
    (directive, feedback loop).
  - Computer and mathematical occupations account for about 37% of usage.
  - Use peaks in the upper wage quartile.
- Limitations the authors give:
  - One platform.
  - Classification noise.
  - No measure of how complex a task is.
  - O*NET is static and US-centred.
  - Use does not equal displacement.
- Type: observed use of a chat assistant. It is not a capability measure.

## 4. Anthropic Economic Index, January 2026 report

- URL: https://www.anthropic.com/research/anthropic-economic-index-january-2026-report
- **Snippet only.**
- On Claude.ai, 52% of use was augmented and 45% automated, from November 2025 data.
- Automation still dominates first-party API traffic.
- The top ten tasks make up 24% of conversations.

## 5. Anthropic: Massenkoff, McCrory, "Labor market impacts of AI: A new measure and early evidence"

- URL: https://www.anthropic.com/research/labor-market-impacts, dated 5 Mar 2026.
- **Fetched.**
- Method:
  - "Observed exposure" combines Eloundou's β capability scores with Claude usage data from August
    and November 2025.
  - Automated use counts fully and augmented use counts half.
  - Coverage is weighted by time and rolled up to about 800 occupations.
  - Outcomes come from BLS projections and the CPS (the Current Population Survey).
- Findings:
  - 97% of observed use falls on tasks with β of 0.5 or 1.
  - Computer and math tasks are 33% covered.
  - Computer Programmers have 75% coverage and Data Entry Keyers 67%.
  - 30% of workers are in occupations with zero coverage.
  - Each 10 points more coverage goes with a BLS growth projection 0.6 points lower.
  - There is no systematic rise in unemployment in exposed occupations.
  - Workers aged 22–25 in exposed jobs find work about 14% less often. The authors call this
    "suggestive".
- Limitations: β is from 2023, the usage is Claude's only, and many judgment calls went into it.

## 6. Microsoft Research: Tomlinson, Jaffe, Wang, Counts, Suri, "Working with AI: Measuring the Applicability of Generative AI to Occupations"

- URL: https://arxiv.org/abs/2507.07935. v1 is dated 10 Jul 2025; the latest version seen was 23 Oct
  2026.
- **Fetched.**
- Data:
  - About 200k anonymised US Bing Copilot conversations from Jan to Sep 2024.
  - O*NET 29.0 at the IWA level, 332 IWAs in all.
  - GPT-4o labels two things separately: what the user wanted help with, and what the AI itself did.
- Method:
  - The "AI applicability score" combines coverage (an IWA counts when it holds at least 0.05% of
    activity), the completion rate and the scope of impact.
  - Each occupation is weighted by O*NET relevance.
  - It covers BLS OEWS 2023, 785 SOC occupation codes (the US Standard Occupational Classification)
    and 149.8M workers.
- Findings:
  - Highest groups: Media and Communication Workers 0.38, Sales Representatives (Services) 0.35,
    Information and Record Clerks 0.33.
  - Lowest: Forest and Conservation Workers 0.03.
  - Correlation with Eloundou is r = 0.73; with wages, r = 0.13.
- The authors say reading the scores as job loss "would be a mistake".
- Limitations:
  - Data from 2024 and from one platform.
  - Human–model agreement is low (Cohen's κ ≈ 0.40).
  - Scores are proxies.
- Type: applicability, a measure of exposure from use. Not specific to agents.

## 7. Stanford: Shao, Zope, Jiang, Pei, Nguyen, Brynjolfsson, Yang, "Future of Work with AI Agents: Auditing Automation and Augmentation Potential across the U.S. Workforce" (WORKBank)

- URL: https://arxiv.org/abs/2506.06576. v2 is dated 11 Jun 2025 and v3 1 Feb 2026. Site:
  https://futureofwork.saltlab.stanford.edu
- **Fetched** (v2).
- Data:
  - O*NET 29.2, filtered to computer-based tasks done at least monthly: 2,131 tasks in 287
    occupations.
  - A survey of 1,500 workers in 104 occupations, run Jan to May 2025, covering 844 tasks.
  - 52 AI experts rated what agents can do. Their agreement was Krippendorff α of 0.539 and 0.511.
- Scales:
  - Automation desire, rated 1 to 5.
  - The Human Agency Scale (HAS), from H1 (the agent does it alone) to H5 (a human is essential).
- Tasks fall into four zones: Green Light, Red Light, R&D Opportunity and Low Priority.
- Findings:
  - Workers want automation (a score above 3) for 46.1% of tasks.
  - H3, an equal partnership, is the most common level in 47 of 104 occupations (45.2%).
  - Experts rate only 16 occupations as mostly H1.
  - About 41% of the matches between Y Combinator companies and tasks land in the Low Priority or Red
    Light zones.
  - The ten occupations most wanting automation account for only 1.26% of Claude usage.
- Limitations:
  - O*NET misses new tasks.
  - Worker judgments may be wrong.
  - Only 104 of the 287 occupations were surveyed.
  - It is a snapshot of early 2025.
- Type: specific to agents. It measures what workers want and what experts think is feasible. It
  gives no single "percent of jobs".

## 8. MIT and Oak Ridge National Laboratory: Chopra, Raskar, Balaprakash et al., "The Iceberg Index: Measuring Skills-centered Exposure in the AI Economy" (Project Iceberg)

- URL: https://arxiv.org/abs/2510.25137. v1 is dated 29 Oct 2025 and v2 26 Nov 2025. FAQ:
  https://iceberg.mit.edu/faq_index.pdf
- **Fetched**: the abstract, the HTML paper and the FAQ PDF.
- Data:
  - O*NET for 923 occupations (skills, abilities, knowledge) and more than 32,000 skills.
  - BLS OEWS 2024 for about 134M workers, and the American Community Survey (ACS) for 151M workers
    in about 3,000 counties.
  - More than 13,000 AI tools drawn from MCP servers, Zapier and OpenTools.
- Method:
  - An LLM, using in-context learning, judges which skills each tool can perform. A skill counts as
    "automatable if tools exist that language models can use to perform relevant tasks".
  - Each skill is weighted by its importance, whether it can be automated and how common it is.
    These weights are turned into wage value.
  - Workers are simulated as agents ("Large Population Models").
- Findings:
  - **Surface Index**: 2.2% of wage value, about $211B, mostly in tech jobs.
  - **Iceberg Index**: 11.7% of wage value, about $1.2T, spread across administrative, finance and
    professional services.
  - Traditional economic indicators explain less than 5% of the variation.
- The FAQ quotes that matter:
  - "a score of 12% means AI overlaps with skills representing 12% of that occupation's wage value,
    not 12% of jobs"
  - "It does not estimate job loss"
  - "Can a high exposure score be interpreted as automation? No."
- Press framing (**snippet**):
  - Fortune, 27 Nov 2025, headlined it as "AI can already replace nearly 12% of the U.S.
    workforce".
  - PC Gamer and Heise ran similar framing.
  - The FAQ contradicts this reading.
- Limitations:
  - It measures technical overlap only.
  - Its validation is correlational.
  - It calls itself both an upper bound and conservative.
  - Robotics is excluded.
  - It is not peer reviewed.
  - I found no independent critique.
- Type: tools and agents. It measures exposure as a share of wage value, not a share of jobs.

## 9. McKinsey Global Institute: "Agents, robots, and us: Skill partnerships in the age of AI"

- November 2025.
- **Secondary**: the McKinsey page and PDF timed out. The numbers come from Fortune,
  roboticsandautomationnews.com and a Lewis Silkin summary.
- Findings:
  - "currently demonstrated technologies could, in theory, automate activities accounting for about
    57 percent of US work hours today". Of that, 44% is from agents and 13% from robots.
  - About 800 occupations are sorted into 7 types.
  - Roles with the highest automation potential "make up about 40 percent of total jobs".
  - More than 70% of skills are used in both automatable and non-automatable work.
  - About $2.9T a year of US economic value by 2030.
- The report says this is "not a forecast of job losses".
- The data source is not confirmed. McKinsey's older work used O*NET and BLS.
- The Europe follow-up (May 2026, **snippet**) gives 58% of hours (44% agents, 14% robots), and
  splits employment into 31% people-centric, 27% hybrid and 42% potentially AI-centric.
- Type: technical automation potential, counting agents and robots. Measured in hours.

## 10. IMF: Cazzaniga, Jaumotte, Li, Melina, Panton, Pizzinelli, Rockall, Tavares, "Gen-AI: Artificial Intelligence and the Future of Work"

- Staff Discussion Note SDN/2024/001, January 2024.
- **Fetched**: PDF pages 2 to 6.
- Quotes:
  - "almost 40 percent of global employment is exposed to AI"
  - About 60% in advanced economies, 40% in emerging markets and 26% in low-income countries.
  - Of the exposed jobs in advanced economies, "about half may be negatively affected by AI, while
    the rest could benefit from enhanced productivity".
- Method: Felten et al.'s AI Occupational Exposure index (AIOE, built on O*NET abilities) plus a
  complementarity index from Pizzinelli et al. (2023). I did not read the method section, so the
  cut-offs and the mapping to country data are not recorded here.
- Type: exposure, split into complement and substitute. AI in general.

## 11. ILO Working Paper 140: Gmyrek, Berg, Kamiński, Konopczyński, Ładna, Nafradi, Rosłaniec, Troszyński, "Generative AI and Jobs: A Refined Global Index of Occupational Exposure"

- URL: https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure,
  dated 20 May 2025.
- **Fetched**: the publication page.
- Data:
  - 29,753 tasks from Poland's occupation classification, mapped to ISCO-08.
  - A survey of 1,640 workers, giving 52,558 ratings on 2,861 tasks.
  - Expert review rounds, plus an AI model that predicts scores.
- Findings:
  - One in four workers worldwide is in an occupation with some GenAI exposure.
  - 3.3% of global employment is in the highest-exposure group (women 4.7%, men 2.4%).
  - Exposure is 11% in low-income countries and 34% in high-income countries.
  - "transformation of jobs is the most likely impact of GenAI".
- The 2023 ILO study (Gmyrek, Berg, Bescond) was not fetched.
- Type: exposure. Not O*NET-based. Generative AI.

## 12. Brookings: Kinder, Briggs, Muro, Liu, "Generative AI, the American worker, and the future of work"

- URL: https://www.brookings.edu/articles/generative-ai-the-american-worker-and-the-future-of-work/,
  dated 10 Oct 2024.
- **Fetched.**
- Built on OpenAI's (Eloundou) data for 1,016 occupations.
- Quotes:
  - "more than 30% of all workers could see at least 50% of their occupation's tasks disrupted by
    generative AI"
  - "some 85% of workers could see at least 10% of their work tasks impacted"
  - Exposure "doesn't necessarily mean the job will be lost".
- Type: exposure. It re-analyses Eloundou.

## 13. Frey and Osborne: "The Future of Employment: How susceptible are jobs to computerisation?"

- Oxford Martin School working paper, 17 Sep 2013. A later journal version (*Technological
  Forecasting and Social Change*, 2017) is from memory and was not checked.
- **Fetched**: the landing page and PDF pages 1 to 2 (the abstract and introduction).
- Abstract quotes:
  - "estimate the probability of computerisation for 702 detailed occupations, using a Gaussian
    process classifier"
  - "about 47 percent of total US employment is at risk"
- Method (**from memory of how the paper is usually described; not confirmed in the PDF**):
  - A workshop hand-labelled 70 occupations as automatable or not.
  - Nine O*NET variables stand in for three "engineering bottlenecks": perception and manipulation,
    creative intelligence, and social intelligence.
  - A classifier extends the labels to all 702 occupations.
  - "High risk" means a probability of 0.7 or more, over a horizon of perhaps a decade or two.
- Criticism: Arntz et al. (OECD 2016) say that scoring whole occupations, not tasks, overstates the
  risk.
- Type: whole-occupation automation probability. Pre-LLM (machine learning and robotics).

## 14. OECD: Arntz, Gregory, Zierahn, "The Risk of Automation for Jobs in OECD Countries: A Comparative Analysis"

- OECD Social, Employment and Migration Working Paper 189, 2016.
- **Snippet.**
- Task-based, using individual-level data from PIAAC (the OECD's survey of adult skills) for 21
  countries.
- About 9% of jobs are automatable on average, ranging from 6% in Korea to 12% in Austria.
- It is a direct critique of Frey and Osborne's occupation-level method.
- Type: automation (pre-LLM).

## 15. Felten, Raj, Seamans: AI Occupational Exposure (AIOE)

- *Strategic Management Journal*, 2021. A 2023 SSRN paper (4414065) covers language models.
- **Snippet.**
- Links 10 AI applications to O*NET's 52 abilities, then rolls them up to occupations.
- The IMF uses it (confirmed in the IMF note).
- From memory, not checked: the applications come from the EFF AI Progress Measurement, the
  links were crowd-rated, and the 2023 update ranks telemarketers and post-secondary teachers
  among the most exposed.
- Type: exposure.

## 16. Acemoglu: "The Simple Macroeconomics of AI"

- NBER Working Paper 32487, 2024; *Economic Policy*, 2025.
- **Snippet.**
- About 20% of US tasks are exposed (from Eloundou). Only about 23% of those are cost-effective to
  automate (from Svanberg et al.). So about 4.6% of tasks are affected over ten years.
- Total factor productivity rises by no more than about 0.53–0.71% over ten years.
- This is the main critique: exposure is not the same as profitable automation.
- Type: a macroeconomic model built on others' exposure numbers.

## 17. Svanberg, Li, Fleming, Goehring, Thompson (MIT and IBM): "Beyond AI Exposure: Which Tasks are Cost-Effective to Automate with Computer Vision?"

- January 2024.
- **Snippet.**
- Of wages paid for tasks that computer vision could do, only 23% would be economically attractive
  to automate at today's costs.
- Type: economic feasibility of automation. About computer vision, not LLMs.

## 18. Brynjolfsson, Chandar, Chen: "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence"

- Stanford Digital Economy Lab. August 2025, revised August 2026.
- **Fetched.**
- Uses ADP payroll records. Which exposure measures it uses was not recorded.
- Workers aged 22–25 in the most AI-exposed occupations saw employment fall by 19% relative to
  less-exposed peers in the revised version (16% in the first).
- From memory, not checked: older workers in the same jobs held steady.
- The authors call the work descriptive. There is no economy-wide displacement.
- Type: observed labour market outcomes. Not a capability estimate.

## 19. Remote Labor Index: Mazeika, Hendrycks, Wang et al. (Scale AI and the Center for AI Safety)

- URL: https://arxiv.org/abs/2510.26787, dated 30 Oct 2025.
- **Fetched**: the abstract, plus the CAIS blog of 1 Jul 2026.
- Real paid freelance projects across many sectors: about 240, per a secondary source.
- The best agent's "automation rate" at launch was 2.5% of projects done to a standard a client
  would accept.
- CAIS blog, July 2026 (**fetched**):
  - Fable 5 at 15.8%, Opus 4.8 at 8.3% and GPT-5.5 at 6.3%.
  - The top rate had "more than quadrupled in under eight months".
- Not O*NET-based. It is the closest direct measure of end-to-end agent automation of real paid
  work.
- Type: agent automation, measured directly.

## 20. OpenAI GDPval: Patwardhan et al.

- URL: https://arxiv.org/abs/2510.04374. The blog post is dated 25 Sep 2025.
- **Fetched.**
- Occupations: 44, from 9 US sectors that each contribute more than 5% of GDP. They were chosen
  with BLS May 2024 wage data, and each must be at least 60% non-physical tasks by O*NET.
- Tasks: 1,320 written by industry experts, with a 220-task gold set. Experts compare model and
  human work.
- Findings:
  - The best model, Claude Opus 4.1, was rated as good as or better than the expert in "just under
    half" of tasks.
  - Models are "roughly 100x faster and 100x cheaper", counting only inference time and API price.
- Caveats: the tasks are one-shot, and "most jobs are more than just a collection of tasks".
- Type: task-level capability. Not a share of jobs.

## 21. TheAgentCompany (Carnegie Mellon): Xu et al.

- URL: https://arxiv.org/abs/2412.14161, December 2024.
- **Snippet.**
- A simulated software company with about 175 tasks (the count is from memory, not checked).
- The best agent completed 30% of tasks on its own at the time of the 2025 update (34.4% with
  partial credit).
- No O*NET link or roll-up to jobs was found.
- Type: agent capability.

## 22. Cohere Labs: Munyikwa, Lund, Fadaee, Peppin, Euyang, "Automation's Early Footprint"

- Agentic Task Exposure (ATE) dataset, dated 3 Sep 2026.
- **Fetched.**
- About 696k tools from about 123k public MCP server listings, collected in May 2026 and matched
  to O*NET tasks.
- Findings:
  - About 2.6% of the tools carry out a work task from start to finish.
  - The matched tools cover about 15% of the O*NET work that software could do.
  - 419 of 923 occupations have no agent tool activity.
  - Correlation with earlier exposure scores is 0.54 across 178 occupations.
- Limitation: public directories only, so this is a lower bound.
- Type: deployed agent tooling. Coverage, not automation of jobs.

## 23. Espinal Maya, Jiménez Londoño: "The Delegation Divide"

- URL: https://arxiv.org/abs/2610.30752, dated 22 Oct 2026.
- **Fetched.**
- Method:
  - O*NET 30.2, 18,796 tasks, scored by two LLMs on a preregistered rubric. The two agreed at
    κ = 0.77, and agreement with humans on 300 tasks was κ = 0.85.
  - Mapped to 433 ISCO groups and weighted by ILOSTAT employment in 146 countries.
- Findings:
  - "35.2% of task time in world employment is at least partly delegable" in 2026.
  - Only 2.5% is fully delegable.
  - 22.5% in low-income countries against 48.7% in high-income countries.
  - Correlation with Eloundou is r = 0.93 and with Felten r = 0.89.
- Type: delegability to AI and agents. Measured as task time.

## 24. Lee, Cheon, Kim: "Who Delegates to AI? ..." (Agentic Adoption Index)

- URL: https://arxiv.org/abs/2608.20425, August/September 2026.
- **Fetched**: the abstract.
- About 888k agent "skill" files from GitHub matched to about 18k O*NET tasks.
- It gives no single headline percentage of jobs.
- Type: observed adoption of agent tooling by developers.

---

## Seen but not followed up

- arXiv 2510.22780, "How Do AI Agents Do Human Work?" (**snippet**; the full title was not
  checked): 287 computer-using occupations. It compares how agents and humans work, with no
  "percent of jobs".
- automat-able.com (**snippet**): a third-party site built on WORKBank.
- Webb (2020), "The Impact of Artificial Intelligence on the Labor Market", which matches patents to
  O*NET tasks: not checked.
- Pew Research (2023), "Which U.S. Workers Are More Exposed to AI on Their Jobs?", which uses O*NET
  work activities. Its figure of about 19% of workers in the most exposed jobs is from memory and
  was not checked.
- ILO 2023, "Generative AI and Jobs: A global analysis of potential effects on job quantity and
  quality": not fetched. The 2025 paper (item 11) replaces it.
