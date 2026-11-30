# Waiting for review

Drafts that wait on a person before they show on the site. This page stays in the vault and
is never copied to the site.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## Suggestions for the questions

Say yes or no to each in the chat; Claude then runs `make organize-accept S=<id>` or `make organize-decline S=<id>`. A no is kept, so it is never suggested again.

- `s-001` **Answer [[q-benchmarks-trusted]] before [[q-measure-real-work]]**: measuring real work matters most once you see where benchmark scores fall short
- `s-002` **Add a question** to [[t-adoption]]: Do companies that replace staff with AI actually save money? (raised in a source; q-ai-changes-software-work covers how one job changes, not whether cutting staff pays off)
- `s-003` **Add a question** to [[t-evals]]: What would count as artificial general intelligence? (raised in a source; no question defines the milestone many progress claims point at)
- `s-004` **Add a question** to [[t-capabilities]]: Does reinforcement learning or supervised fine-tuning do more to improve a model's reasoning? (raised in a source; q-reasoning-models asks what thinking longer changes, not how a model is trained to reason)

## Concepts waiting for review

Set `state: accepted` on a concept to mark it on question pages and put it in the glossary. Merge one into another by moving its names into the other's `aliases`.

### Method

- [[c-human-in-the-loop]] **human in the loop**: Having a person check or approve some of a system's steps before they take effect. Would mark 1 note.
- [[c-local-inference]] **local inference**: Running a model on your own machine instead of calling a hosted service. Would mark 1 note.
- [[c-rag]] **retrieval-augmented generation**: Searching a store of documents for the passages that fit a question, and giving them to the model with it. Would mark 1 note.
- [[c-test-time-compute]] **test-time compute**: Spending more computing while answering, such as thinking longer or trying several answers, to get a better one. Would mark 4 notes.

### Task

- [[c-long-horizon-task]] **long-horizon task**: A task that takes many steps, or hours of work, so that small mistakes add up. Would mark 1 note.

### Benchmark

- [[c-swe-bench]] **SWE-bench**: A test of whether a model can fix real bugs taken from open-source projects. Would mark 0 notes.

### Metric

- [[c-cost-per-token]] **cost per token**: What a model charges, or costs to run, for each piece of text it reads or writes. Would mark 0 notes.

### Term

- [[c-ai-agent]] **AI agent**: A system where a model picks its own next step, such as calling a tool, over many turns toward a goal. Would mark 1 note.
- [[c-benchmark-contamination]] **benchmark contamination**: When a benchmark's questions or answers end up in a model's training data, so its score overstates its skill. Would mark 0 notes.
- [[c-coding-agent]] **coding agent**: An AI agent that reads, writes and runs code in a project to finish a programming task. Would mark 0 notes.
- [[c-context-window]] **context window**: How much text a model can read at once, counted in tokens. Would mark 1 note.
- [[c-language-model]] **language model**: A model trained on text to predict what comes next, and so to write and answer. Would mark 0 notes.
- [[c-reasoning-model]] **reasoning model**: A language model trained to work through a problem step by step before it gives its answer. Would mark 2 notes.
- [[c-scaling-law]] **scaling law**: A measured rule for how a model's quality grows as its size, data or compute grows. Would mark 2 notes.
- [[c-small-language-model]] **small language model**: A language model small enough to run on one ordinary computer or phone. Would mark 1 note.
<!-- catalog:generated:end -->
