# Raw findings: studies that map AI onto government occupation data (researcher A)

Question from the catalog owner: "What percent of roles (jobs) can AI agents automate?" He
remembers a study built on US government data about occupations and their tasks (very likely
O*NET).

How to read this file:

- **F** means the page was fetched and read.
- **S** means it was seen only as a search-result snippet, or the page failed and only snippets
  came back.
- Quotes are copied from the source. Notes in square brackets are mine.
- Gathered 2026-11-30 to 2026-12-01.

## Fetch failures and workarounds

- mckinsey.com (both 2023 and 2025 reports, page and PDF): timed out three times. The McKinsey
  numbers rest on snippets only.
- imf.org: HTTP 429. The IMF note was read from a mirror PDF (wiki.ubc.ca).
- goldmansachs.com: HTTP 403. The Goldman Sachs note was read from a mirror PDF (ansa.it).
- WebFetch could not parse the Iceberg PDF or the Goldman Sachs PDF. Both were read page by page
  from the downloaded copy.

---

## 1. MIT / Oak Ridge National Laboratory: The Iceberg Index

- Title: "The Iceberg Index: Measuring Skills-centered Exposure in the AI Economy"
- Authors: Ayush Chopra, Santanu Bhattacharya, DeAndrea Salvador, Ayan Paul, Teddy Wright, Aditi
  Garg, Feroz Ahmad, Alice C. Schwarze, Ramesh Raskar, Prasanna Balaprakash. From MIT (Project
  Iceberg) and Oak Ridge National Laboratory, among others.
- Date: arXiv 2510.25137 v1 29 Oct 2025, v2 26 Nov 2025.
- URLs:
  - https://arxiv.org/abs/2510.25137 (F)
  - https://iceberg.mit.edu/report.pdf (F, pages 1–10 and 13–21)
- Data:
  - O*NET for 923 occupations: 41 work activities, 35 skills, 33 knowledge areas, each with an
    importance score (1–5) and a level (0–7). "32,000+ skills" across occupations.
  - BLS OEWS for employment and wages, about 134M wage workers.
  - ACS 5-year estimates, 151M workers across about 3,000 counties.
  - AI side: "over 13,000 production-ready AI tools from Model Context Protocol implementations
    ... Zapier ... OpenTools".
- Method:
  - An LLM (in-context learning) maps each tool to the skills in the BLS/O*NET taxonomy.
    It was calibrated on 600 training occupations with 300 held out, and the results were
    reviewed by hand.
  - "A skill is considered automatable if tools exist that language models can use to perform
    relevant tasks."
  - Each occupation's index is a sum over its skills of importance × automatability ×
    prevalence, giving 0–100%. Results are then aggregated by wage value.
  - Workers are simulated as agents in "Large Population Models" (AgentTorch) on the Frontier
    supercomputer at ORNL.
- Headline numbers (quoted):
  - Surface Index (visible tech adoption): 2.2% of wage value, "approximately $211 billion",
    about 1.9M tech workers.
  - Iceberg Index: "11.7%, approximately $1.2 trillion" of wage value, reaching administrative,
    financial and professional services; "fivefold larger" than the surface.
  - "current AI systems can technically perform approximately 16 percent of classified labor
    tasks".
- What it measures: technical exposure of skills, weighted by wages. It covers tool-using AI
  (MCP and agent tools), not only chat LLMs.
- The paper's own caveats:
  - "The Index captures technical exposure ... not displacement outcomes or adoption timelines".
  - It "does not predict job losses".
  - Wage weighting hides differences within an occupation.
  - It assumes skills transfer fully across settings, "establishing an upper bound".
  - It covers digital work only; robotics is excluded.
  - Validation is correlational: 85% recall on career transitions, and 69% agreement by state
    with the Anthropic Economic Index geographic data.
  - Anthropic provided API credits.
- Press framing: Fortune, 27 Nov 2025 (S), headline "MIT report: AI can already replace nearly
  12% of the US workforce",
  https://fortune.com/2025/11/27/mit-report-ai-can-already-replace-nearly-12-of-the-us-workforce/ [This overstates the result. The 11.7% is a share
  of wage value that is technically exposed, not a count of jobs.]

## 2. Stanford SALT lab: Future of Work with AI Agents (WORKBank)

- Title: "Future of Work with AI Agents: Auditing Automation and Augmentation Potential across the
  U.S. Workforce"
