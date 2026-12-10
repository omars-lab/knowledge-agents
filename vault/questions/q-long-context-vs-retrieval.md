---
id: q-long-context-vs-retrieval
question: When does a long context window replace searching for the right documents?
theme: t-adoption
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-cost-of-intelligence, reason: putting everything in the prompt is a cost question}
asked_by: []
search_terms: [long context vs rag, is rag dead, long context window retrieval]
visibility: public
---

# When does a long context window replace searching for the right documents?

Models can now read whole books at once. Is search-then-answer still worth building?

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 13th of 59** (score 39.5): 13 separate speakers answer it; 1 question depends on it; contested: 3 agree, 30 disagree; answered by a source from the last 90 days of the catalog; discussed in 29 web links (YouTube 15, Hacker News 13, arXiv 1); discussed on the web in the year before it was researched.
- **Answered here by** 13 speakers: [[sp-chelsea-finn]], [[sp-dario-amodei]], [[sp-fernando-rejon-barrera]], [[sp-george-he]], [[sp-ilija-lichkovski]], [[sp-jeff-huber]], [[sp-kuba-rogut]], [[sp-leonie-monigatti]], [[sp-martin-keen]], [[sp-maya-murad]], [[sp-ofer-mendelevitch]], [[sp-pedram-razavi]], [[sp-roudy-khoury]].
- **On the web** (checked 2026-11-28): 29 relevant links: Hacker News 13, arXiv 1, YouTube 15. First seen Feb 2024, last seen Oct 2026.
- **Where it comes up most:** Hacker News (13), IBM Technology (3), arXiv cs.CL (1), What's AI by Louis-François Bouchard (1).
- **What the links do:** 0 ask it, 23 discuss it, 6 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

**Concepts:** [[c-context-window|context window]] (term) · [[c-rag|search-then-answer]] (method)

## Answers

### Agrees

- [[v-UabBYexBD4k-04]] Putting documents straight into the context removes the heavy machinery of a production retrieval system: chunking choices, an embedding model, a vector store, a reranker and keeping vectors in sync. (sp-martin-keen)
- [[v-UabBYexBD4k-05]] Semantic search is probabilistic, so retrieval can silently miss the document holding the answer; with long context there is no retrieval step to fail because the model sees everything. (sp-martin-keen)
- [[v-UabBYexBD4k-06]] Questions about what is missing, such as which security requirements were left out of a release, defeat retrieval because it returns isolated matching snippets; the model needs both full documents in context to spot the gap. (sp-martin-keen)

### Disagrees

