# Glossary

The key names and ideas the catalog's questions and claims use, grouped by type. Each entry
links to its page, which lists every note that mentions it. Only accepted concepts are listed.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## Method

- **[[c-human-in-the-loop|human in the loop]]** (also human-in-the-loop, human approval): Having a person check or approve some of a system's steps before they take effect. Mentioned in 9 notes.
- **[[c-local-inference|local inference]]** (also on-device inference, running models locally): Running a model on your own machine instead of calling a hosted service. Mentioned in 2 notes.
- **[[c-rag|retrieval-augmented generation]]** (also RAG): Searching a store of documents for the passages that fit a question, and giving them to the model with it. Mentioned in 9 notes.
- **[[c-test-time-compute|test-time compute]]** (also inference-time compute): Spending more computing while answering, such as thinking longer or trying several answers, to get a better one. Mentioned in 4 notes.

## Task

- **[[c-long-horizon-task|long-horizon task]]** (also long-horizon tasks, many-step task, many-step tasks): A task that takes many steps, or hours of work, so that small mistakes add up. Mentioned in 2 notes.

## Benchmark

- **[[c-arc-agi|ARC-AGI]]** (also ARC-AGI-1, ARC-AGI-2, ARC-AGI-3, ARC Prize): A set of visual puzzles, and later interactive games, that are easy for people and meant to test learning new skills. Mentioned in 7 notes.
- **[[c-chatbot-arena|Chatbot Arena]]** (also LMArena, LMSYS Arena, LM Arena): A public ranking of chat models from people voting between two anonymous answers to the same prompt. Mentioned in 2 notes.
- **[[c-gaia|GAIA]]**: A test of general AI assistants on real-world questions that need web browsing, tools and several steps. Mentioned in 11 notes.
- **[[c-gdpval|GDPval]]** (also GDPval-AA): OpenAI's test of AI on work products from 44 jobs, graded by experts in those jobs against work by people. Mentioned in 7 notes.
- **[[c-humanitys-last-exam|Humanity's Last Exam]]** (also HLE, HLE-Diamond): A set of very hard expert questions across many subjects, meant to outlast easier tests; reviewers found many of its answers wrong. Mentioned in 2 notes.
- **[[c-osworld|OSWorld]]** (also OSWorld-Verified, OSWorld 2.0, OSWorld 2.1): A test of agents using a real desktop computer, its apps and files, to finish everyday tasks. Mentioned in 2 notes.
- **[[c-remote-labor-index|Remote Labor Index]]** (also RLI): A test of whether AI agents can do whole paid freelance projects to a standard a client would accept. Mentioned in 1 note.
- **[[c-swe-bench|SWE-bench]]** (also SWE bench): A test of whether a model can fix real bugs taken from open-source projects. Mentioned in 12 notes.
- **[[c-swe-bench-pro|SWE-Bench Pro]]**: Scale AI's harder coding benchmark on new, partly private projects, named as SWE-bench Verified's replacement; audits found many broken tasks. Mentioned in 10 notes.
- **[[c-swe-bench-verified|SWE-bench Verified]]**: A 500-task subset of SWE-bench that people checked by hand; OpenAI stopped reporting it in February 2026 after finding leaked answers and flawed tests. Mentioned in 8 notes.
- **[[c-terminal-bench|Terminal-Bench]]** (also Terminal Bench): A test of agents doing real jobs in a computer's command line, re-released in new versions as top scores filled up. Mentioned in 5 notes.
- **[[c-tau-bench|τ-bench]]** (also tau-bench, τ²-bench, tau2-bench, τ³-bench, tau3-bench): Sierra's test of agents serving customers through tools and a simulated user, scored on whether they succeed every time. Mentioned in 7 notes.

## Metric

- **[[c-cost-per-token|cost per token]]** (also price per token, price per million tokens): What a model charges, or costs to run, for each piece of text it reads or writes. Mentioned in 2 notes.
- **[[c-metr-time-horizon|METR time horizon]]** (also 50% time horizon, task-completion time horizon, Time Horizon 1.1): How long a task, measured in the time a skilled person needs, an AI agent can finish half the time; METR tracks how fast it grows. Mentioned in 1 note.
- **[[c-pass-k|pass^k]]** (also pass^8): The chance an agent succeeds on every one of k tries at the same task, a measure of reliability; not pass@k, which needs only one success. Mentioned in 1 note.

## Term

- **[[c-ai-agent|AI agent]]** (also AI agents, agentic system): A system where a model picks its own next step, such as calling a tool, over many turns toward a goal. Mentioned in 18 notes.
- **[[c-benchmark-contamination|benchmark contamination]]** (also data contamination, test set leakage): When a benchmark's questions or answers end up in a model's training data, so its score overstates its skill. Mentioned in 4 notes.
- **[[c-benchmark-saturation|benchmark saturation]]** (also saturated benchmark, saturated benchmarks): When top models score near the ceiling of a benchmark, so it can no longer tell them apart. Mentioned in 1 note.
- **[[c-coding-agent|coding agent]]** (also coding agents, coding assistant): An AI agent that reads, writes and runs code in a project to finish a programming task. Mentioned in 25 notes.
- **[[c-context-window|context window]]** (also context length, long context): How much text a model can read at once, counted in tokens. Mentioned in 23 notes.
- **[[c-language-model|language model]]** (also large language model, language models): A model trained on text to predict what comes next, and so to write and answer. Mentioned in 46 notes.
- **[[c-reasoning-model|reasoning model]]** (also reasoning models, thinking model): A language model trained to work through a problem step by step before it gives its answer. Mentioned in 8 notes.
- **[[c-reward-hacking|reward hacking]]** (also specification gaming): When an AI system gets a high score by exploiting how it is checked rather than doing the task. Mentioned in 14 notes.
- **[[c-scaling-law|scaling law]]** (also scaling laws): A measured rule for how a model's quality grows as its size, data or compute grows. Mentioned in 7 notes.
- **[[c-small-language-model|small language model]]** (also small model, small models, SLM): A language model small enough to run on one ordinary computer or phone. Mentioned in 22 notes.
<!-- catalog:generated:end -->
