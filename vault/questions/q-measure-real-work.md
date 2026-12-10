---
id: q-measure-real-work
question: How do you measure whether AI helps with real work?
theme: t-evals
status: open
state: accepted
weight: 0
tags: [role/practitioner]
depends_on:
  - {id: q-what-counts-as-eval, reason: measuring real work is an eval with a messier task}
  - {id: q-benchmarks-trusted, reason: measuring real work matters most once you see where benchmark scores fall short}
asked_by: []
search_terms: [ai productivity study, measuring ai productivity, ai real world tasks evaluation]
visibility: public
---

# How do you measure whether AI helps with real work?

Benchmarks are tidy; jobs are not. Studies of people at work sometimes disagree with the scores.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 22nd of 59** (score 30): 9 separate speakers answer it; 4 questions depend on it; answered by a source from the last 90 days of the catalog; discussed in 46 web links (Hacker News 25, YouTube 20, arXiv 1); discussed on the web in the year before it was researched.
- **Answered here by** 9 speakers: [[sp-adam-savage]], [[sp-bill-harding]], [[sp-geoffrey-hinton]], [[sp-jodie-wallis]], [[sp-joel-becker]], [[sp-margaret-anne-storey]], [[sp-paul-brzozowski]], [[sp-simon-willison]], [[sp-val-bercovici]].
- **On the web** (checked 2026-11-28): 46 relevant links: Hacker News 25, arXiv 1, YouTube 20. First seen Jun 2023, last seen Nov 2026.
- **Where it comes up most:** Hacker News (25), The Tech Report (2), ActivTrak (2), arXiv cs.SE (1).
- **What the links do:** 0 ask it, 18 discuss it, 28 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-4kXxgpZo7lE-17]] Technical debt should be tracked as a core metric alongside productivity, since economic modeling suggests ignoring it eventually wipes out the speed gains from AI. (unattributed)
- [[v-7c1xhcV9QqU-05]] A worker answering health-service complaint letters went from 25 minutes to about 5 per letter using a chatbot she only checks, so one person now covers the work of five. (sp-geoffrey-hinton)
- [[v-AHajtuV2h8k-03]] Data is the only real antidote to AI hype; the speaker thinks the hype is largely warranted but only measurement shows how much developers' roles will actually change. (sp-bill-harding)
- [[v-AHajtuV2h8k-04]] Combining code-duplication and durable-change metrics with tens of millions of developer-years of GitHub commit counts shows productivity rising, correlationally, over the years since 2020. (sp-bill-harding)
- [[v-AHajtuV2h8k-05]] GitHub commit data suggests developer velocity has risen roughly 5 to 45 percent since before AI, while the code review load on lead developers has grown too, by 10 to 20 percent or more. (sp-bill-harding)
- [[v-AHajtuV2h8k-08]] Among GitHub developers with 500+ commits every year from 2022 to 2025, the median developer's productivity rose only about 9%, close to Pichai's roughly 10% estimate for Google despite 30% AI-written code. (unattributed)
- [[v-AHajtuV2h8k-12]] Vendor claims that competitors doubled productivity may be true only for metrics AI inflates, such as net added lines or fewer moved lines, which says nothing about whether that code is wanted. (unattributed)
- [[v-AHajtuV2h8k-22]] Google's CEO putting net AI productivity gains near 10% deserves belief, since after spending billions on GPUs he has no incentive to understate them. (sp-bill-harding)
- [[v-MLSs8Asmthk-12]] Counting accepted suggestions or lines of code is the wrong measure; a 30 to 40 percent speedup in writing code is offset by about 25 percent extra review and rework, netting 15 to 20 percent. (unattributed)
- [[v-WJ-GMcvg1fs-37]] Many activity metrics are rising without better outcomes for users; changing one metric and watching others is not enough without a theory and hypothesis for each intervention. (sp-margaret-anne-storey)

### Adds nuance