- [[v-RvkbPPZbPgc-02]] Chroma's context rot report found that model performance falls steeply as more tokens fill the context window, so models cannot attend well to large contexts. (sp-jeff-huber)
- [[v-RvkbPPZbPgc-03]] Builders put the point where models start failing somewhere between 20K and 120K tokens; no one trusts a million tokens, despite labs citing near-perfect needle-in-a-haystack scores for 10M. (sp-jeff-huber)
- [[v-RvkbPPZbPgc-05]] The speaker's default for most cases is agentic search backed by hybrid search, arguing finding context is much easier in 2026 than in 2023. (sp-jeff-huber)
- [[v-RvkbPPZbPgc-07]] Agent memory, context compaction and distillation are the same search problem: picking the few hundred tokens worth injecting from perhaps a million stored ones. (unattributed)
- [[v-UM6sFg_jdlE-01]] Despite the online refrain that retrieval is obsolete, hybrid retrieval with many search tools is becoming the standard approach for serious agent-driven search. (sp-kuba-rogut)
- [[v-UM6sFg_jdlE-02]] Search interest in retrieval-augmented generation hit a new inflection in mid-2025 and climbed sharply, which cuts against social media claims that it is dead. (sp-kuba-rogut)
- [[v-UM6sFg_jdlE-04]] Cursor reports that adding semantic search raised answer accuracy by roughly 12 to 13 percent on average across models on its internal context benchmark. (sp-kuba-rogut)
- [[v-UM6sFg_jdlE-05]] For Cursor's own Composer model semantic search gave nearly a 24 percent accuracy gain, and an online A/B test showed 2.6 percent better code retention and 2.2 percent fewer dissatisfied requests, diluted because few queries need it. (sp-kuba-rogut)
- [[v-UM6sFg_jdlE-08]] Single-shot vector search dumped into the context window worked in 2023 and early 2024, but sophisticated users now run agentic search and see large performance gains. (sp-kuba-rogut)
- [[v-UM6sFg_jdlE-09]] Retrieval has become an iterative multi-step loop in which agents reason, choose semantic or full-text search as needed, and fetch only what the task requires, rather than one vector database call. (sp-kuba-rogut)
- [[v-UM6sFg_jdlE-10]] Citing Jeff Dean, even a trillion-token context window would not remove the need for staged retrieval: what matters is narrowing huge corpora down to the right million tokens to pass in. (sp-kuba-rogut)
- [[v-UabBYexBD4k-07]] Long context makes the model reprocess a large document, around 250K tokens for a 500-page manual, on every query, while retrieval pays that cost once at indexing; prompt caching helps only for static content. (sp-martin-keen)
- [[v-UabBYexBD4k-08]] As the context grows to hundreds of thousands of tokens, attention gets diluted and models often miss or hallucinate details buried mid-document, whereas retrieving a few relevant chunks removes the noise. (sp-martin-keen)
- [[v-UabBYexBD4k-09]] Enterprise data runs to terabytes or petabytes, far beyond even million-token windows, so a retrieval layer remains necessary to filter it down to what fits. (sp-martin-keen)
- [[v-X4w2Pkz5tDY-05]] Company data mixing PDFs, slides, images and diagrams has no tidy folder structure to grep, needs access control and is too large to handle locally, so it calls for a maintained retrieval system. (sp-george-he)
- [[v-X4w2Pkz5tDY-08]] Context windows grew from about 100K to a million tokens, but the real question is cost: whether you want to pay to push all those tokens or raw binaries through the model. (sp-george-he)
- [[v-X4w2Pkz5tDY-09]] Using the model's context to ingest and search documents gets very expensive; a pre-built index avoids reprocessing the same documents on every query. (sp-george-he)
- [[v-X4w2Pkz5tDY-15]] Complex documents with tables, charts or scans should be parsed once into structured text such as markdown that keeps their layout, so the agent need not reread costly binary content every time. (sp-george-he)
- [[v-XcuGS5vcPdU-03]] Higher retrieval precision means less irrelevant material lands in the answering agent's context window, so pulling only the right passages matters rather than passing in more. (sp-pedram-razavi)
- [[v-pj4V994ub-Y-03]] In a big codebase many files share the same keyword, such as tests and plugin implementations of a cache, so agents often start editing the wrong file, and adding more files only makes the context noisier. (unattributed)
- [[v-pj4V994ub-Y-04]] Loading an entire codebase into a million-token context window did not solve the problem: the agent had more material but still had to work out which parts mattered. (unattributed)
- [[v-pj4V994ub-Y-05]] In production code, tests and mocks outnumber the implementation, so in a full-context dump the code to change gets buried and lost in the middle; choosing what to show is a retrieval and ranking problem. (unattributed)
- [[v-pj4V994ub-Y-06]] Filling a huge context window means resending and reprocessing all those tokens on every request, which adds latency and cost even with caching. (unattributed)
- [[v-pj4V994ub-Y-07]] Developers learn a large project by following relationships, from an endpoint through the classes it calls, not by reading code as flat text, so agents should be given that structural knowledge too. (unattributed)
- [[v-pj4V994ub-Y-15]] A good setup lets the agent pick a search method per task: grep for a known identifier, keyword search filtered to top hits, then expanding through the code graph to assemble context before the model acts. (unattributed)
- [[v-pj4V994ub-Y-19]] On one task, giving a Codex model structure-assisted search cut token use by about 20 percent and finished about 13 percent faster, with both models tested still solving the task. (sp-roudy-khoury)
- [[v-pj4V994ub-Y-20]] Clean context guides the agent: grep hands the model every file containing the identifier, whereas ranked retrieval sends only what is relevant. (unattributed)
- [[v-pj4V994ub-Y-21]] Even when the right class ranks first, retrieved results still need filtering to strip noise such as tests and sibling implementations before the code goes to the model. (unattributed)
- [[v-ynJyIKwjonM-01]] The speaker argues context engineering is mostly about search: the tools that pick which pieces from many sources enter the context window do most of the work, so they deserve more credit. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-09]] Letting the search engine do counts and aggregations beats returning every matching record for the model to count, since models are poor at counting and long result lists fill the context window. (sp-leonie-monigatti)

### Adds nuance

