# What percent of jobs can AI agents automate? (researcher B)

The question: **"What percent of roles (jobs) can AI agents automate?"** Omar remembers a study that
used US government occupation and task data (O*NET) to estimate it.

This doc lists the studies that answer some version of that question, explains why their numbers
differ so much, and ends with the most careful one-sentence answer the evidence supports. The
source notes, with each page marked fetched or snippet, are in `job-automation-studies-b-raw.md`.

## The short answer

**Almost no whole jobs can be fully automated by AI agents today, but most jobs contain some work
AI can speed up or take over.** Studies put that share at roughly 15% to 57% of tasks or work
hours, depending on what they count. Exposure, the measure most of them use, is not the same as job
loss.

This doc covers 23 studies. The raw notes number 24 sources because the January 2026 Anthropic
report is listed separately there; here it is folded into the February 2025 one it updates.

The numbers below are not in conflict. They answer different questions.

| What is being counted | Typical figure | Studies |
|---|---|---|
| Workers with *at least some* (10%+) of their tasks exposed | 70–85% | Eloundou 80%, Brookings 85%, Goldman 70% (63% complemented + 7% substituted) |
| Workers with *half or more* of their tasks exposed | 19–30%+ | Eloundou 19% (LLM alone), Brookings 30%+ |
| Share of employment "exposed" (global) | 25–40% | IMF ~40% (60% in rich countries), ILO 1 in 4 |
| Share of tasks or work hours AI could technically do | 15–57% | Eloundou 15% of tasks (LLM alone) to 47–56% (with software), Goldman ~25% of work, McKinsey 57% of hours (44% from agents) |
| Share of wage value whose skills overlap with existing AI tools (its authors say this is not automation) | 11.7% | Iceberg Index |
| Task time at least *partly* delegable to AI | ~35% | Delegation Divide 35.2% (48.7% in rich countries) |
| Occupations already *using* AI on a quarter of their tasks | ~36% | Anthropic Economic Index |
| Occupations using AI on *three quarters* of their tasks | ~4% | Anthropic Economic Index |
| Task time *fully* delegable | ~2.5% | Delegation Divide |
| Jobs where substitution is likely | 7–9% on the narrow rules; far higher on looser ones | Goldman 7% of US employment (its own 50% rule); OECD 9% (pre-LLM, not O*NET). Looser framings: McKinsey's high-potential roles are ~40% of jobs; IMF says about half of exposed jobs in rich countries may be hurt |
| Real freelance projects an agent completes to a client's standard | 2.5% (Oct 2025) → 15.8% (Jul 2026) | Remote Labor Index |
| Whole occupations "at high risk" (pre-LLM, one to two decades) | 47% | Frey and Osborne 2013 |

## Which study Omar probably means

Three candidates fit "a study that used O*NET to estimate what share of jobs AI can automate".

1. **MIT and Oak Ridge's Iceberg Index (Nov 2025).** This is the most likely, for three reasons:
   - It is about agents and AI tools, matching "AI agents".
   - It is built on O*NET skills and BLS employment for 923 occupations.
   - It was widely reported as "AI can already replace nearly 12% of the U.S. workforce" (Fortune,
     27 Nov 2025).

   Its own FAQ says that reading is wrong. The 11.7% is a share of *wage value* whose skills overlap
   with tools, "not 12% of jobs", and "It does not estimate job loss".
2. **OpenAI and UPenn's "GPTs are GPTs" (Eloundou et al., Mar 2023).** This is the best-known
   O*NET-based estimate: "80% of workers have 10% of tasks affected, 19% have half". It is about
   LLMs in general, not agents.
3. **Stanford's WORKBank (Shao et al., Jun 2025).** This is the O*NET study that is explicitly about
   *agents*. It asked workers which tasks they want automated and experts which ones agents can do.
   It gives no single "percent of jobs", which makes it less likely to be the number Omar recalls.
4. **McKinsey's "Agents, robots, and us" (Nov 2025).** It has the one headline that is explicitly
   about agents: 44% of US work hours from agents (57% with robots). I could not confirm from the
   report itself that it uses O*NET, and its unit is hours, not jobs.