- [[v--Ef0ocEoBCs-65]] An insurer reports that AI delivered about $300 million in enterprise value last year and that over nine in ten staff now use AI tools at work. (sp-jodie-wallis)
- [[v-0HaUD_olwQU-21]] Measuring agents in dollars earned or in hours a human would need amounts to the same thing, since both track how complex and long-running a task we can entrust to an agent. (unattributed)
- [[v-0HaUD_olwQU-24]] Beyond benchmarks, the field needs real-world metrics on how much AI is actually used, how many jobs it replaces, and how much it speeds people up. (unattributed)
- [[v-0Iqqy3nCp54-01]] A survey figure is cited saying about three in four employees find AI tools have added to their workload instead of reducing it. (unattributed)
- [[v-0Iqqy3nCp54-03]] Agent output at work often looks polished but is full of errors, and on anything unusual the agents tend to make things up, leaving people fixing it all day. (unattributed)
- [[v-0Iqqy3nCp54-04]] When an agent succeeds it is counted as a company productivity win, but the worker gains no time back and faces higher output expectations, so company metrics overstate the benefit to staff. (unattributed)
- [[v-0Iqqy3nCp54-05]] When the agent fails, the worker must find and correct its mistakes, including wrong numbers and invented sources, which leaves a heavier workload than before. (unattributed)
- [[v-0Iqqy3nCp54-06]] A cited report says about two thirds of firms that cut staff for AI in early 2026 are rehiring those roles, and nearly a third found rehiring cost more than the cuts saved. (unattributed)
- [[v-4kXxgpZo7lE-04]] An early warning sign of AI-driven debt is fragility: unexplained bugs that pull senior engineers into root-cause hunts, after an initial burst of speed turns into tangled code that slows everything. (unattributed)
- [[v-4kXxgpZo7lE-11]] Cited data: Google's DevOps research found 25% more AI use improved documentation but cut delivery stability by 7.2%, and GitClear found code duplication rose eightfold over four years. (unattributed)
- [[v-9CX6Sx_Z3ow-02]] AI aesthetics are useless to this artist, so he avoids them, yet turning a photo straight into a printable 3D file is a huge shift and AI could be a big help with CAD. (sp-adam-savage)
- [[v-AHajtuV2h8k-23]] Managers should prove AI's benefits to developers not yet using it daily, use the most effective AI users as role models, and set realistic goals for the tools available now. (sp-bill-harding)
- [[v-HA81b7XgmRw-16]] Teams should track lines added against logic density versus a pre-AI baseline; when output grows while functional density falls, the apparent AI productivity gain is really technical debt. (unattributed)
- [[v-MLSs8Asmthk-01]] Across the studies reviewed, AI coding assistants give most developers a slight to moderate boost, roughly 10 to 30 percent, far short of the promised tenfold gain. (unattributed)
- [[v-MLSs8Asmthk-02]] Developer productivity is notoriously hard to measure, and studies funded by vendors that invested billions in AI deserve heavy skepticism. (unattributed)
- [[v-MLSs8Asmthk-04]] Over 60 percent of DORA respondents put their gain in the slight-to-moderate band, while only about 10 percent even self-report extreme, tenfold-style gains. (unattributed)
- [[v-MLSs8Asmthk-05]] A 25 percent rise in AI adoption moves job satisfaction, flow and felt productivity by only about 2 percent, which the speaker calls negligible against the billions invested. (unattributed)
- [[v-MLSs8Asmthk-06]] DORA data links 25 percent more AI adoption to better documentation but roughly a 7 percent drop in delivery stability, meaning more bugs reaching production. (unattributed)
- [[v-MLSs8Asmthk-07]] In METR's small randomized trial, experienced developers believed AI made them about 20 percent faster, yet measured task times showed them about 20 percent slower. (unattributed)
- [[v-MLSs8Asmthk-13]] In GitHub's experiment Copilot halved the time to build a JavaScript web server, but coding is only a small part of an engineer's job. (unattributed)
- [[v-MLSs8Asmthk-14]] If developers code only about two hours a day, halving coding time lifts overall productivity by only around 12 percent. (unattributed)
- [[v-MLSs8Asmthk-15]] Arguing over productivity percentages misses the point, since lines shipped per day matter little next to the other things these tools make possible. (unattributed)
- [[v-MLSs8Asmthk-21]] Tenfold gains exist only in narrow areas like rapid prototyping; for general programming the speaker sees a bit over 30 percent, which is still too much to ignore. (unattributed)
- [[v-PB_y2A_K-18-07]] Despite its flaws, measuring tasks by how long humans need is a first approach to task complexity, and the report's authors found no better alternative measure. (unattributed)
- [[v-PB_y2A_K-18-13]] Evals need construct validity and external validity, which means eliciting capabilities under realistic conditions with tool access rather than only testing in a plain chatbot setting. (unattributed)
- [[v-RlTgexaFKF8-03]] Even if occupations with higher AI exposure show falling employment, that link is only a correlation and does not prove AI caused the decline. (unattributed)
- [[v-WJ-GMcvg1fs-35]] The five SPACE productivity dimensions still hold up with AI, but what is measured under each, such as tokens or PR counts as activity, has shifted. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-36]] Measuring AI's impact must include developer well-being, since satisfied developers are more productive and creative, yet survey answers may be unreliable because developers fear speaking honestly. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-38]] Metrics are only proxies for what leaders want to know about AI's effect, so leaders should stay close to developers; informal lunches taught her more than surveys or interviews. (sp-margaret-anne-storey)
- [[v-Xx4pGPgTifc-08]] An AI-justified headcount cut is only credible with published internal tooling, adoption figures, productivity baselines and quality metrics; Block showed these, Snap did not, so its savings claim cannot be checked. (sp-paul-brzozowski)
- [[v-YwVAutLjmxo-04]] Per McKinsey's 2025 survey, most firms use AI somewhere but most remain in pilots: about 30 percent scaled it, 39 percent see any bottom-line effect, and under 10 percent run agents at scale. (unattributed)
- [[v-YwVAutLjmxo-07]] On the Remote Labor Index of 240 real paid freelance projects, the best AI finished only about 2.5 percent to a professional standard. (unattributed)
- [[v-_bW58o8l0os-12]] In fields like prose or legal briefs there is no quick, free way to verify output, so checking every detail sharply cuts the productivity gain, which is why software engineers are the most enthusiastic. (sp-simon-willison)
- [[v-_bW58o8l0os-28]] AI gives roughly a 2 to 5 times speedup on the time spent typing code, plus smaller gains in research, prototyping and thinking through problems. (unattributed)
- [[v-glttBBNorlQ-01]] Surveys of enterprise AI projects disagree sharply, one reporting most fail and a larger one reporting most succeed, partly because many projects are still experiments rather than production systems. (sp-val-bercovici)
- [[v-k1t2xyWMUdY-05]] An unpublished randomized hackathon on greenfield projects found AI-allowed teams scored only about four percentile points higher by judges, an extremely noisy result suggesting at most a small effect. (sp-joel-becker)
- [[v-lTSetFVnFcE-24]] Academic exam performance differs from practical know-how; the most economically useful people often aren't the smartest, so agentic task skills must be measured separately. (unattributed)
- [[v-lcl0eYM0w_w-10]] Reducing hallucinations needs layered safeguards: diverse high-quality data, a clearly bounded model purpose and response constraints, with human experts still required to validate outputs. (unattributed)

