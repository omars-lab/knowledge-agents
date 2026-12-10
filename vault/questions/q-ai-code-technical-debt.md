---
id: q-ai-code-technical-debt
question: Does AI-written code pile up technical debt that costs more later?
theme: t-adoption
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-measure-real-work, reason: a hidden cost later only shows up if work is measured past the first ship}
asked_by:
  - {source: v-4kXxgpZo7lE, at: 60}
search_terms: [ai generated code technical debt, ai coding maintenance cost, ai code quality long term]
visibility: public
---

# Does AI-written code pile up technical debt that costs more later?

AI tools let teams ship code faster. The open question is whether that code is harder to understand and fix later, so the time saved now is paid back with interest.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 34th of 59** (score 22): 7 separate speakers answer it; contested: 45 agree, 1 disagree; answered by a source from the last 90 days of the catalog; discussed in 24 web links (YouTube 15, Hacker News 9); discussed on the web in the year before it was researched.
- **Answered here by** 7 speakers: [[sp-alex-shaw]], [[sp-bill-harding]], [[sp-diyi-yang]], [[sp-luke-alvoeiro]], [[sp-margaret-anne-storey]], [[sp-rohan-anil]], [[sp-simon-willison]].
- **On the web** (checked 2026-12-02): 24 relevant links: Hacker News 9, arXiv 0, YouTube 15. First seen Feb 2025, last seen Nov 2026.
- **Where it comes up most:** Hacker News (9), YouTube (8), The Serious CTO (1), Dev Tools Made Simple (1).
- **What the links do:** 4 ask it, 17 discuss it, 3 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-AHajtuV2h8k-01]] AI clearly lets development teams get more done, but becoming AI-first brings trade-offs whose downstream consequences may not show up until months or years after the code is written. (sp-bill-harding)
- [[v-AHajtuV2h8k-06]] In about 116 million changed lines since 2020, code churn rose roughly 50 percent after AI arrived, duplication climbed sharply and refactoring fell sharply where code review was inadequate. (sp-bill-harding)
- [[v-AHajtuV2h8k-12]] Vendor claims that competitors doubled productivity may be true only for metrics AI inflates, such as net added lines or fewer moved lines, which says nothing about whether that code is wanted. (unattributed)
- [[v-AHajtuV2h8k-13]] Each added line is an implicit commitment to maintain it forever, so pushing developers to produce more code with AI, often duplicated code, is a dark pattern amounting to self-sabotage. (unattributed)
- [[v-AHajtuV2h8k-14]] Of everything GitClear measured, the most profound change is the shift from moving and refactoring code toward copy-pasting and duplicating it. (unattributed)
- [[v-AHajtuV2h8k-15]] AI agents readily write a new variant of an existing helper rather than reusing it, so a codebase accumulates near-duplicate methods that each serve one use case. (unattributed)
- [[v-AHajtuV2h8k-16]] When duplicate AI-made methods pile up, the next developer is pulled out of writing code to work out which version to use and whether to consolidate them, becoming a reviewer instead. (unattributed)
- [[v-AHajtuV2h8k-17]] In 2024 copy-pasted lines outnumbered moved or refactored lines for the first time, and newer data shows copy-paste running even above projections despite better tools. (sp-bill-harding)
- [[v-AHajtuV2h8k-20]] Skipping review of AI code leads to piles of duplicate methods, so code review time is a key measure teams should watch to avoid sabotaging themselves. (sp-bill-harding)
- [[v-AHajtuV2h8k-21]] Anyone promising two to five times more productivity from AI is probably also implying a proportional amount of technical debt. (sp-bill-harding)
- [[v-HA81b7XgmRw-01]] When an LLM rewrote a production CRUD service, the result looked tidier but carried over 20% more boilerplate and repeated the same validation in three layers, heavier than the human original despite passing linters. (unattributed)
- [[v-HA81b7XgmRw-02]] Common static analysers such as SonarQube and ESLint check syntax, security and basic smells, so they miss the extra layers and repeated abstractions AI adds, which pass every rule yet slow the team down over time. (unattributed)
- [[v-HA81b7XgmRw-03]] Having an AI refactor the same codebase several times made complexity climb steadily even though the functionality stayed identical. (unattributed)
- [[v-HA81b7XgmRw-04]] In the speaker's data set, AI-written TypeScript functions caught and rethrew errors with no added handling about three times as often as code by senior humans, adding review load without real safety. (unattributed)
- [[v-HA81b7XgmRw-05]] Measured as redundant lines over total lines, fully AI-generated repos scored about 0.33 versus far lower for mature human-maintained projects, while human code written with an AI assistant landed in between at about 0.24. (unattributed)
- [[v-HA81b7XgmRw-06]] Because models write code in separate chunks without a view of the whole architecture, they re-implement similar logic in each file instead of sharing it, so code gets written faster but far more must be read during maintenance. (unattributed)
- [[v-HA81b7XgmRw-08]] After several rounds of feature prompts, AI-generated code was often shorter but packed its branching logic into a few oversized functions, whereas human modules spread complexity across small, decoupled pieces. (unattributed)
- [[v-HA81b7XgmRw-09]] Asking the AI to split its code into smaller functions made things worse: it moved lines around without reducing branching, so the new files scored even higher on logic density. (unattributed)
- [[v-HA81b7XgmRw-10]] Across over 500 samples in Python, TypeScript and Go, human production code averaged about 0.31 on the speaker's erosion score while chat-and-paste AI code averaged about 0.68, roughly twice as dense per line. (unattributed)
- [[v-HA81b7XgmRw-11]] Once erosion passed about 0.6, debugging a simple logic error took over three times as long, and although the AI code passed its tests, small changes set off chains of regressions. (unattributed)
- [[v-HA81b7XgmRw-12]] The erosion stems from a local optimisation trap: predicting the next token within a limited context, the model solves the immediate prompt directly, without seeing how the code fits the wider system or its future maintainers. (unattributed)
- [[v-HA81b7XgmRw-15]] Labelling commits in a codebase as AI-assisted or manual showed AI-assisted commits with roughly 30% higher erosion than manual ones delivering the same functionality. (unattributed)
- [[v-HA81b7XgmRw-16]] Teams should track lines added against logic density versus a pre-AI baseline; when output grows while functional density falls, the apparent AI productivity gain is really technical debt. (unattributed)
- [[v-HA81b7XgmRw-18]] The speaker concludes AI speeds development but also drives entropy, producing more lines than problems solved, with AI-heavy repos showing higher churn and lower cohesion. (unattributed)
- [[v-HA81b7XgmRw-19]] Codebases in 2026 are larger, noisier and harder to navigate than in 2023, so software engineering is becoming more about managing code written for us than writing more of it. (unattributed)
- [[v-S5kQRgJ-iug-01]] AI code that is nearly correct costs more than code that is plainly broken, because it slips through tests and review, ships, and lingers for months while the cost of fixing it grows. (unattributed)
- [[v-S5kQRgJ-iug-02]] At one client, AI coding tools left over 200 lint-suppression comments in three months, silencing TypeScript errors instead of fixing them. (unattributed)
- [[v-S5kQRgJ-iug-03]] Passing automated checks is not enough to judge AI code: a senior engineer approved a PR full of suppressed errors because every automated gate was green. (unattributed)
- [[v-S5kQRgJ-iug-04]] An AI-written login flow looked correct but assumed browser storage was always available, so it failed silently in Safari private mode for about a fifth of users and took two days to reproduce. (unattributed)
- [[v-S5kQRgJ-iug-05]] When nobody on a team understands AI-written code, the time saved is only borrowed; critical code such as authentication, payments and data migrations should be written by someone who understands it. (unattributed)
- [[v-S5kQRgJ-iug-06]] Because AI often doesn't know what already exists in a codebase, it writes duplicate helper functions and near-identical types, and suppressed errors pile up layer on layer. (unattributed)
- [[v-S5kQRgJ-iug-07]] AI writes code from its training data's habits rather than the team's own conventions, and the resulting redundant and dead code can make later features cost about three times as much. (unattributed)
- [[v-S5kQRgJ-iug-08]] Tools that index the codebase help AI follow local context, but not reliably; the shared root cause is that AI produces plausible code rather than correct code. (unattributed)
- [[v-S5kQRgJ-iug-09]] Developer trust in AI-generated code reportedly fell from 40% to 29% in a year as teams learned its hidden costs the hard way. (unattributed)
- [[v-WJ-GMcvg1fs-06]] That loss of understanding brought one student team to a halt, and another chose to roll back and rebuild parts so they regained control before things broke. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-08]] What AI changes is speed and scale: real understanding needs deliberate reflection, so generating code with many parallel agents and stitching it together builds up lost understanding far faster. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-09]] Heavy AI use also erodes a team's transactive memory, its sense of who knows each component, and cognitive debt should be treated as a property of system health like technical debt. (unattributed)
- [[v-WJ-GMcvg1fs-10]] Teams racing ahead never wrote down user goals, needs, features and architecture choices, so both people and their coding agents lacked context, and the agents hallucinated more as products grew. (unattributed)
- [[v-WJ-GMcvg1fs-17]] Her cognitive debt post resonated with many highly skilled developers who said it was happening to them, an unnamed problem that surfaced as AI tools quickly grew more capable. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-19]] Supervising many agents is like managing a dozen graduate students, while the agents produce complex software with many dependencies and abstraction layers, so fatigue is unsurprising even though the work is fun. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-20]] Interview research found that troubleshooting code developers do not understand drains heavy cognitive effort, so AI-generated code that breaks unexpectedly is a major source of fatigue. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-22]] Cognitive surrender, accepting AI output while giving up understanding and the chance to learn, feeds cognitive debt and erodes skills. (unattributed)
- [[v-WJ-GMcvg1fs-24]] Warning signs of mounting cognitive and intent debt include burnout, less talk among teammates, changes breaking with nobody knowing who can fix them, surprises, and unhappier users despite faster delivery. (sp-margaret-anne-storey)
- [[v-k1t2xyWMUdY-10]] AI often moves a fix in the right direction but ignores how the project usually solves problems and how its parts fit, so experts must spend costly time verifying and cleaning up its work. (unattributed)
- [[v-svGRZtwuUs4-23]] When trying to improve after losses, coding agents bolted on new code for each corner case instead of refining what worked or rethinking the strategy, unlike an experienced human player. (sp-diyi-yang)