One point cuts against the Iceberg pick. Omar recalled occupation and *task* data. Iceberg works
from O*NET *skills*, while Eloundou and WORKBank work from O*NET task statements.

If Omar remembers a single "X% of jobs" headline about agents, it was most likely the Iceberg Index
(11.7%). If he remembers "80%" or "19%", it was Eloundou. If he remembers a figure in the 40s or
50s about agents, it was McKinsey.

## The studies

Each entry gives what was counted, how, the headline numbers, the type of measure, and the
limitations. **Fetched** means I read the source. **Snippet** or **secondary** means I saw the
numbers only in a search result or a news write-up.

### O*NET-based capability estimates (what AI could do)

#### 1. "GPTs are GPTs", Eloundou, Manning, Mishkin, Rock (OpenAI, OpenResearch, UPenn), Mar 2023

[arXiv 2303.10130](https://arxiv.org/abs/2303.10130). **Fetched.**

- **Data**: O*NET 27.2, with 1,016 occupations, 19,265 tasks and 2,087 detailed work activities.
  Weighted by BLS employment.
- **Method**:
  - Human annotators and GPT-4 rated each task on one question: can an LLM cut the time to do it by
    half or more at the same quality?
  - **E1** means yes, with ChatGPT alone. **E2** means yes, but only with extra software built on
    the LLM.
  - Tasks roll up to occupations as a share, with core tasks counted twice.
- **Headlines**:
  - "around 80% of the U.S. workforce could have at least 10% of their work tasks affected"
  - "approximately 19% of workers may see at least 50% of their tasks impacted"
  - About 15% of all tasks are faster with the LLM alone, rising to "between 47 and 56% of all
    tasks" with software built on top of it.
- **Type**: exposure, for LLMs in general. The paper says it does not separate augmentation from
  displacement and does not predict timing.
- **Limits**:
  - The 50% time threshold is "somewhat arbitrary".
  - GPT-4 agreed with the humans only 65.6% of the time on the middle measure.
  - O*NET is a static list of tasks.

#### 2. Goldman Sachs, Hatzius, Briggs, Kodnani, Pierdomenico, Mar 2023

"The Potentially Large Effects of Artificial Intelligence on Economic Growth". **Fetched** (PDF).

- **Data**: O*NET for more than 900 US occupations and ESCO for more than 2,000 European ones.
  13 of O*NET's 39 work activities were marked as exposed.
- **Method**:
  - AI is assumed able to do work up to difficulty 4 of 7.
  - Each occupation's exposure is weighted by importance and complexity. Physical and outdoor work
    is set to zero.
  - Results are weighted by employment.
- **Headlines**:
  - "roughly two-thirds of current jobs are exposed to some degree of AI automation"
  - "generative AI could substitute up to one-fourth of current work"
  - "the equivalent of 300mn full-time jobs" worldwide
- **Rule of thumb for jobs**: an occupation 50% or more exposed is likely substituted; 10–49% is
  complemented. That gives "7% of current US employment being substituted by AI, 63% being
  complemented, and 30% being unaffected".
- **Type**: automation potential, for generative AI. The 50% cut-off is the authors' own assumption.
- **Limits**: the difficulty cut-off and the cut-offs between substituted, complemented and
  unaffected are judgment calls. The scenario range is 15–35% of work.

#### 3. Iceberg Index, Chopra, Raskar, Balaprakash et al. (MIT and Oak Ridge National Laboratory), Oct 2025

[arXiv 2510.25137](https://arxiv.org/abs/2510.25137), [FAQ](https://iceberg.mit.edu/faq_index.pdf).
**Fetched.**

- **Data**:
  - O*NET for 923 occupations and more than 32,000 skills.
  - BLS employment for about 134M workers and Census county data for 151M workers.
  - More than 13,000 AI tools from MCP servers, Zapier and OpenTools.
- **Method**:
  - An LLM decides which skills each tool can perform. A skill is "automatable if tools exist that
    language models can use to perform relevant tasks".
  - Skills are weighted by importance and prevalence and turned into wage value.
  - Every worker is simulated as an agent.
- **Headlines**:
  - The Surface Index, today's visible tech adoption, is 2.2% of wage value (about $211B).
  - The Iceberg Index, the technical overlap across all sectors, is 11.7% (about $1.2T).
- **Type**: technical exposure to agents and tools, as a share of wages. The FAQ says it is "not 12%
  of jobs", that "It does not estimate job loss", and answers "Can a high exposure score be
  interpreted as automation? No."
- **Limits**:
  - Not peer reviewed.
  - "Tool exists" is treated as "skill covered".
  - It excludes robotics.
  - Validation is by correlation only.
  - It calls itself both an upper bound and conservative.
  - Press headlines misread it as replacement (Fortune, PC Gamer, Heise; **snippet**).

#### 4. WORKBank, Shao, Zope, Jiang, Pei, Nguyen, Brynjolfsson, Yang (Stanford), Jun 2025

[arXiv 2506.06576](https://arxiv.org/abs/2506.06576). **Fetched.**

- **Data**: O*NET 29.2 computer-based tasks, 2,131 tasks in 287 occupations. 1,500 workers in 104
  occupations rated 844 tasks, and 52 AI experts rated what agents can do.
- **Method**:
  - Workers rated how much they want each task automated, from 1 to 5.
  - Workers and experts placed each task on a "Human Agency Scale" from H1 (the agent alone) to H5
    (a human is essential).
  - Tasks were sorted into four zones: wanted and feasible, wanted but not yet feasible, feasible
    but not wanted, and neither.
- **Headlines**:
  - Workers want automation for 46.1% of tasks.
  - The most common preference is H3, an equal partnership, in 45.2% of occupations.
  - Experts rate only 16 of 104 occupations as mostly H1, doable by the agent alone.
  - About 41% of matches between Y Combinator companies and tasks land on tasks that are low
    priority or unwanted.
- **Type**: specific to agents. It measures what workers want and what experts judge feasible. It
  gives no "percent of jobs".
- **Limits**: covers 104 of 287 occupations, early-2025 judgments, and O*NET misses new tasks.

#### 5. "The Delegation Divide", Espinal Maya and Jiménez Londoño, Oct 2026

[arXiv 2610.30752](https://arxiv.org/abs/2610.30752). **Fetched.**

- **Data**: O*NET 30.2, with 18,796 tasks rated by two LLMs on a preregistered rubric (κ = 0.85
  against human checks). Mapped to ILO employment in 146 countries.
- **Headlines**:
  - "35.2% of task time in world employment is at least partly delegable"; 2.5% is fully
    delegable.
  - 48.7% in high-income countries against 22.5% in low-income ones.
- **Type**: delegability to AI and agents, as task time.
- **Limits**: LLMs did the rating, and it is a new working paper. It tracks Eloundou closely
  (r = 0.93), so it adds little independent evidence on the level.

#### 6. McKinsey Global Institute, "Agents, robots, and us: Skill partnerships in the age of AI", Nov 2025

**Secondary**: the McKinsey site timed out. Numbers are from Fortune, Robotics and Automation News
and Lewis Silkin.

- **Data**: about 800 US occupations. The task data is probably O*NET, as in McKinsey's earlier
  work, but I could not confirm it.
- **Headlines**:
  - "currently demonstrated technologies could, in theory, automate activities accounting for about
    57 percent of US work hours today", 44% from agents and 13% from robots.
  - The roles with the highest potential "make up about 40 percent of total jobs".
- **Type**: technical automation potential in hours, counting agents and robots. McKinsey says it is
  "not a forecast of job losses".
- **Limits**: this is the "in theory" ceiling, before cost, adoption, regulation or demand effects.
  The method is not public in the form I could reach.

### Exposure indexes built for policy

#### 7. IMF, Cazzaniga et al., "Gen-AI: Artificial Intelligence and the Future of Work", Jan 2024

Staff Discussion Note SDN/2024/001. **Fetched** (PDF).

- **Method**: Felten's AI Occupational Exposure index, built on O*NET abilities, plus a
  complementarity index from Pizzinelli et al. I did not read the method section, so the data
  counts and cut-offs are not recorded.
- **Headlines**:
  - "almost 40 percent of global employment is exposed to AI".
  - About 60% in advanced economies, of which "about half may be negatively affected".
- **Type**: exposure to AI in general, split into likely complement and likely substitute.
- **Limits**: it inherits Felten's ability-based index, which scores what AI applications relate
  to, not whether they can do the work. "Negatively affected" is not defined as job loss.

#### 8. ILO Working Paper 140, Gmyrek, Berg et al., May 2025

"Generative AI and Jobs: A Refined Global Index of Occupational Exposure". **Fetched** (page).

- **Data**: 29,753 tasks from Poland's occupation list, mapped to ISCO, with 1,640 workers and
  experts rating them.
- **Headlines**:
  - One in four workers is in an occupation with some exposure.
  - 3.3% are in the highest-exposure group.
  - "transformation of jobs is the most likely impact".
- **Type**: exposure to generative AI. Not O*NET.
- **Limits**: the tasks come from one country's occupation list, and the worker survey covers
  2,861 of the 29,753 tasks; the rest are predicted by a model.

#### 9. Brookings, Kinder, Briggs, Muro, Liu, Oct 2024

**Fetched.** A re-analysis of the Eloundou data for 1,016 occupations.

- **Headlines**:
  - "more than 30% of all workers could see at least 50% of their occupation's tasks disrupted"
  - "some 85% of workers could see at least 10%"
  - Exposure "doesn't necessarily mean the job will be lost".
- **Type**: exposure, for generative AI. Its figures are higher than Eloundou's 19%, probably because
  it uses a broader measure that counts software built on the LLM (not confirmed in the article).
- **Limits**: the same as Eloundou's.

#### 10. Felten, Raj, Seamans, AI Occupational Exposure (AIOE), 2021, updated for language models in 2023

**Snippet.**

- **Method**: links 10 kinds of AI application to O*NET's 52 abilities, then rolls them up to
  occupations.
- It underlies the IMF figures.
- **Type**: exposure, as a relative index, not a percentage.
- **Limits**: not read in full.

### What people are actually using AI for

#### 11. Anthropic Economic Index, Handa et al., Feb 2025

[arXiv 2503.04761](https://arxiv.org/abs/2503.04761). **Fetched.**

- **Data**: about 4M Claude.ai conversations, each mapped by Anthropic's privacy-preserving tool to
  one of about 19,500 O*NET tasks.
- **Headlines**:
  - About 36% of occupations use AI for at least a quarter of their tasks.
  - About 4% use it for three quarters or more.
  - 57% of use augments the person and 43% automates the task.
- **Type**: observed use, not capability.
- **Limits**: one product, classification noise, and no measure of task complexity.
- **Update** (Jan 2026 report, **snippet**): on Claude.ai, 52% of use is augmentation and 45%
  automation. Automation dominates use through the API.

#### 12. Anthropic, Massenkoff and McCrory, "Labor market impacts of AI", Mar 2026

**Fetched.**

- **Data**: about 800 occupations, with Claude usage from August and November 2025, BLS
  projections and the Current Population Survey.
- **Method**: "observed exposure" combines Eloundou's capability scores with actual Claude use, with
  automated use counted fully and augmented use counted half.
- **Headlines**:
  - Computer Programmers have 75% of their work covered.
  - 30% of workers have zero coverage.
  - No systematic rise in unemployment so far.
  - Young workers (22–25) in exposed jobs find work about 14% less often, which the authors call
    suggestive.
- **Type**: exposure from observed use, combined with early outcomes. AI in general.
- **Limits**: the capability scores date from 2023, the usage is Claude's only, and the authors note
  many judgment calls.

#### 13. Microsoft Research, Tomlinson et al., "Working with AI", Jul 2025

[arXiv 2507.07935](https://arxiv.org/abs/2507.07935). **Fetched.**

- **Data**: about 200k Bing Copilot conversations, mapped to 332 O*NET intermediate work
  activities, weighted by 2023 BLS employment.
- **Headlines**: AI applicability scores run from 0.38 for media and communication workers to 0.03
  for forest and conservation workers.
- The authors say reading the scores as job loss "would be a mistake".
- **Limits**: human–model agreement is low (κ ≈ 0.40), and the data is from 2024.

#### 14. Cohere Labs, Munyikwa et al., "Automation's Early Footprint", Sep 2026

**Fetched.**

- **Data**: about 696k tools from public MCP server listings, matched to O*NET tasks.
- **Headlines**:
  - Only about 2.6% of tools do a work task from start to finish.
  - The matched tools cover about 15% of the O*NET work that software could do.
  - 419 of 923 occupations show no agent tool activity.
- **Type**: deployed agent tooling, a lower bound.

#### 15. Lee, Cheon, Kim, "Who Delegates to AI?", Aug 2026

[arXiv 2608.20425](https://arxiv.org/abs/2608.20425). **Fetched** (abstract).

- **Data**: about 888k agent skill files from GitHub, matched to O*NET tasks to build an Agentic
  Adoption Index.
- It gives no headline share of jobs.
- **Type**: observed adoption of agent tooling, mostly by developers.
- **Limits**: public GitHub only, so it reflects people who publish agent skills.

### Direct tests of agents on real work

#### 16. Remote Labor Index, Mazeika, Hendrycks et al. (Scale AI and the Center for AI Safety), Oct 2025

[arXiv 2510.26787](https://arxiv.org/abs/2510.26787). **Fetched.**

- **Method**: agents attempt real paid freelance projects, and their output is judged against what
  a client would accept.
- **Headlines**:
  - The best agent completed 2.5% of projects at launch.
  - In the July 2026 update, the best (Fable 5) reached 15.8%. The top rate had "more than quadrupled
    in under eight months".
- **Type**: direct end-to-end automation by agents. Not O*NET.

#### 17. OpenAI GDPval, Patwardhan et al., Sep 2025

[arXiv 2510.04374](https://arxiv.org/abs/2510.04374). **Fetched.**

- **Method**: 44 occupations chosen with BLS wage data and O*NET (each at least 60% non-physical
  work), and 1,320 expert-written tasks.
- **Headlines**: the best model was as good as or better than the expert in "just under half" of
  tasks, and roughly 100 times faster and cheaper, counting inference only.
- **Limits**: one-shot tasks. The authors note that "most jobs are more than just a collection of
  tasks".

#### 18. TheAgentCompany, Xu et al. (Carnegie Mellon), Dec 2024

[arXiv 2412.14161](https://arxiv.org/abs/2412.14161). **Snippet.**

- A simulated software company. The best agent finished about 30% of tasks on its own.
- There is no roll-up to jobs.

### Pre-LLM and critiques

#### 19. Frey and Osborne, "The Future of Employment", Oxford, Sep 2013

**Fetched** (abstract).

- **Data**: 702 US occupations.
- **Method**: a Gaussian process classifier. As usually described (from memory, not confirmed in
  the PDF), it was trained on 70 hand-labelled occupations, using O*NET measures of perception and
  manipulation, creativity and social intelligence.
- **Headline**: "about 47 percent of total US employment is at risk". The horizon is not stated in
  the abstract.
- **Type**: probability that a whole occupation is automated, before LLMs.
- **Criticism**: it scores whole occupations, so every task in a "high-risk" job is treated as
  automatable (see the next entry).

#### 20. OECD, Arntz, Gregory, Zierahn, 2016

Social, Employment and Migration Working Paper 189. **Snippet.**

- Redoes the estimate at the level of individual workers' tasks, using the OECD adult skills survey.
- **Data**: individual-level data for 21 countries.
- Only about 9% of jobs are automatable, from 6% in Korea to 12% in Austria.
- **Type**: automation, before LLMs.
- This is the classic demonstration that task-level estimates come out far below occupation-level
  ones.
- **Limits**: not read in full. It predates LLMs.

#### 21. Acemoglu, "The Simple Macroeconomics of AI", NBER 2024

**Snippet.**

- About 20% of tasks are exposed (Eloundou). Only about 23% of those are cheap enough to automate
  (Svanberg). So roughly 4.6% of tasks are affected over ten years, and productivity rises by under
  0.71%.
- **Type**: a macroeconomic model built on others' exposure numbers.
- The key critique: exposure is not profitable automation.
- **Limits**: it borrows the 23% cost-effective share from a computer-vision study and applies it
  to language models.

#### 22. Svanberg, Thompson et al. (MIT and IBM), "Beyond AI Exposure", Jan 2024

**Snippet.**

- For computer vision, only 23% of exposed wages are economically worth automating at current costs.
- **Type**: economic feasibility of automation.
- **Limits**: about computer vision only, and not read in full.

#### 23. Brynjolfsson, Chandar, Chen, "Canaries in the Coal Mine?", Stanford, Aug 2025, revised Aug 2026

**Fetched.**

- **Data**: ADP payroll data.
- Workers aged 22–25 in the most exposed jobs saw employment fall 19% relative to less-exposed
  peers (16% in the first version).
- **Type**: observed outcomes in the labour market. This is evidence of early effects, not a share
  of jobs automated.
- **Limits**: the authors call the work descriptive. There is no economy-wide displacement.

## Why the numbers differ so much

1. **Exposure, use and automation are different things.**
   - *Exposure* asks whether AI *could* touch a task (Eloundou, IMF, Iceberg).
   - *Use* asks whether people *do* use it for that task (Anthropic, Microsoft).
   - *Automation* asks whether it does the task end to end, well enough to replace the person (the
     Remote Labor Index; Goldman's substitution rule; the Delegation Divide's "fully").

   Exposure figures run 25–85%, use figures 4–36%, and true automation figures 2.5–16%.
2. **Tasks are not jobs.** Nearly every study works at the task level, and a job is a bundle of
   tasks. A job with 40% of its tasks automatable is usually changed, not removed. The OECD's redo
   of Frey and Osborne cut "47% of jobs" to "9% of jobs" largely by scoring tasks inside each job
   instead of whole occupations. Studies differ on how they convert task shares into job shares:
   - a threshold (more than 50% of tasks);
   - weighting by time or wages;
   - no conversion at all.
3. **The threshold decides the headline.** Eloundou's same data gives 80% of workers (10% or more of
   tasks) or 19% (50% or more). Goldman's 50% rule gives 7% substituted from the same exposure that
   gives "two-thirds exposed".
4. **The unit changes**: share of workers, of occupations, of tasks, of hours, or of wage value. The
   Iceberg 11.7% is wage value, not workers, and McKinsey's 57% is hours.
5. **Capability is not cost or adoption.** Acemoglu and Svanberg show that only a fraction of what
   is technically possible pays off. McKinsey and the Iceberg Index say outright that their numbers
   are "in theory" and not forecasts.
6. **The rater matters.** Ratings came from humans, GPT-4, experts, workers or chat logs. Agreement
   between raters is often modest (κ 0.40 to 0.85).
7. **Agents are a moving target.** Agent-specific numbers changed fast. The Remote Labor Index went
   from 2.5% to 15.8% in eight months. Any figure is a snapshot.
8. **O*NET itself has limits.** It is a US-centred, static description of jobs that misses new
   tasks and the coordination work that ties tasks together. Most studies inherit those blind spots.

## The careful one-sentence answer

> **Almost no jobs can be wholly automated by AI agents today: in direct tests the best agents
> finish only about 3–16% of real paid projects. But most workers (roughly 70–85%) have some tasks
> AI could speed up or take over, and estimates of the share of all tasks or work hours AI could
> technically do range from about 15% to 57% depending on the method. Estimates of whole jobs at
> risk range from 7% (Goldman's rule that a job is replaced when half its work is exposed) to 47%
> (Frey and Osborne, before LLMs), and none of these figures is a forecast of job loss.**

A shorter version for a card: *AI agents can do parts of most jobs but almost none of any job in
full; the "X% of jobs" headlines usually measure exposure, not replacement.*

## Open items

- McKinsey's primary report could not be loaded. Its data source and method are not confirmed.
- The method of Frey and Osborne (the 70 labelled occupations and the O*NET bottleneck variables)
  comes from memory of how the paper is usually described, not my own reading of its method
  section.
- The OECD 2016, Acemoglu, Svanberg, Felten and TheAgentCompany figures come from snippets and
  secondary sources.
- I found no independent critique of the Iceberg Index.