## Depended on by

- [[q-ai-changes-software-work]]
- [[q-ai-code-technical-debt]]
- [[q-ai-layoffs-pay-off]]
- [[q-share-of-jobs-agents-do]]

## Where it's discussed on the web

Searched 2026-11-28 for: "ai productivity study", "measuring ai productivity", "ai real world tasks evaluation".

### Discussed

- [Harvard Just Discovered AI Isn’t Actually Working](https://www.youtube.com/watch?v=xWk9MP4ed-4) (YouTube, Dylan John, 2,394,945 views)
- [AI is causing productivity declines | Brian Merchant](https://www.youtube.com/watch?v=kTbQAALjvgc) (YouTube, The Tech Report, 353,785 views)
- [Bombshell Harvard Study Debunks The AI Productivity Narrative](https://www.youtube.com/watch?v=idTBm06d6hQ) (YouTube, Wall Street Millennial, 262,192 views)
- [An AI productivity crisis is coming for employers | Natasha Bernal](https://www.youtube.com/watch?v=vclKFMHfH4Y) (YouTube, The Tech Report, 214,261 views)
- [Harvard Just Exposed the Biggest Lie About AI Productivity](https://www.youtube.com/watch?v=l6xqWJIZ_y4) (YouTube, Brendan Dell , 116,733 views)
- [Harvard Just Measured the AI Productivity Paradox](https://www.youtube.com/watch?v=Oe9ipmsKNQA) (YouTube, Sarthak Vinayaka, 21,988 views)
- [The AI productivity problem](https://www.youtube.com/watch?v=s1O4_BBUFpc) (YouTube, The Neuro Futurist with Prof Joel Pearson, 17,598 views)
- [AI adoption and Solow's productivity paradox](https://news.ycombinator.com/item?id=47055979) (Hacker News, Feb 2026, 792 points)
- and 10 more in `vault/research/q-measure-real-work.yaml`

### Answered

- [Measuring the impact of AI on software engineering – with Laura Tacho](https://www.youtube.com/watch?v=xHHlhoRC8W4) (YouTube, The Pragmatic Engineer, 324,509 views)
- [Does AI Actually Boost Developer Productivity? (100k Devs Study) - Yegor Denisov-Blanch, Stanford](https://www.youtube.com/watch?v=tbDDYKRFjhk) (YouTube, AI Engineer, 313,775 views)
- [Measuring the impact of AI on experienced open-source developer productivity](https://news.ycombinator.com/item?id=44522772) (Hacker News, Jul 2025, 775 points)
- [Stop Wasting Money on AI: How to Measure Real Developer Productivity](https://www.youtube.com/watch?v=UJFbqvDsb3g) (YouTube, Apetech Tech Tutorials, 333 views)
- [How Engineering Leaders Measure AI Productivity (ChaosMonkey Demo)](https://www.youtube.com/watch?v=XVqg_luNJhY) (YouTube, Matthieu McClintock, 333 views)
- [How to Measure AI Impact on Business Productivity](https://www.youtube.com/watch?v=xCd_ENgn8yk) (YouTube, ActivTrak, 298 views)
- [How to Measure AI's Impact on Business Productivity](https://www.youtube.com/watch?v=Bj6ef5e2RAw) (YouTube, ActivTrak, 295 views)
- [Team '25 Europe | Highlight: From code to culture: Measuring dev productivity in the AI era](https://www.youtube.com/watch?v=hGd-aC8VB2g) (YouTube, Atlassian, 178 views)
- and 20 more in `vault/research/q-measure-real-work.yaml`
<!-- catalog:generated:end -->
