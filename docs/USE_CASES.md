# Use Cases

A living catalog mapping each feature to its implementing code, tests, and evals.

## UC-1: Natural Language Note Query (Retired)

**What**: The one-shot question API (`POST /api/v1/notes/query` on `agentic-api`) with input and
output guardrails. Retired in Phase 8; UC-4, the Claude agent, answers the same questions.
See `docs/issues/retire-openai-agent-path.md`.

## UC-2: Knowledge Graph Building (Graphiti-Powered)

**What**: Build temporal knowledge graph from notes using Graphiti — automatic entity extraction, deduplication, temporal tracking, hybrid search
**Entry points**: `build_knowledge_graph` MCP tool, `scripts/seed_sections.py` Phase D, `scripts/spike_graphiti.py`
**Code**:
- Graphiti client: `src/knowledge_agents/claude_agent/graphiti_client.py`
- MCP tools: `src/knowledge_agents/claude_agent/tools.py` (build_knowledge_graph, query_knowledge_graph)
- Spike: `scripts/spike_graphiti.py`
**Models**: Qwen3.5-35B-A3B (extraction), Qwen3-Embedding-8B (embeddings)
**Docs**: `docs/GRAPHITI_INTEGRATION.md`
**Batch builder**: the `neo4j-graph-builder` service (`scripts/build_neo4j_graph.py`) calls LM Studio directly; `utils/graph_utils.py` holds its helpers

## UC-3: NotePlan File Ingestion (Existing)

**What**: Parse NotePlan markdown files, extract structure, seed DB + vector store
**Entry points**: `scripts/seed_database.py`, `scripts/seed_vector_store.py`
**Code**:
- Parser: `src/knowledge_agents/notes/parser.py`
- Traversal: `src/knowledge_agents/notes/traversal.py`
- Filter: `src/knowledge_agents/notes/filter.py`
- Generators: `src/knowledge_agents/notes/generators.py`
**Tests**: `tst/unit/notes/`

## UC-4: Interactive Claude Agent -- Note Search + Graph Exploration (NEW)

**What**: Multi-turn conversational agent that searches notes, builds graphs, and explores relationships
**Endpoint**: `POST /api/v1/chat` and `POST /api/v1/chat/stream` (claude-agent :8004)
**Code**:
- Agent: `src/knowledge_agents/claude_agent/agent.py`
- Tools: `src/knowledge_agents/claude_agent/tools.py`
- Server: `src/knowledge_agents/claude_agent/server.py`
- Prompts: `src/knowledge_agents/claude_agent/prompts.py`
- Config: `src/knowledge_agents/claude_agent/config.py`
**Tests**: `tst/unit/claude_agent/`, `tst/integration/claude_agent/`
**Evals**: `evals/claude_agent/`

## UC-5: Vector + Graph Combined Query (NEW)

**What**: Use Qdrant to find relevant notes, then Neo4j to explore entity relationships
**How**: Claude agent chains `semantic_search` -> `read_note` -> `build_knowledge_graph` -> `query_knowledge_graph`
**Code**: Orchestrated by Claude agent via tools in `src/knowledge_agents/claude_agent/tools.py`
**Reuses**: `graph_utils.create_graph_nodes_and_relationships()`, `notes.parser.read_noteplan_file()`

## UC-6: Section-Level Note Indexing (NEW)

**What**: Parse NotePlan files into heading-level sections, optionally summarize via local LLM, embed, and store in Qdrant + Neo4j
**Pipeline**: `scripts/seed_sections.py` — 4-phase (parse → summarize → embed → store)
**Code**:
- Types: `src/knowledge_agents/types/section.py`
- Splitting: `src/knowledge_agents/utils/text_splitters.py` (heading paths)
- Summarizer: `src/knowledge_agents/services/summarizer.py`
- Delta tracking: `src/knowledge_agents/utils/delta_tracker.py`
- Graph storage: `src/knowledge_agents/utils/graph_utils.py` (Section nodes)
**Models**: Qwen3.5-35B-A3B (summarization), Qwen3-Embedding-8B (embeddings)
**Docs**: `docs/SECTION_INDEXING_PIPELINE.md`

## UC-7: LLM Observability via Langfuse (NEW)

**What**: Trace every LLM call with input/output/cost/tools, visualize multi-turn agent sessions, track quality over time
**URL**: http://localhost:3210 (admin@localhost.dev, password LANGFUSE_ADMIN_PASSWORD in .env)
**Code**:
- Tracing utility: `src/knowledge_agents/utils/langfuse_trace.py`
- Agent instrumentation: `src/knowledge_agents/claude_agent/agent.py`
- Summarizer instrumentation: `src/knowledge_agents/services/summarizer.py`
**Stack**: Langfuse v3 + ClickHouse + Redis + MinIO (shares existing Postgres)
**Docs**: `docs/OBSERVABILITY.md`