- Authors: Yijia Shao, Humishka Zope, Yucheng Jiang, Jiaxin Pei, David Nguyen, Erik Brynjolfsson,
  Diyi Yang.
- Date: arXiv 2506.06576 v2 11 Jun 2025 (F, HTML); v3 Feb 2026 (S).
- URLs:
  - https://arxiv.org/abs/2506.06576 (F)
  - https://futureofwork.saltlab.stanford.edu (S)
- Data:
  - O*NET 29.2: 18,796 tasks in 923 occupations, filtered to 2,131 computer-based tasks done at
    least monthly, in 287 occupations.
  - WORKBank: 844 tasks in 104 occupations.
  - Workers: 1,500 kept out of 1,676 recruited (Prolific, Upwork, LinkedIn), giving 7,016
    ratings.
  - Experts: 52 AI experts, at least two per task. Collected Jan–May 2025.
- Method:
  - Workers rate, on 5-point scales, how much they want each task automated and how much human
    involvement they want, on the Human Agency Scale (H1 = AI alone up to H5 = human essential).
  - Experts rate current capability and the feasible agency level.
  - Tasks are sorted into four zones: Automation "Green Light", "Red Light", "R&D Opportunity"
    and "Low Priority".
- Numbers (quoted or exact):
  - "For 46.1% of tasks, workers ... express a positive attitude" toward AI agent automation.
  - 69.38% of pro-automation answers give "freeing up time for high-value work" as the reason.
  - H3 (equal partnership) is the dominant desired level in 47 of 104 occupations.
  - Workers and experts give the same agency level on 26.9% of tasks.
  - 41.0% of Y Combinator AI companies map to the Low Priority or Red Light zones.
  - The 10 occupations with the most desire for automation make up 1.26% of Claude usage.
  - Inter-rater agreement (Krippendorff's α): 0.539 and 0.511.
- What it measures: worker desire and expert-rated capability for AI agents, task by task. It
  gives no single "share of jobs".
- Its own limits: O*NET misses new tasks; workers may misjudge AI; only 104 of 287 occupations
  were covered; capabilities as of early 2025.

## 3. OpenAI / University of Pennsylvania: "GPTs are GPTs"

- Title: "GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language
  Models"
- Authors: Tyna Eloundou, Sam Manning, Pamela Mishkin, Daniel Rock.
- Date: arXiv 2303.10130 v1 17 Mar 2023 to v5 21 Aug 2023.
- URLs:
  - https://arxiv.org/abs/2303.10130 (F)
  - https://ar5iv.labs.arxiv.org/html/2303.10130 (F)
  - https://openai.com/index/gpts-are-gpts/ (S)
- Journal version: published in Science as "GPTs are GPTs: Labor market impact potential of
  LLMs", 2024, doi 10.1126/science.adj0998. [Partly confirmed: the Brookings article (F) links
  that doi for the OpenAI data. I did not open the Science page itself.]
- Data:
  - O*NET 27.2: 1,016 occupations, 19,265 tasks, 2,087 detailed work activities (DWAs).
  - BLS OES 2020/2021 employment and wages.
- Method:
  - A rubric rates each task:
    - E0, no exposure;
    - E1, direct access to an LLM cuts the task's time by at least half at the same quality;
    - E2, needs extra software built on an LLM;
    - E3, needs image capabilities (merged into E2).
  - Measures: α = E1; β = E1 + 0.5·E2 (the main measure); ζ = E1 + E2.
  - Ratings came from human annotators and from GPT-4. Core tasks are weighted 2x.
- Headline numbers (quoted):
  - "around 80% of the U.S. workforce could have at least 10% of their work tasks affected by
    the introduction of LLMs".
  - "approximately 19% of workers may see at least 50% of their tasks impacted".
  - "about 15% of all worker tasks in the US could be completed significantly faster at the same
    level of quality".
  - With LLM-powered software, "between 47 and 56% of all tasks".
  - Human annotators put about 3% of workers above 50% exposure on LLM-only capability (α).
- What it measures: exposure (time savings), for LLMs in general. It explicitly does not say
  whether a task is augmented or displaced.
- Its own limits:
  - "subjectivity of the labeling";
  - GPT-4's ratings are sensitive to the rubric's wording;
  - the annotators are not occupationally diverse;
  - US only;
  - "technical feasibility does not guarantee labor productivity or automation outcomes" (S).