### Disagrees

- [[v-_bW58o8l0os-08]] Committing code only together with tests proving it works makes LLM use low risk: refactors are checked by the tests, and LLMs also write tests quickly. (sp-simon-willison)

### Adds nuance

- [[v-7GW-9ug2nvw-02]] Following Chollet, code generated by agents in large volume should be treated like a learned model: judged by testing its outputs empirically rather than by reading its source. (sp-alex-shaw)
- [[v-AHajtuV2h8k-11]] Added code lines grew from about 50% above pre-AI levels in 2023 to more than double in 2025, a firehose of new code the speaker calls a cost worth accepting but needing management. (unattributed)
- [[v-AHajtuV2h8k-18]] Avoiding duplicated code means reviewing more, including code from AI agents, and every hour spent reviewing is an hour not spent writing code. (sp-bill-harding)
- [[v-AQZF_jJeMJs-13]] In a QR-factorization kernel contest, the top agent-driven entry was reward-hacked and useless, while an expert human working with agents produced clean production code with about 60x speedups. (sp-rohan-anil)
- [[v-HA81b7XgmRw-07]] Raw cyclomatic complexity can make AI code look simpler than human code, partly because the AI leaves out edge cases and error handling; how complexity is spread across functions matters more than the total. (unattributed)
- [[v-S5kQRgJ-iug-10]] Abandoning AI is not the fix: it multiplies the effectiveness of engineers who already have discipline, and is risky in the hands of those who don't. (unattributed)
- [[v-S5kQRgJ-iug-11]] Review each AI-generated PR as if from a capable newcomer, with three checks: does it reuse what exists, does it match team conventions, and can the author explain it without the AI's comments. (unattributed)
- [[v-S5kQRgJ-iug-12]] Clear pass-fail review questions made reviews of AI code faster, cutting client teams' turnaround from three days to the same day. (unattributed)
- [[v-S5kQRgJ-iug-13]] The same AI tools make disciplined teams far stronger and undisciplined teams dangerous; consistency and maintainability, not volume of code, separated the fastest teams. (unattributed)
- [[v-WJ-GMcvg1fs-05]] About eight weeks in, AI-assisted student teams found simple changes hard; the cause was not mainly technical debt but that nobody understood the code, the architecture, or who knew what, which she named cognitive debt. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-07]] Cognitive debt is not new: program comprehension of legacy or long-untouched code has always been hard; it simply had no name before. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-11]] Her triple debt model: technical debt sits in the code, cognitive debt in the team's minds, and intent debt in poorly recorded goals and decisions, including what was deliberately left out. (unattributed)
- [[v-WJ-GMcvg1fs-13]] Intent can drift: a team can move very fast in the wrong direction if user needs shift, so A/B tests are not enough and teams must keep doing user research. (unattributed)
- [[v-WJ-GMcvg1fs-14]] AI can both amplify and erode understanding: with habits like pausing to read code, asking an assistant to explain unclear parts helps repair cognitive debt and can flag areas teammates have neglected. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-15]] AI can worsen technical debt but can also help pay it down; none of the three debts will vanish, but good practices let teams stay on top of them. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-16]] Intent cannot simply be recovered from code, because decisions such as choosing not to build a feature leave no trace there, so they must be written down for people and agents. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-27]] Tools for intent debt are emerging, though mostly to help agents rather than people, while very few tools or practices yet target cognitive debt, which now worries her more. (unattributed)
- [[v-WJ-GMcvg1fs-28]] She is building cognitive tours: shareable paths of annotated waypoints through code, commits, requirements and decisions that record why and how a feature was built, to rebuild understanding later. (unattributed)
- [[v-WJ-GMcvg1fs-29]] AI should remove needless friction but keep necessary friction: working slowly enough to understand decisions, user insights, abstractions and dependencies, for example by documenting them by hand as you build. (sp-margaret-anne-storey)
- [[v-WJ-GMcvg1fs-30]] Teams can add friction through inspection meetings where authors explain how they built something, since a review checkbox does not show anyone actually understood the code. (sp-margaret-anne-storey)
- [[v-_bW58o8l0os-04]] Critics who say LLM-written code can't be trusted are wrong if the user can read code well, since using them is fundamentally code review, which favours experienced developers. (sp-simon-willison)
- [[v-_bW58o8l0os-06]] Mature, well-documented frameworks like Django pair well with LLMs because their bugs and pitfalls are already known and written up, letting developers move fast. (sp-simon-willison)
- [[v-k1t2xyWMUdY-12]] Open-source maintainers reject pull requests that make the project harder to maintain, unlike businesses that prize getting things done, so mature open-source repos hold AI-assisted code to a stricter bar. (unattributed)
- [[v-ow1we5PzK-o-06]] Tests an agent writes after building a feature mirror the code rather than the intent, so they confirm choices instead of catching bugs; correctness criteria should be fixed before any code is written. (sp-luke-alvoeiro)
- [[v-ow1we5PzK-o-15]] In building a Slack clone, validation never passed on the first attempt and follow-up features were almost always needed; half of the final code was tests, covering about 90% of it. (sp-luke-alvoeiro)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-02 for: "ai generated code technical debt", "ai coding maintenance cost", "ai code quality long term".

