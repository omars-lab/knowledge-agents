---
id: q-agent-file-search-or-index
question: Should an agent find what it needs by searching files directly, or through a prebuilt search index?
theme: t-agents
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-long-context-vs-retrieval, reason: how an agent should search only matters once you know when searching beats putting everything in the prompt}
asked_by:
  - {source: v-RvkbPPZbPgc, at: 240}
  - {source: v-RvkbPPZbPgc, at: 719}
  - {source: v-UM6sFg_jdlE, at: 428}
search_terms: [grep vs semantic search coding agent, agent file system vs vector database, codebase indexing vs agentic search]
visibility: public
---

# Should an agent find what it needs by searching files directly, or through a prebuilt search index?

Some coding agents search the files fresh each session with plain text matching, while others build an index that finds passages by meaning ahead of time. Builders argue over which is cheaper, faster and more accurate as the pile of files grows.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 58th of 59** (score 11.8): 3 separate speakers answer it; answered by a source from the last 90 days of the catalog; discussed in 13 web links (YouTube 11, Hacker News 2); discussed on the web in the year before it was researched.
- **Answered here by** 3 speakers: [[sp-george-he]], [[sp-leonie-monigatti]], [[sp-roudy-khoury]].
- **On the web** (checked 2026-12-05): 13 relevant links: Hacker News 2, arXiv 0, YouTube 11. First seen Feb 2026, last seen Feb 2026.
- **Where it comes up most:** AI Engineer (3), Hacker News (2), takara-ai (1), The Hidden Layer: Decoding Artificial Intelligence (1).
- **What the links do:** 0 ask it, 8 discuss it, 5 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

**Concepts:** [[c-coding-agent|coding agents]] (term)

## Answers

### Agrees

- [[v-X4w2Pkz5tDY-15]] Complex documents with tables, charts or scans should be parsed once into structured text such as markdown that keeps their layout, so the agent need not reread costly binary content every time. (sp-george-he)
- [[v-pj4V994ub-Y-12]] Major coding-agent makers treat repository indexing as a core problem; GitHub Copilot found that changing only the retrieval, with the same harness and model, helped the agent complete tasks and understand code better. (unattributed)
- [[v-pj4V994ub-Y-13]] GitHub Copilot benchmarks code retrieval on its own, as a problem to solve before the agentic part, and keeps its index fresh while the agent works. (unattributed)
- [[v-pj4V994ub-Y-18]] Having the LLM first rewrite a natural-language request into a symbol-guided query helped the search reach relevant code faster and gave clearly better results than the other methods. (sp-roudy-khoury)

### Adds nuance

- [[v-X4w2Pkz5tDY-01]] Models have become much better at following instructions and navigating file systems with tools, yet searching large collections of complex documents remains an unsolved context problem for agents. (sp-george-he)
- [[v-X4w2Pkz5tDY-02]] Claude Code finds what it needs by globbing and grepping the local file system, which suits code because it is compact, already plain text and stored locally. (sp-george-he)
- [[v-X4w2Pkz5tDY-03]] Claude Code dropped a vector database less for accuracy than for upkeep: a prebuilt index is hard to keep in step with code that changes constantly. (sp-george-he)
- [[v-X4w2Pkz5tDY-04]] Skipping an index works for code only because repositories are small, semi-structured, local, and full of imports and tests that point an agent toward related files. (sp-george-he)
- [[v-X4w2Pkz5tDY-06]] Whether to search files directly or build an index depends on data size and curation effort: with roughly a hundred to a thousand files, plain file search inside the agent's context is fine. (sp-george-he)
- [[v-X4w2Pkz5tDY-07]] At thousands to millions of files an agent cannot afford to reread everything, so it needs an index that gives at least a rough direction of where to look. (sp-george-he)
- [[v-X4w2Pkz5tDY-11]] Rather than hard-coding a choice between vector search and file search, give the agent both kinds of tools and let it use semantic search to narrow scope, then grep and read files to ground answers. (sp-george-he)
- [[v-X4w2Pkz5tDY-12]] Documents like schematics, PDFs and slide decks are made for human eyes, so the pre-indexing step should also store rendered page screenshots the agent can search alongside text chunks. (sp-george-he)
- [[v-X4w2Pkz5tDY-13]] For enterprise search, fusing weighted keyword and vector results beats either alone on benchmarks, and reranking the top hundred hits with an LLM improves retrieval further. (sp-george-he)
- [[v-X4w2Pkz5tDY-14]] After an index points to a group of files, list, grep and read tools let the agent explore a shared remote file system, find related files search missed, and avoid pulling everything into context. (sp-george-he)
- [[v-X4w2Pkz5tDY-16]] Keeping a pre-built index fresh, including permission metadata from sources like SharePoint, is hard enough that it explains why Anthropic and others abandoned pre-indexing. (sp-george-he)
- [[v-X4w2Pkz5tDY-17]] At millions of documents across many customers, keep data on disk with a memory layer in front, and tag permission and other metadata at ingestion so the vector store can filter by it. (sp-george-he)
- [[v-X4w2Pkz5tDY-18]] With grep plus a read tool that takes an offset and length, an agent can work over remote file storage without downloading the data or spending tokens on whole files. (sp-george-he)
- [[v-X4w2Pkz5tDY-19]] Search locates information, but letting the agent trace answers back to specific files is what makes its results trustworthy. (sp-george-he)
- [[v-pj4V994ub-Y-08]] Grep-style search, which most coding agents use, matches exact strings or regexes quickly and cheaply with no infrastructure, but it has no ranking and no grasp of meaning. (unattributed)
- [[v-pj4V994ub-Y-09]] Graph or structural search over code, like what IDEs get from the language server protocol, lets an agent trace where a function is used or called, traversing code the way a person would. (unattributed)
- [[v-pj4V994ub-Y-10]] Semantic and hybrid search add matching on the intent of a task, but they cost more because they need embedding models and re-indexing whenever files change. (unattributed)
- [[v-pj4V994ub-Y-11]] Each search method suits a different need: grep for exact matches, lexical search for known identifiers, semantic search for vague natural-language questions, and structural search for navigating code. (unattributed)
- [[v-pj4V994ub-Y-15]] A good setup lets the agent pick a search method per task: grep for a known identifier, keyword search filtered to top hits, then expanding through the code graph to assemble context before the model acts. (unattributed)
- [[v-pj4V994ub-Y-17]] In their demo, hybrid search combined with code-graph expansion found an additional relevant class that plain lexical, tuned lexical, semantic and hybrid search all missed. (sp-roudy-khoury)
- [[v-pj4V994ub-Y-20]] Clean context guides the agent: grep hands the model every file containing the identifier, whereas ranked retrieval sends only what is relevant. (unattributed)
- [[v-ynJyIKwjonM-06]] In the demo, a plain semantic search tool failed on a specific keyword (a technique name), returning unrelated talks, showing a vector-only tool serves only a narrow set of queries and lacks keyword matching and filters. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-09]] Letting the search engine do counts and aggregations beats returning every matching record for the model to count, since models are poor at counting and long result lists fill the context window. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-10]] Models are generally good at navigating file systems and writing shell commands, so even the smallest model in the demo was enough for searching files through a shell tool. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-12]] With only exact-match grep, the agent fakes semantic search by trying long lists of synonyms; it found the answer, but this is inefficient and would not work for broad concepts. (sp-leonie-monigatti)
- [[v-ynJyIKwjonM-17]] A Vercel experiment reportedly found database tools best for analytical queries and file search good for quick lookups, but an agent with both a shell and a database tool was most accurate, checking database results via the shell. (sp-leonie-monigatti)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-05 for: "grep vs semantic search coding agent", "agent file system vs vector database", "codebase indexing vs agentic search".