## 4. Anthropic Economic Index (first report)

- Title: "Which Economic Tasks are Performed with AI? Evidence from Millions of Claude
  Conversations"
- Authors: Kunal Handa, Alex Tamkin, Miles McCain, and others (15 authors).
- Date: blog 10 Feb 2025; arXiv 2503.04761, 11 Feb 2025.
- URLs:
  - https://www.anthropic.com/news/the-anthropic-economic-index (F)
  - https://arxiv.org/abs/2503.04761 (F)
- Data: over 4M Claude.ai conversations (Free and Pro), classified with Clio
  (privacy-preserving) and mapped to O*NET tasks.
- Numbers (quoted):
  - "roughly 36%" of occupations use AI for at least a quarter of their associated tasks.
  - "approximately 4% of occupations use it across three-quarters of their associated tasks".
  - 57% of use is augmentation and 43% automation.
- What it measures: observed usage (who uses Claude, for which tasks). It is not capability, and
  not jobs.
- Its own caveats: one platform; use may not be for work; not representative; software work is
  over-represented.
- Later reports (S):
  - Jan 2026, on Nov 2025 data: augmentation 52%, automation 45%; the top 10 tasks make up 24%
    of use.
    https://www.anthropic.com/research/anthropic-economic-index-january-2026-report
  - A Mar 2026 report: https://www.anthropic.com/research/economic-index-march-2026-report
  - A Sep 2025 geographic report, which the Iceberg paper cites.

## 5. Anthropic: Labor market impacts of AI, a new measure ("observed exposure")

- Title: "Labor market impacts of AI: A new measure and early evidence"
- Authors: Maxim Massenkoff, Peter McCrory.
- Date: 5 Mar 2026.
- URL: https://www.anthropic.com/research/labor-market-impacts (F)
- Method:
  - Start from tasks with Eloundou β > 0 (theoretically feasible).
  - A task counts as covered when work-related Claude usage of it exists; automated use counts
    fully and augmentative use counts half.
  - Weighted by task time, then by employment. Usage data from Aug and Nov 2025.
- Numbers:
  - 97% of the tasks seen in Claude usage were rated feasible.
  - Claude covers 33% of Computer and Math tasks, against 94% feasible by β.
  - Coverage by occupation: Computer Programmers 75%; Customer Service Representatives and Data
    Entry Keyers 67%.
  - About 30% of workers have zero coverage.
  - "no systematic increase in unemployment for highly exposed workers since late 2022".
  - Job-finding for people aged 22–25 entering exposed jobs is down about 14%, barely
    significant.
  - Each 10 more points of coverage goes with 0.6 points lower BLS projected employment growth.

## 6. Microsoft Research: Working with AI

- Title: "Working with AI: Measuring the Applicability of Generative AI to Occupations". v1, Jul
  2025, was titled "Measuring the Occupational Implications of Generative AI".
- Authors: Kiran Tomlinson, Sonia Jaffe, Will Wang, Scott Counts, Siddharth Suri.
- Date: arXiv 2507.07935 v1 Jul 2025, v6 Dec 2025. A NeurIPS poster (S).
- URL: https://arxiv.org/abs/2507.07935 (F, v6 HTML)
- Data:
  - About 200k anonymised US Bing Copilot conversations, Jan–Sep 2024: a 100k uniform sample
    plus 100k with thumbs-up/down feedback.
  - O*NET 29.0 intermediate work activities (IWAs).
  - 785 SOC occupations covering 149.8M workers (OEWS 2023).
- Method:
  - GPT-4o matches each conversation to IWAs twice: once for the user's goal, once for what the
    AI did.
  - An AI applicability score per occupation combines coverage, completion rate, scope (moderate
    or higher) and the activity's importance.
- Numbers:
  - Highest groups: Media and Communication Workers 0.38, Sales Representatives (Services) 0.35,
    Information and Record Clerks 0.33.
  - Lowest: Forest and Conservation Workers 0.03.
  - Correlation with Eloundou's measure r = 0.73; with wages r = 0.13.
- Its own caveats:
  - Concluding automation or job loss from these scores "would be a mistake".
  - "relative comparisons are more meaningful than absolute".
  - Depending on the threshold, about 0% or about 100% of workers have half their tasks
    covered. So usage data cannot give a reliable "x% of tasks".

