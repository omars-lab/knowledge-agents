# Retiring the old OpenAI-library path

Status: in progress (Phase 8 of `docs/plans/question-catalog.md`), branch `phase8/retire-openai-path`.

## What goes

The first version of this repo answered questions about notes through a FastAPI app built on the
OpenAI Agents library: `agentic-api` (ports 8001/8002), with input and output guardrails, talking to
the local models through a LiteLLM proxy (`llm-proxy`, port 4000), and tested from a `test`
container. The Claude agent (`claude-agent`, port 8004) replaced it for the chat page, and from
2026-11-29 the chat page calls only the Claude agent. Nothing outside this repo calls 8001 or 4000
(checked: `chat/chat.js`, the Kong routes in `docs/ARCHITECTURE.md`, the skills).

## What the survey found (2026-11-29)

A read-only survey of the import graph, compose file, Makefile and tests turned up six places where
deleting the old path as first planned would break code that stays:

1. **The `neo4j-graph-builder` service runs on the old code.** `scripts/build_neo4j_graph.py` →
   `seed_graph_database.py` → `utils/graph_utils.extract_from_note_file` →
   `agents/graph_builder_agent.py`, which uses the Agents library and `LitellmModel` through the
   proxy. So the graph builder has to be moved to call LM Studio directly before `agents/` goes.
2. **Package `__init__` files import eagerly.** `services/__init__`, `utils/__init__`,
   `types/__init__`, `clients/__init__`, `prompts/__init__`, `tools/__init__` and
   `database/queries/__init__` pull in old-path modules, and the Claude agent and
   `scripts/seed_sections.py` import through them. These are emptied first.
3. **Kept Make targets run in the `test` container** (the catalog eval, format, lint, type-check),
   and that container depends on `llm-proxy` and `agentic-api`.
4. **Other compose services point at the removed ones** (`prometheus`, `seeder` and the graph
   builder's `depends_on`, the Claude agent's proxy embedding settings).
5. **The integration tests' shared fixtures need the proxy.** `fixtures/litellm_api_key.py` is
   autouse and fails a test when `llm-proxy` is down, so even the kept Claude-agent integration
   tests need the proxy today.
6. **A plain URL swap picks the wrong embedding model.** `utils/vector_store_utils.py` treats a
   client as "the proxy" only when its address contains `llm-proxy` or `:4000`; any other address
   switches to an OpenAI model name. The direct LM Studio path has to say so explicitly.

## Approach

In order, each step checked before the next:

1. Empty the eager `__init__` files, so each module is imported by its own path.
2. Move the two proxy users to LM Studio directly:
   - `scripts/seed_sections.py`: stop passing the proxy URL to the summarizer (its own defaults
     already call LM Studio) and embed through LM Studio's `/v1` with the model's LM Studio id.
   - the graph builder: replace the Agents-library call with one chat-completions call to LM
     Studio that returns the same JSON shape.
3. Rework the integration fixtures so nothing autouse needs the proxy.
4. Delete the old path's code, compose services, Make targets, Dockerfile targets, config and
   tests (the test list is below, shared with Omar before deleting, as he asked).
5. Update the living docs, `hub.yaml` ports and `CLAUDE.md`.

## Done in the first commit (steps 1–3)

Nothing is deleted yet; this commit only moves what stays off the proxy, so it can be checked on
its own.

- **Package `__init__` files emptied** (clients, config, services, utils, types, prompts, tools,
  database/queries). Every module is now imported by its own path.
- **The graph builder rewritten.** New `services/graph_extractor.py` makes one chat-completions call
  to LM Studio with thinking turned off and `max_tokens=8000` (Qwen3.5 spends ~1000 tokens thinking
  even when told not to; see CLAUDE.md gotcha 11), then reads the JSON out of the reply. An empty
  reply or a reply that is not the graph shape raises `GraphExtractionError` and logs
  `ev=graph_empty_reply`, instead of writing an empty graph. `utils/graph_utils.py` calls it and
  logs `ev=graph_note_failed` per note that fails. 9 unit tests on made-up notes.
- **Scripts repointed** (`seed_sections`, `seed_graph_database`, `seed_vector_store`,
  `seed_neo4j_vector_store`, `query_neo4j_graph`): they call LM Studio directly and pass the
  embedding model's LM Studio id explicitly, so finding 6 above can't pick an OpenAI model name.
  The LangChain imports moved from the old `langchain.*` paths to `langchain_community` /
  `langchain_core`.