- [[v-21EYKqUsPfg-28]] In an LLM, information picked up on the job has to sit in the context window, whereas a continual learner would absorb it into its weights as a policy fitted to its environment. (unattributed)
- [[v-AQZF_jJeMJs-16]] Knowledge an agent gathers can live only in a markdown file or its context, and the context does not reach far enough to replace learning it into the model. (unattributed)
- [[v-F8NKVhkZZWI-01]] A model alone cannot answer questions about a person's private data, such as their remaining vacation days, so useful answers come from building a system that gives the model access to that data. (sp-maya-murad)
- [[v-Iif64GuH5m4-02]] Retrieval-augmented generation pauses the model to fetch relevant chunks from your own, often private, data so it answers from those facts rather than only its internal knowledge. (sp-ofer-mendelevitch)
- [[v-Iif64GuH5m4-04]] Retrieval needs no training step, so private data never leaks into future models, and the retriever can filter documents per user so answers respect each person's access rights. (sp-ofer-mendelevitch)
- [[v-NUd8fZvGC7A-05]] Much of the value in coding tools comes from the application layer's context engineering: packaging a representation of the whole codebase into the context window so the model does not start from zero each task. (unattributed)
- [[v-UM6sFg_jdlE-03]] Retrieval is broader than vector lookup: it includes BM25 full-text search, grep, globbing, regex and filters, and agentic search means giving an agent such tools to iteratively find and reason over context. (sp-kuba-rogut)
- [[v-UM6sFg_jdlE-06]] Claude Code's early versions tried retrieval over a local vector database but dropped it because it did not work well for them, relying on file search instead. (sp-kuba-rogut)
- [[v-UM6sFg_jdlE-07]] Grep-and-read discovery repeats the same token-costly exploration every session for every developer, while an embedding index is a one-time upfront cost that later queries reuse cheaply, acting as cached compute. (sp-kuba-rogut)
- [[v-UabBYexBD4k-01]] Because a model only knows what was in its training data up to a cutoff, recent events and private company data must be fed in at query time, either by retrieval or by placing documents in a long context. (sp-martin-keen)
- [[v-UabBYexBD4k-02]] Retrieval-augmented generation only works if the search step actually surfaces the right passages; long context skips the embedding model and database and leaves the model's attention to find the answer. (sp-martin-keen)
- [[v-UabBYexBD4k-03]] Early models held only about 4K tokens, which made retrieval unavoidable, but windows of a million or more tokens (around 700,000 words) now raise the question of whether retrieval is needless complexity. (sp-martin-keen)
- [[v-UabBYexBD4k-10]] The speaker's verdict: use long context for a bounded set of documents needing whole-document reasoning, like one legal contract or a book summary, and keep a vector database for open-ended enterprise knowledge. (sp-martin-keen)
- [[v-X4w2Pkz5tDY-06]] Whether to search files directly or build an index depends on data size and curation effort: with roughly a hundred to a thousand files, plain file search inside the agent's context is fine. (sp-george-he)
- [[v-X4w2Pkz5tDY-10]] Handing document reading to sub-agents on cheaper models only partly helps, since each sub-agent still needs full context, making them heavy in tokens and latency. (sp-george-he)
- [[v-XcuGS5vcPdU-10]] Stronger agents make fewer but more specific retrieval calls, search again when things change, and know when to stop, while weaker ones are overeager and take actions the user did not ask for. (sp-pedram-razavi)
- [[v-Z0x99Uu4rJc-04]] Nothing fundamental blocks longer context windows: you train at longer lengths and learn to serve them at inference, and both are engineering problems labs are working on. (sp-dario-amodei)
- [[v-Z0x99Uu4rJc-05]] Context windows grew from about 2,000 tokens with GPT-3 to 128K with GPT-4 Turbo between 2020 and 2023, then stayed roughly flat, and beyond that users report the model handles the full context worse. (unattributed)
- [[v-Z0x99Uu4rJc-06]] Serving long context is an inference and memory problem, since the whole KV cache must be held and shuffled across GPUs, rather than an open research question. (sp-dario-amodei)
- [[v-Z0x99Uu4rJc-07]] Quality loss at long context may come from training at a short length and serving at a longer one; training at long lengths is harder but would reduce that degradation. (sp-dario-amodei)
- [[v-cRZNwgvcWUg-13]] Most robot foundation models have no memory, which suffices for short repetitive skills, but multi-step tasks need memory; naively feeding ten seconds of multi-camera video would cost about half a million tokens. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-14]] Rather than one huge context, robot memory can work at several time scales: a compact ten-second video memory plus text summaries of what happened over minutes or hours. (sp-chelsea-finn)
- [[v-kIvjiH8yJoU-02]] Retrieval-augmented generation never required vector search; vector lookup was just the simplest early option, and today the model itself picks among search tools such as BM25, vector or hybrid. (sp-fernando-rejon-barrera)
- [[v-loXZk5uYWLE-09]] Memory built into the weights gives automatic recall that improves as memory grows, whereas an external memory store tends to get harder to retrieve from the bigger it becomes. (sp-ilija-lichkovski)
- [[v-pj4V994ub-Y-23]] Retrieval for agents carries running costs: indices, code graphs and embeddings must be kept in sync with the agent's edits or it acts on stale code, plus extra storage, hosting and search latency. (unattributed)
- [[v-ynJyIKwjonM-02]] A fixed retrieval pipeline searches on every message even when no context is needed, which can confuse the model, and searches only once, which fails multi-hop questions; agentic retrieval lets the agent decide whether and how often to search. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-18]] Agents now reason well enough to discard irrelevant search hits, but in long conversations those leftover results stay in the context window and can confuse the agent, so thresholds depend on the use case. (sp-leonie-monigatti)