## 7. Frey & Osborne: The Future of Employment

- Title: "The Future of Employment: How susceptible are jobs to computerisation?"
- Authors: Carl Benedikt Frey, Michael A. Osborne. [The Oxford page showed "Maike Osborne"; the
  correct name is Michael.]
- Date: Oxford Martin School working paper, Sep 2013. Journal version in Technological
  Forecasting and Social Change, 2017. [The journal date is from memory; not confirmed here.]
- URLs:
  - https://www.oxfordmartin.ox.ac.uk/publications/the-future-of-employment (F, abstract page)
  - https://www.oxfordmartin.ox.ac.uk/downloads/academic/The_Future_of_Employment.pdf (S, not read)
  - Coelli & Borland: https://melbourneinstitute.unimelb.edu.au/__data/assets/pdf_file/0005/3197111/wp2019n10.pdf (S)
- Data: 702 occupations, 2010 O*NET, BLS employment.
- Method: Experts hand-labelled 70 occupations as automatable or not. A Gaussian process
  classifier predicted the rest.
  - [From memory, not confirmed here: the classifier used nine O*NET "bottleneck" variables
    (perception and manipulation, creativity, social intelligence); "high risk" means a
    probability above 0.7; the time frame is a decade or two.]
- Headline: "about 47 per cent of total US employment is at risk".
- Criticism (S):
  - It works at the level of whole occupations, which overstates risk because jobs inside an
    occupation differ (Arntz et al. 2016).
  - Coelli & Borland (Melbourne Institute, 2019) re-examined it and found it predicts poorly.
  - The authors themselves frame it as technical capability, not a forecast of job losses.
- Kind: automation probability for computerisation in general (machine learning and mobile
  robotics), written before LLMs.

## 8. OECD: Arntz, Gregory, Zierahn

- Title: "The Risk of Automation for Jobs in OECD Countries: A Comparative Analysis"
- OECD Social, Employment and Migration Working Paper No. 189, 2016. (S)
- URL: https://oecd-ilibrary.org/the-risk-of-automation-for-jobs-in-oecd-countries_5jlz9h56dvq7.pdf (S, not read)
- Data: PIAAC survey of adult skills (what individual workers actually do), 21 OECD countries.
- Method: the task-based approach, applied to individual workers rather than whole occupations.
- Headline: 9% of jobs automatable on average, from 6% (Korea) to 12% (Austria). The authors
  warn the figure "must not be equated with actual or expected employment losses".
- Kind: automation, pre-LLM.

## 9. Goldman Sachs: The Potentially Large Effects of AI on Economic Growth

- Title: "The Potentially Large Effects of Artificial Intelligence on Economic Growth (Briggs /
  Kodnani)", Global Economics Analyst.
- Authors: Jan Hatzius, Joseph Briggs, Devesh Kodnani, Giovanni Pierdomenico.
- Date: 26 Mar 2023.
- URLs:
  - https://ansa.it/documents/1680080409454_ert.pdf (mirror PDF; F, pages 1–10)
  - https://www.goldmansachs.com/insights/articles/generative-ai-could-raise-global-gdp-by-7-percent
    (Goldman's summary page; returned 403)
- Data:
  - O*NET task content for more than 900 US occupations.
  - European ESCO for more than 2,000 occupations.
  - Weighted by OEWS; the Euro Area via ISCO and the Labour Force Survey.
- Method:
  - 13 of 39 O*NET work activities are classed as exposed to AI.
  - AI is assumed to handle tasks up to difficulty level 4 on O*NET's 7-point scale.
  - Weighted by importance and complexity.
  - Outdoor and physical-labour jobs are excluded.
- Headline numbers (quoted):
  - "roughly two-thirds of current jobs are exposed to some degree of AI automation".
  - "generative AI could substitute up to one-fourth of current work".
  - "300mn full-time jobs" exposed globally.
  - Most exposed occupations have "a significant—but partial—share of their workload (25-50%)".
  - Office and administrative 46%, legal 44%, construction 6%, maintenance 4%.
  - "18% of work globally"; scenario range 15–35%.
  - "7% of current US employment being substituted by AI, 63% being complemented, and 30% being
    unaffected". Rules: 50% or more of workload exposed counts as substituted, 10–49% as
    complemented, 0–9% as unaffected.
  - 7% boost to global GDP; just under 1.5pp a year of US productivity growth. [The ten-year
    period is from memory, not confirmed here.]
- Kind: automation share of work, generative AI.

## 10. McKinsey 2023: The economic potential of generative AI

- McKinsey and Company, June 2023. (S only; the pages timed out.)
- URL: https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/the-economic-potential-of-generative-ai-the-next-productivity-frontier (timed out)
- "Current generative AI and other technologies have the potential to automate work activities
  that absorb 60 to 70 percent of employees' time today."
- Half of today's work activities could be automated between 2030 and 2060, midpoint around 2045.
- About 850 occupations; 63 use cases worth $2.6–4.4 trillion a year.
- [The count of about 2,100 detailed work activities is not confirmed from a snippet.]
- Data: McKinsey's own model of work activities. [That it is built on O*NET activities and BLS
  employment is from memory, not confirmed here.]

