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

- **Rank 24th of 31** (score 1): 29 claims, none from a named speaker yet; answered by a source from the last 90 days of the catalog.
- **Answered here by** nobody yet: no claim in our sources answers it.
- **On the web:** not researched yet. Run `/research-questions q-ai-code-technical-debt`.

## Answers

### Agrees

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

### Adds nuance

- [[v-HA81b7XgmRw-07]] Raw cyclomatic complexity can make AI code look simpler than human code, partly because the AI leaves out edge cases and error handling; how complexity is spread across functions matters more than the total. (unattributed)
- [[v-S5kQRgJ-iug-10]] Abandoning AI is not the fix: it multiplies the effectiveness of engineers who already have discipline, and is risky in the hands of those who don't. (unattributed)
- [[v-S5kQRgJ-iug-11]] Review each AI-generated PR as if from a capable newcomer, with three checks: does it reuse what exists, does it match team conventions, and can the author explain it without the AI's comments. (unattributed)
- [[v-S5kQRgJ-iug-12]] Clear pass-fail review questions made reviews of AI code faster, cutting client teams' turnaround from three days to the same day. (unattributed)
- [[v-S5kQRgJ-iug-13]] The same AI tools make disciplined teams far stronger and undisciplined teams dangerous; consistency and maintainability, not volume of code, separated the fastest teams. (unattributed)

## Depended on by

_Nothing depends on this yet._
<!-- catalog:generated:end -->