## UC-8: Model Configuration Evals (NEW)

**What**: A/B compare LM Studio model configs (temperature, thinking mode, model size) for summarization quality, with scores posted to Langfuse
**Commands**: `make model-eval`, `make model-eval-config CONFIG="9b"`, `make model-eval-report`
**Code**:
- Runner: `evals/model_config/runner.py` (config sweep, calls summarizer directly)
- Scorer: `evals/model_config/scorer.py` (conciseness, non-empty, ROUGE-L, LLM grading)
- Configs: `evals/model_config/configs.py` (5 configs: temperature sweep + thinking + model comparison)
- Dataset: `evals/model_config/datasets/summarization.json` (made-up note sections; the real ones were removed because this repo is public)
**Results**: Scores in Langfuse (180+ scores), JSON in `evals/model_config/results/`, markdown report
**Outcome**: Qwen3.5-9B selected over 35B-A3B (0.71 vs 0.64 overall, 100% vs 90% non-empty)
**Docs**: `docs/MODEL_DECISIONS.md`

## UC-9: Question Catalog Vault (NEW)

**What**: An Obsidian vault of the key questions in AI, each with the claims that answer it (who said it, agree / disagree / nuance, a link to the moment in the video), ranked and linked by "answer this one first" dependencies
**Commands**: `make vault-check`, `make vault-build`
**Code**:
- Package: `src/knowledge_agents/catalog/` (vault reader, dependency graph, rank, generated sections, checker)
- Vault: `vault/` (seed questions and themes, all `state: proposed`)
- Commit hook: `scripts/hooks/pre-commit-public-check.sh`; CI: `.github/workflows/public-check.yml`
**Tests**: `tst/unit/catalog/test_catalog.py` (made-up vault)
**Docs**: `docs/CATALOG.md`, `docs/plans/question-catalog.md`

## UC-10: How Much a Question Is Discussed on the Web (NEW)