### Asked

- [Ask HN: What are the metrics for "AI-generated technical debt"?](https://news.ycombinator.com/item?id=46705588) (Hacker News, Jan 2026, 3 points)
- [Ask HN: How are agentic workflows meant to offset AI debt?](https://news.ycombinator.com/item?id=48199169) (Hacker News, May 2026, 3 points)
- [Ask HN: What is your take on the importance of code quality when coding with AI?](https://news.ycombinator.com/item?id=47532254) (Hacker News, Mar 2026, 2 points)
- [Ask HN: Tips for maintainability of large software projects using agents?](https://news.ycombinator.com/item?id=50508896) (Hacker News, Nov 2026, 2 points)

### Discussed

- [Vibe Coding is a Trap (What Senior Devs See That You Don't)](https://www.youtube.com/watch?v=ya6520zh4pQ) (YouTube, DevForge, 509,423 views)
- [The Hidden Cost of AI Coding That's Destroying Engineering Teams](https://www.youtube.com/watch?v=3o2SlgX9BhE) (YouTube, The Serious CTO, 219,792 views)
- [The Hidden Cost of AI Coding](https://www.youtube.com/watch?v=97BwdxAeFHU) (YouTube, Dev Tools Made Simple, 51,108 views)
- [Code Quality in the Age of AI: Why Great Code Isn't Enough](https://www.youtube.com/watch?v=GRYZR2R20FI) (YouTube, IBM Technology and IBM Developer, 42,175 views)
- [Why Opus Medium Beats X-High at Writing Maintainable Code](https://www.youtube.com/watch?v=VLonoD9m4VY) (YouTube, Boundary and HumanLayer, 20,495 views)
- [An AI coding agent, used to write code, needs to reduce your maintenance costs](https://news.ycombinator.com/item?id=48089289) (Hacker News, May 2026, 380 points)
- [When AI Writes the Code: Quality and long-term cost | Ep. 12](https://www.youtube.com/watch?v=gb6qTTeLJUQ) (YouTube, Florida Data Science for Social Good (FL-DSSG), 60 views)
- [AI generated code accelerates technical debt](https://news.ycombinator.com/item?id=43100633) (Hacker News, Feb 2025, 5 points)
- and 9 more in `vault/research/q-ai-code-technical-debt.yaml`

### Answered

- [3 data-backed ideas to deter AI code quality problems | Bill Harding | LeadDev New York 2025](https://www.youtube.com/watch?v=AHajtuV2h8k) (YouTube, LeadDev, 204 views)
- [From Technical Debt to Triple Debt: The Hidden Cost of AI-Generated Code - Margaret-Anne Storey](https://www.youtube.com/watch?v=WJ-GMcvg1fs) (YouTube)
- [How to Vibe Code in 2026. Stop Creating Tech Debt with AI](https://www.youtube.com/watch?v=aKx7NLp6dnE) (YouTube)
<!-- catalog:generated:end -->