### Discussed

- [Are Vector Databases Still Needed? RAG, AI Agents & Search](https://www.youtube.com/watch?v=rXFV1ivDe6c) (YouTube, IBM Technology, 604,864 views)
- [RAG is dead, right?? — Kuba Rogut, Turbopuffer](https://www.youtube.com/watch?v=UM6sFg_jdlE) (YouTube, AI Engineer, 37,041 views)
- [Agentic Search for Context Engineering — Leonie Monigatti, Elastic](https://www.youtube.com/watch?v=ynJyIKwjonM) (YouTube, AI Engineer, 31,201 views)
- [Qwen Gifts ZG: Local-First Semantic grep for You and Your AI Agent](https://www.youtube.com/watch?v=Cu_3RCWzMlU) (YouTube, Fahd Mirza, 9,937 views)
- [Beyond Grep: Semantic Code Search for Safer Change at Scale](https://www.youtube.com/watch?v=Q_zE2VjEkGg) (YouTube, Moderne and OpenRewrite, 379 views)
- [Grep vs Vector Search: The Battle for the Future of Agentic Search](https://www.youtube.com/watch?v=-kfj3m9Yto8) (YouTube, The Hidden Layer: Decoding Artificial Intelligence, 145 views)
- [Show HN: Vexp – graph-RAG context engine, 65-70% fewer tokens for AI agents](https://news.ycombinator.com/item?id=47113273) (Hacker News, Feb 2026, 3 points)
- [Show HN: Srclight – Deep code indexing MCP server (FTS5 and Tree-sitter)](https://news.ycombinator.com/item?id=47141625) (Hacker News, Feb 2026, 1 points)

### Answered

- [Why the Best AI Coding Tools Abandoned RAG (And What They Use Instead)](https://www.youtube.com/watch?v=60G93MXT4DI) (YouTube, Cole Medin, 69,915 views)
- [Grep or Embeddings? Agentic Search Over Company Documents — George He, LlamaIndex](https://www.youtube.com/watch?v=X4w2Pkz5tDY) (YouTube, AI Engineer, 29,897 views)
- [I Stopped Using Grep and My Agent Got 10x Faster](https://www.youtube.com/watch?v=gPeWb4_DMok) (YouTube, Better Stack, 18,051 views)
- [Semantic search vs grep in Claude Code, at a third of the cost](https://www.youtube.com/watch?v=rIKo3mxmVd0) (YouTube, takara-ai, 181 views)
- [Beyond Grep: Building Reliable Coding Agents with Better Search - Amine Gani & Roudy Khoury, Adelean](https://www.youtube.com/watch?v=pj4V994ub-Y) (YouTube, OpenSearch, 76 views)
<!-- catalog:generated:end -->