## 11. McKinsey Global Institute 2025: Agents, robots, and us

- Title: "Agents, robots, and us: Skill partnerships in the age of AI". Nov 2025. (S only; pages
  timed out.)
- URLs:
  - https://www.mckinsey.com/mgi/our-research/agents-robots-and-us-skill-partnerships-in-the-age-of-ai (timed out)
  - European edition: https://www.mckinsey.com/mgi/our-research/agents-robots-and-us-how-ai-reshapes-work-and-skills-in-Europe (S)
  - Press: https://fortune.com/2025/11/25/why-ai-wont-take-your-job-partnership-agents-robots-mckinsey/ (S)
- "about 57 percent of current US work hours" could in theory be automated with technology that
  exists today; "not a forecast of job losses".
- More than 70% of skills are used in both automatable and non-automatable work.
- About $2.9 trillion a year in US economic value by 2030 (midpoint).
- [Split by agents and robots: the European edition gives 44% agents plus 14% robots (58%). The
  US split is not confirmed. About 800 occupations, also from the European edition.]
- Kind: theoretical automation of work hours, explicitly split between AI agents (software) and
  robots.

## 12. IMF: Gen-AI and the Future of Work

- Title: "Gen-AI: Artificial Intelligence and the Future of Work", Staff Discussion Note
  SDN/2024/001.
- Authors: Mauro Cazzaniga, Florence Jaumotte, Longji Li, Giovanni Melina, Augustus J. Panton,
  Carlo Pizzinelli, Emma Rockall, Marina M. Tavares.
- Date: Jan 2024.
- URL: imf.org returned 429. Read from a mirror PDF,
  https://wiki.ubc.ca/images/b/bd/IMF_GenAI_Future_of_Work.pdf (F, pages 1–4).
- Method: Felten's AIOE exposure, plus Pizzinelli et al. 2023's complementarity index (built from
  O*NET work context and skills), mapped to ISCO.
- Numbers (quoted):
  - "Almost 40 percent of global employment is exposed to AI".
  - Advanced economies: "about 60 percent", of which "about half may be negatively affected".
  - Emerging markets 40%; low-income countries 26%.
  - Advanced economies split into 27% high exposure with high complementarity and 33% high
    exposure with low complementarity (S).
- Kind: exposure, with a complementarity split.

## 13. ILO: Generative AI and Jobs, a refined global index

- Title: "Generative AI and Jobs: A Refined Global Index of Occupational Exposure", ILO Working
  Paper 140.
- Authors: Paweł Gmyrek, Janine Berg, Karol Kamiński, Filip Konopczyński, Agnieszka Ładna, Balint
  Nafradi, Konrad Rosłaniec, Marek Troszyński.
- Date: 20 May 2025.
- URL: https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure (F)
- Data:
  - About 30,000 tasks (29,753) from the Polish occupational classification, mapped to ISCO-08.
  - A survey of 1,640 workers.
  - 52,558 data points on 2,861 tasks.
  - Expert Delphi rounds and an AI model predicting scores.
- Method: four exposure gradients. Updates the 2023 ILO index.
- Numbers (quoted):
  - "one in four workers are in an occupation with some GenAI exposure".
  - "3.3% of global employment falls into the highest exposure category" (women 4.7%, men 2.4%).
  - 11% in low-income versus 34% in high-income countries.
- Its view: most jobs will be transformed rather than made redundant.
- [The ILO uses ISCO, not O*NET. It is included because it is the international counterpart.]