- **`utils/data_persistence.py`** uses the same direct client.
- **The note's content hash is part of the graph MERGE**, so re-running the builder on an
  unchanged note does not add a second copy of it.
- **`config/api_config.py`**: the OpenAI key is optional; only the retired code needed it.
- **Integration fixtures**: nothing autouse needs the proxy any more, and the HTTP client waits for
  Postgres to be ready instead of failing on the first try.
- **The `test` container stays**, since the catalog eval, format, lint and type-check run in it.
  Only its `depends_on` on `llm-proxy` and `agentic-api` goes (in the delete commit).
- **Notebooks** use LM Studio through the clients `00-import` makes (`embed_client`,
  `graph_client`, `EMBED_MODEL`), and the Qdrant notebook makes its own `VectorStoreClientManager`
  instead of the retired `Dependencies` object.

Checks: `make public-check` (495 files, 0 problems), `make unit-tests` (479 passed, 26 skipped,
0 failed).

## Seen while deploying

The Mac Studio's image build downloads the CUDA builds of torch (several hundred MB of `nvidia_*`
wheels each), which a Mac never uses. Trimming torch, or pinning its CPU build, is a later step of
this phase.

## Tests deleted

Deleting these was OK'd by Omar on 2026-11-29. Each one tested only code this phase removed.

| Test file | What it tested (removed) |
|---|---|
| `tst/integration/agents/test_note_query_agent.py` | the OpenAI note-query agent (`agents/note_query_agent.py`) |
| `tst/integration/api/test_api_base_endpoints.py` | the old FastAPI app's base routes (`main.py`, `routers/base.py`) |
| `tst/integration/api/test_api_metric_endpoints.py` | its `/metrics` route (`metrics.py`) |
| `tst/integration/api/test_note_query_api.py` | `/api/v1/notes/query` (`routers/note_query.py`) |
| `tst/integration/database/test_vector_store.py` | the agents-library vector-store query (`database/queries/query_vector_store.py`) |
| `tst/integration/tools/test_noteplan_tools.py` | the agents-library NotePlan tools (`tools/noteplan_tools.py`) |
| `tst/integration/tools/test_tidy_mcp_tools.py` | the same tools' calls into tidy-mcp; tidy-mcp itself stays and keeps `make tidy-mcp-test` |
| `tst/unit/test_dependencies.py` | the old `Dependencies` class (`dependencies.py`) |
| `tst/unit/test_exception_handlers.py` | `utils/exception_handlers.py` |
| `tst/unit/test_middleware.py` | `middleware.py` |
| `tst/unit/test_openai_client_manager.py` | `clients/openai.py` |
| `tst/unit/test_proxy_client_manager.py` | `clients/proxy_client.py` (the LiteLLM client) |
| `tst/utils/test_assertion_utils.py` | assertion helpers for the old API's responses |

Fixtures deleted with them: `tst/integration/fixtures/agents_client.py`, `litellm_api_key.py`,
`vector_store.py`.

## Everything else removed

- **Code:** `agents/`, `guardrails/`, `routers/`, `tools/`, `main.py`, `startup.py`, `dependencies.py`,
  `middleware.py`, `metrics.py`, `clients/openai.py`, `clients/proxy_client.py`,
  `config/model_config.py`, the three old prompts, `types/request.py`, `types/response.py`,
  `services/note_query_service.py`, and the `utils/` helpers only they used (agent output parsing,
  usage extraction and patching, guardrail settings and metrics, response building, metadata, model
  lookup). `config/secrets_config.py` keeps only `require_env`.
- **Services and config:** the `agentic-api` and `llm-proxy` compose services, `config/litellm_config.yaml`,
  `config/litellm/`, `requirements-litellm.txt`, the litellm container scripts, the OpenAI key example,
  the Prometheus recording rules and saved queries, and the two `agentic-api` scrape jobs.
- **Scripts:** `canary_monitor.py`, `call_litellm.sh`, `call_litellm_model.py`,
  `generate_litellm_api_key.sh`, `generate_simple_dashboard.py`, `containers/test/test_note_query_api.sh`.
- **Skills:** `agent-compare` (it compared the old API with the Claude agent).
- **Docs moved to `docs/history/`:** the old `DEVELOPMENT.md` (now `DEVELOPMENT-old-api.md`; a new short
  one replaces it), `TESTING_GUIDE.md` and `MODEL_ONBOARDING.md`. The older design docs in `docs/`
  carry a one-line "Historical" banner instead of being rewritten.