**What**: For each public question, search Hacker News, arXiv and YouTube; a judge agent labels each result as asking, discussing or answering it; the question page shows an "At a glance" box (rank and why, link counts by site, first and last seen, sites that couldn't be checked) and the links, and the rank gains up to 5 points from them
**Commands**: `/research-questions <id|all>`, `make research-fetch Q=<id>` (or `ALL=1`), `make research-merge Q=<id>`
**Code**:
- Fetch and merge: `.claude/skills/research-questions/scripts/research.py`
- Judge: `.claude/agents/discussion-judge.md`
- Research file shape and rules: `src/knowledge_agents/catalog/discussion.py`; rank: `catalog/rank.py`; page sections: `catalog/generate.py`
- Stored results: `vault/research/<question id>.yaml`
**Tests**: `tst/unit/catalog/test_catalog.py` (research tests, made-up links)
**Docs**: `docs/CATALOG.md` ("Research file", "Rank"), `.claude/goals/question-pages.md`

## UC-11: NotePlan Notes as a Catalog Source (NEW)

**What**: Read a NotePlan note from a folder Omar has approved, cut it by heading, have the claim reader write paraphrased claims against the public questions, and keep them in the git-ignored `vault/private/` until Omar reads the preview and says yes to making them public
**Commands**: `make note-prepare NOTE="<path>"`, `make note-merge ID=<id> [DRY=1]`, `make vault-promote NOTE=<id> [GO=1]`
**Code**:
- Approved folders: `config/noteplan_sources.yaml` (empty until Omar adds one); reading and cutting: `src/knowledge_agents/catalog/note_source.py`
- Prepare and merge: `.claude/skills/ingest-source/scripts/ingest_note.py`; claim checks: `catalog/claims.py`
- Promote: `src/knowledge_agents/catalog/promote.py`, `.claude/skills/ingest-source/scripts/promote_note.py`
- Read step: `.claude/agents/claim-reader.md`
**Tests**: `tst/unit/catalog/test_note_source.py`, `tst/unit/catalog/test_promote.py`, note tests in `tst/unit/catalog/test_claims.py` (made-up notes)
**Docs**: `.claude/skills/ingest-source/SKILL.md` ("A NotePlan note"), `docs/CATALOG.md`

## UC-12: Organise the Questions (NEW)

**What**: A model reads every public question and suggests new questions that sources raised, "answer this one first" links with a reason, theme moves, merges and splits. Each suggestion waits on `vault/review.md` for Omar's yes or no; a yes is applied after it passes every rule on a copy of the vault, a no is kept so it is never suggested again
**Commands**: `make organize-prepare`, `make organize-merge [DRY=1]`, `make organize-list`, `make organize-accept S=<id>`, `make organize-decline S=<id>`
**Code**:
- Rules, merge, line-by-line edits, review section: `src/knowledge_agents/catalog/suggestions.py`
- Try on a copy, then for real (shared with promote): `src/knowledge_agents/catalog/trial.py`
- Script: `.claude/skills/organize-questions/scripts/organize.py`; agent: `.claude/agents/question-organizer.md`
**Tests**: `tst/unit/catalog/test_suggestions.py` (made-up questions)
**Docs**: `.claude/skills/organize-questions/SKILL.md`, `docs/CATALOG.md` ("Suggestions file")

## UC-12a: Say Yes or No on a Page (NEW)

**What**: http://127.0.0.1:7140/decide (local site only) shows every open suggestion and proposed question or concept as a card: what it is, why, what a yes and a no would do, a note box, and Yes and No buttons. A button leaves a page comment ("Yes to s-006: …"); the watcher hands it to Claude, who applies it and replies on the card. The page changes nothing itself
**Commands**: `make site-build`, `make site-serve`
**Code**:
- Page: `src/knowledge_agents/catalog/review_page.py`
- Added to the local build only: `add_local_pages` in `.claude/skills/publish-hub/scripts/site.py`
**Tests**: `tst/unit/catalog/test_review_page.py` (made-up vault)
**Docs**: `docs/issues/decisions-on-the-page.md`, `.claude/skills/organize-questions/SKILL.md` step 4

## UC-13: Claim Cards to Share (NEW)

**What**: One card per public claim: the question, the paraphrased answer with its stance, who said it and on which channel, and the moment in the video with its link. Drawn as PNGs at 1080×1350, 1200×1200 and 1600×900 with alt text, and shown on the catalog site's Cards page. Built from public notes only; the build stops if a card holds private text or its text does not fit
**Commands**: `make cards [ONLY="<claim ids>"]`, then `make site-build`
**Code**:
- What a card says, its HTML, the Cards page: `src/knowledge_agents/catalog/cards.py`
- Private-text scan shared with the site: `src/knowledge_agents/catalog/leaks.py`
- Drawing with headless Chrome: `.claude/skills/make-cards/scripts/cards.py`; site copy: `copy_cards` in `.claude/skills/publish-hub/scripts/site.py`
**Tests**: `tst/unit/catalog/test_cards.py` (made-up claims)
**Docs**: `.claude/skills/make-cards/SKILL.md`, `docs/CATALOG.md`

## UC-14: Export for the Social Presence Hub (NEW)

**What**: One generated JSON file the social hub reads: the public questions in rank order with their reasons and dependencies, the claims that answer them with speaker, video, timestamped link and stance, and each claim's card pictures. Public notes only; the file is refused if `vault-check` finds a problem or the private-text scan finds anything in it
**Commands**: `make cards` (for the card paths), then `make catalog-export` → `build/catalog/export.json`
**Code**:
- Building and writing the file: `src/knowledge_agents/catalog/export.py`
- The command: `export` in `src/knowledge_agents/catalog/__main__.py`
**Tests**: `tst/unit/catalog/test_export.py` (made-up vault)
**Docs**: `docs/CATALOG.md` ("Export file")

## UC-15: Ask the Agent About the Question Catalog (NEW)

**What**: The Claude agent answers "what are the open questions about X, and who answers them?" from the public catalog. Five tools: search questions by shared words and by glossary terms under any of their names (so "RAG" finds the question about long context versus retrieval, which never says RAG; a broader term reaches its narrower terms' questions), or list the top ranked; read one question with its claims grouped by stance; the questions to answer first and the ones that lean on it; claims that make a similar point; and look up a glossary term by any name, with its definition, broader and narrower terms and the questions it reaches. Public notes only: each tool builds the export and scans its answer for private text before it goes to the Claude API
**Commands**: `python -m knowledge_agents.claude_agent.runners --runner cli "What are the top open questions about agents?"` from the repo root (`CLAUDE_AGENT_VAULT_DIR` points elsewhere)
**Code**:
- Lookups over the export: `src/knowledge_agents/catalog/lookup.py`
- The tools, registered in `ALL_TOOLS`: `src/knowledge_agents/claude_agent/catalog_tools.py`
**Tests**: `tst/unit/catalog/test_lookup.py`, `tst/unit/claude_agent/test_catalog_tools.py` (made-up vault)
**Docs**: `docs/CLAUDE_AGENT_ARCHITECTURE.md` ("Tools")