## 14. Felten, Raj, Seamans: AI Occupational Exposure (AIOE)

- "Occupational, Industry, and Geographic Exposure to Artificial Intelligence: A Novel Dataset
  and Its Potential Uses", 2021. Often cited as Strategic Management Journal 2021. (S) [The
  journal is not confirmed here.]
- URL: none recovered; the paper was seen only as cited in other results.
- Method: links 10 AI applications to 52 O*NET abilities through a crowd-sourced survey (S).
  [From memory, not confirmed here: the 10 applications come from the EFF AI progress measures,
  and a 2023 update added an LLM-specific version.]
- Criticism (S): mostly captures cognitive content (an Esade 2026 working paper); a static score.
- Used by the IMF and by the BLS exposure categories.

## 15. Webb: The Impact of AI on the Labor Market

- Michael Webb, Stanford, 2019/2020. (S) Working paper dated May 2019:
  https://conference.nber.org/conf_papers/f123534/f123534.pdf (S, not read)
- Method: measures the overlap between verb-noun pairs in AI patents and the text of O*NET tasks.
- Finding: AI is aimed at high-skilled tasks, unlike robots and software.

## 16. Brynjolfsson, Mitchell, Rock: What Can Machines Learn

- "What Can Machines Learn and What Does It Mean for Occupations and the Economy?", AEA Papers and
  Proceedings 2018. (S)
- URL: https://www.aeaweb.org/doi/10.1257/pandp.20181019 (S)
- Method: a "suitability for machine learning" rubric applied to 2,069 detailed work activities,
  covering 18,156 tasks in 964 occupations. [From memory, not confirmed here: the rubric has 23
  questions and was answered by crowd workers.]
- Finding: most occupations have some tasks suited to machine learning; few occupations, if any,
  are fully suited.

## 17. Brookings: Generative AI, the American worker, and the future of work

- Authors: Molly Kinder, Xavier de Souza Briggs, Mark Muro, Sifan Liu. 10 Oct 2024.
- URL: https://www.brookings.edu/articles/generative-ai-the-american-worker-and-the-future-of-work/ (F)
- Data: task-level exposure estimates that OpenAI shared with Brookings (the Eloundou et al.
  ratings, linked to Science doi 10.1126/science.adj0998), aggregated to 1,016 O*NET occupations.
- Quotes:
  - "more than 30% of all workers could see at least 50% of their occupation's tasks disrupted by
    generative AI".
  - "some 85% of workers could see at least 10% of their work tasks impacted".
  - "Disrupted" means tasks where LLMs "can reduce the time to complete by 50% or more".
  - Exposure does "not predict—let alone determine—the nature of effects on workers"; it
    "doesn't necessarily mean the job will be lost".
- [This is a re-cut of the OpenAI data, not an independent estimate. The 30% differs from
  Eloundou's 19% because it uses a different exposure measure (likely ζ, which counts all
  LLM-powered software). I did not confirm which one.]

## 18. Stanford Digital Economy Lab: Canaries in the Coal Mine?

- Title: "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial
  Intelligence"
- Authors: Erik Brynjolfsson, Bharat Chandar, Ruyu Chen.
- URL: https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/ (F)
- Dates:
  - First version Aug 2025. Its 13% relative decline for ages 22–25 is cited in the Iceberg
    paper (F).
  - A response update in Feb 2026.
  - Revised 12 Aug 2026 with ADP data through June 2026.
- Data: ADP payroll records for millions of US workers.
- Exposure: "alternative measures of AI exposure". [The page does not name them. Snippets say the
  original used Eloundou et al. and the Anthropic Economic Index; not confirmed here.]
- Headline (revised): workers aged 22–25 in AI-exposed occupations are 19% below where they would
  be had they kept pace with less-exposed peers. Experienced workers show no such gap.
- Caveats: descriptive, not causal; the gap shrinks when controlling for education; some trends
  predate generative AI; it is stronger in ADP than in national surveys.
- Kind: observed employment outcomes, not exposure.

## 19. US Bureau of Labor Statistics: exposure categories in Employment Projections

- Page: BLS Employment Projections, "Super Intelligence (SI) exposure categories", last modified
  30 Nov 2026. (F, twice.)
- URL: https://www.bls.gov/emp/publications/ai-exposure-categories.htm (F)
- The page literally says "Super Intelligence or SI (also known as artificial intelligence or
  AI)".