## Depended on by

- [[q-agent-file-search-or-index]]

## Where it's discussed on the web

Searched 2026-11-28 for: "long context vs rag", "is rag dead", "long context window retrieval".

### Discussed

- [Are Vector Databases Still Needed? RAG, AI Agents & Search](https://www.youtube.com/watch?v=rXFV1ivDe6c) (YouTube, IBM Technology, 595,424 views)
- [Is RAG Dead? How Top Companies Build in 2026 Explained](https://www.youtube.com/watch?v=FJQTT2B-imk) (YouTube, Aish Reganti, 134,912 views)
- [RAG is dead, right?? — Kuba Rogut, Turbopuffer](https://www.youtube.com/watch?v=UM6sFg_jdlE) (YouTube, AI Engineer, 36,830 views)
- [CAG vs Long Context: How AI Models Use and Remember Information](https://www.youtube.com/watch?v=B_RrXwDupIg) (YouTube, IBM Technology, 34,290 views)
- [RAG vs. Long Context Models: Is Retrieval-Augmented Generation Dead?](https://www.youtube.com/watch?v=qN3vhWlzd4A) (YouTube, What's AI by Louis-François Bouchard, 31,690 views)
- [RAG is Dead: Jeff Huber (Chroma) on Building Agentic Search](https://www.youtube.com/watch?v=RvkbPPZbPgc) (YouTube, Mastra, 10,687 views)
- [Is RAG dead? Agentic retrieval explained](https://www.youtube.com/watch?v=j4q0hHVdHMk) (YouTube, Tech Wizzdom, 2,035 views)
- [RAG Is Dead? Why Context Engineering Is King in 2026](https://www.youtube.com/watch?v=VKPdMqxx634) (YouTube, Refreshing AI Latest, 744 views)
- and 15 more in `vault/research/q-long-context-vs-retrieval.yaml`

### Answered

- [Is RAG Still Needed? Choosing the Best Approach for LLMs](https://www.youtube.com/watch?v=UabBYexBD4k) (YouTube, IBM Technology, 1,144,222 views)
- [Is RAG Dead? | RAG vs Long Context Explained](https://www.youtube.com/watch?v=8Jm4RQW8TIY) (YouTube, CodeCraft Academy, 440 views)
- [Long Context vs RAG | Which LLM Knowledge Retrieval Approach Should You Choose? | Uplatz](https://www.youtube.com/watch?v=A6_JNMsxC7Y) (YouTube, Uplatz, 157 views)
- [RAG vs Long Context: Head-to-Head Comparison](https://www.youtube.com/watch?v=o5_Vo1kQRA4) (YouTube, Standarity, 52 views)
- [Long Context vs. RAG for LLMs: An Evaluation and Revisits](https://news.ycombinator.com/item?id=42611325) (Hacker News, Jan 2025, 3 points)
- [Long Context vs. RAG for LLMs: An Evaluation and Revisits](https://arxiv.org/abs/2501.01880v1) (arXiv, arXiv cs.CL, Dec 2024)
<!-- catalog:generated:end -->
