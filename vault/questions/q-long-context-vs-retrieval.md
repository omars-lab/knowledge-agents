---
id: q-long-context-vs-retrieval
question: When does a long context window replace searching for the right documents?
theme: t-adoption
status: open
state: accepted
weight: 0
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

- **Rank 7th of 16** (score 15): 2 separate speakers answer it; contested: 3 agree, 3 disagree; discussed in 29 web links (YouTube 15, Hacker News 13, arXiv 1); discussed on the web in the year before it was researched.
- **Answered here by** 2 speakers: [[sp-martin-keen]], [[sp-maya-murad]].
- **On the web** (checked 2026-11-28): 29 relevant links: Hacker News 13, arXiv 1, YouTube 15. First seen Feb 2024, last seen Oct 2026.
- **Where it comes up most:** Hacker News (13), IBM Technology (3), arXiv cs.CL (1), What's AI by Louis-François Bouchard (1).
- **What the links do:** 0 ask it, 23 discuss it, 6 answer it.
- **Couldn't check:** Reddit (HTTP 403 from reddit); X (X has no open search without a paid API key).

**Concepts:** [[c-context-window|context window]] (term) · [[c-rag|search-then-answer]] (method)

## Answers

### Agrees

- [[v-UabBYexBD4k-04]] Putting documents straight into the context removes the heavy machinery of a production retrieval system: chunking choices, an embedding model, a vector store, a reranker and keeping vectors in sync. (sp-martin-keen)
- [[v-UabBYexBD4k-05]] Semantic search is probabilistic, so retrieval can silently miss the document holding the answer; with long context there is no retrieval step to fail because the model sees everything. (sp-martin-keen)
- [[v-UabBYexBD4k-06]] Questions about what is missing, such as which security requirements were left out of a release, defeat retrieval because it returns isolated matching snippets; the model needs both full documents in context to spot the gap. (sp-martin-keen)

### Disagrees

- [[v-UabBYexBD4k-07]] Long context makes the model reprocess a large document, around 250K tokens for a 500-page manual, on every query, while retrieval pays that cost once at indexing; prompt caching helps only for static content. (sp-martin-keen)
- [[v-UabBYexBD4k-08]] As the context grows to hundreds of thousands of tokens, attention gets diluted and models often miss or hallucinate details buried mid-document, whereas retrieving a few relevant chunks removes the noise. (sp-martin-keen)
- [[v-UabBYexBD4k-09]] Enterprise data runs to terabytes or petabytes, far beyond even million-token windows, so a retrieval layer remains necessary to filter it down to what fits. (sp-martin-keen)

### Adds nuance

- [[v-F8NKVhkZZWI-01]] A model alone cannot answer questions about a person's private data, such as their remaining vacation days, so useful answers come from building a system that gives the model access to that data. (sp-maya-murad)
- [[v-UabBYexBD4k-01]] Because a model only knows what was in its training data up to a cutoff, recent events and private company data must be fed in at query time, either by retrieval or by placing documents in a long context. (sp-martin-keen)
- [[v-UabBYexBD4k-02]] Retrieval-augmented generation only works if the search step actually surfaces the right passages; long context skips the embedding model and database and leaves the model's attention to find the answer. (sp-martin-keen)
- [[v-UabBYexBD4k-03]] Early models held only about 4K tokens, which made retrieval unavoidable, but windows of a million or more tokens (around 700,000 words) now raise the question of whether retrieval is needless complexity. (sp-martin-keen)
- [[v-UabBYexBD4k-10]] The speaker's verdict: use long context for a bounded set of documents needing whole-document reasoning, like one legal contract or a book summary, and keep a vector database for open-ended enterprise knowledge. (sp-martin-keen)

## Depended on by

_Nothing depends on this yet._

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