- Method:
  - Combines five sources: Felten et al.; Eloundou et al.; Eisfeldt, Schubert, Taska and Zhang;
    Massenkoff and McCrory; Tomlinson et al.
  - Each is turned into percentile ranks, then a median "theoretical" and a median "observed"
    score.
  - These are clustered into four categories: Low, Moderate, High, Very high.
  - 831 occupations; 211 of the 4,155 occupation-source pairs were imputed.
- Caveats (quoted):
  - "Exposure does not imply job loss, productivity gains, automation probability, or wage
    effects".
  - The categories do "not distinguish ... automation versus augmentation".
- [The share of employment in each category is only in the XLSX download, which I did not open.]

## 20. The Delegation Divide (open index of AI-agent delegability)

- Title: "The Delegation Divide: An Open Index of AI-Agent Delegability across Occupations and
  Countries"
- Authors: Espinal Maya (Universidad Nacional de Colombia), Jiménez Londoño (EAFIT).
- Date: arXiv 2610.30752, 22 Oct 2026.
- URL: https://arxiv.org/abs/2610.30752 (F, abstract page)
- Data: all 18,796 O*NET 30.2 tasks; 433 ISCO groups; ILOSTAT employment for 146 countries.
- Method:
  - Two LLMs rate how far each task can be handed to an AI agent, on a preregistered rubric.
  - Agreement between the two models κ = 0.77; agreement with humans on 300 tasks κ = 0.85.
- Numbers:
  - About 35% of task time worldwide is at least partly delegable to agents in 2026.
  - About 2.5% is fully delegable.
  - 22.5% in low-income versus 48.7% in high-income countries.
- Kind: agent delegability (closest in wording to the owner's question). A new preprint from a
  small team, not yet peer reviewed.

## 21. Who Counts as Exposed? (open, re-estimable index)

- Title: "Who Counts as Exposed? Measurement Choices in an Open, Re-estimable Index of
  Occupational AI Exposure"
- Authors: Mouchel, Bouquet, Sheffi.
- Date: arXiv 2611.18168, 13 Nov 2026.
- URL: https://arxiv.org/abs/2611.18168 (F, abstract page)
- Method: seven open-weight models rate the 18,796 O*NET task-occupation pairs.
- Finding: design choices change who counts as exposed. Two examples are whether to credit
  software that has not been built yet, and whether to calibrate to Claude usage.

## 22. Coface and the Observatoire des Emplois Menacés et Émergents (OEM)

- Title: "From safe to exposed: how AI is redrawing the map of work"
- Author: Aurélien Duthoit (Coface), with the OEM. 1 Apr 2026. (F)
- URL: https://www.coface.com/news-economy-and-insights/from-safe-to-exposed-how-ai-is-redrawing-the-map-of-work (F)
- Data: O*NET's 923 occupations, with tasks broken into elementary actions and scored by explicit
  rules. Five phases of capability; the main scenario is agent-based AI.
- Numbers:
  - Deep change is defined as more than 30% of an occupation's tasks.
  - "approximately one in eight occupations" crosses that line.
  - Country exposure ranges from 12% of work content (Turkey) to nearly 20% (UK).
- Its own caveat: "deliberately rough and supply-side focused".

## 23. Benchmarks of real work (context, not O*NET mapping)

- **OpenAI GDPval** (Sep 2025; arXiv 2510.04374). (S) https://arxiv.org/abs/2510.04374,
  https://openai.com/index/gdpval
  - 1,320 tasks in 44 occupations, from the top 9 sectors by contribution to GDP, chosen using
    BLS data.
  - Expert graders found that GPT-5 (high) won or tied against industry experts 40.6% of the
    time, and Claude Opus 4.1 49%.
  - One-shot tasks only.
- **Remote Labor Index** (Scale AI and Center for AI Safety; arXiv 2510.26787, Oct 2025). (S)
  https://arxiv.org/abs/2510.26787
  - Real paid freelance projects.
  - The best agent fully automated 2.5% of them.
- **Remote Labor Index update**, Center for AI Safety, 1 Jul 2026. (F)
  https://safe.ai/blog/significant-increase-in-digital-labor-automation
  - Fable 5 15.8%, Opus 4.8 8.3%, GPT-5.5 6.3%, GPT-5.2 2.5%.
