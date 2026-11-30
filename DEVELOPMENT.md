# Development Guide

How this repo is laid out and how to change it. The question catalog has its own guide,
[docs/CATALOG.md](docs/CATALOG.md); the agent has
[docs/CLAUDE_AGENT_ARCHITECTURE.md](docs/CLAUDE_AGENT_ARCHITECTURE.md).

The guide for the older OpenAI-library API (guardrails, the LiteLLM proxy, canary checks), retired
in Phase 8, is kept as it was in [docs/history/DEVELOPMENT-old-api.md](docs/history/DEVELOPMENT-old-api.md).
Why it was retired: [docs/issues/retire-openai-agent-path.md](docs/issues/retire-openai-agent-path.md).

## Repository structure

```
src/knowledge_agents/
├── catalog/        # the question catalog: note models, checker, rank, graph, site, cards, export
├── claude_agent/   # the agent: FastAPI server, runners (inprocess, sdk, cli), tool server, tools
├── clients/        # Qdrant, Neo4j and embedding client managers
├── config/         # settings, logging, model config, secrets
├── database/       # SQLAlchemy models and queries (Postgres)
├── notes/          # NotePlan parsing, traversal, filtering
├── prompts/        # prompt strings
├── services/       # section summaries and other business logic
├── types/          # Pydantic types and exceptions
└── utils/          # caching, delta tracking, text splitting
tst/unit/           # unit tests, synthetic data only, run in conda
tst/integration/    # integration tests, run in Docker against the stack
scripts/            # seed scripts, graph scripts, checks shared by several targets
.claude/skills/     # skills; each skill's own scripts live in its scripts/ folder
vault/              # the question catalog (Obsidian vault, markdown is the source of truth)
evals/              # agent evals and model config evals
```

## Getting started

```bash
make conda-setup      # once: conda env `knowledge-agents` (Python 3.11) for unit tests
make install-hooks    # once per clone: public-check before every commit
make build            # Docker images
make docker-up        # start the stack
make unit-tests       # fast, local, no Docker
```

The Loki log driver must be installed once per machine before `docker compose up` works
(`make observability-install`); every service logs through it.

## Everyday commands

| Command | What it does |
|---|---|
| `make unit-tests` | All unit tests in the conda env |
| `make unit-test-one TEST="tst/unit/notes/test_filter.py"` | One unit test file |
| `make integration-tests` | Integration tests in Docker |
| `make claude-agent-test` | The agent's unit tests |
| `make claude-agent-chat MSG="…" [RUNNER=inprocess\|sdk\|cli]` | One question to the agent |
| `make claude-agent-eval [RUNNER=…]` | The agent eval suite |
| `make vault-check` / `make vault-build` | Check the catalog / rewrite its generated sections |
| `make public-check` | Fail on home paths, personal emails or notebook outputs in tracked files |
| `make format` / `make lint` / `make type-check` | black + isort / flake8 / mypy |
| `make verify` | Health checks for every service after a deploy |

`make help` lists the rest.

## Services (docker-compose.yml)

| Service | Port | Role |
|---|---|---|
| `chat` | 7128 | the chat page (nginx) |
| `claude-agent` | 8004 | the agent API the chat page calls |
| `tidy-mcp` | 8003 | NotePlan tools over MCP |
| `qdrant` | 6333/6334 | vector search |
| `neo4j` | 7474/7687 | knowledge graph |
| `neo4j-graph-builder` | — | builds the graph from notes (calls LM Studio directly) |
| `postgres` | 5432 | plans, buckets, tasks; also Langfuse's database |
| `langfuse` (+ worker, ClickHouse, Redis, MinIO) | 3210 | LLM tracing |
| `prometheus` | 9090 | scrapes `claude-agent`'s `/metrics` |
| `loki`, `grafana` | 3100, 3002 | logs and dashboards |
| `test` | — | runs the integration tests |

Embeddings and local models come from LM Studio on the Mac Studio, called directly at
`LM_STUDIO_URL` (default `http://mac-studio.local:1234/v1`). There is no proxy in between.
Ports are published on `BIND_ADDRESS` (127.0.0.1 on a laptop, 0.0.0.0 on the Studio).

## Rules for changes

- **No nested imports.** Imports sit at module level; break a cycle with a utility module or a
  `TYPE_CHECKING` block. See [docs/dependency-injection-pattern.md](docs/dependency-injection-pattern.md).
- **Explicit dependencies.** Client managers are made once at startup and passed in; no globals,
  no lazy loading.
- **Fail loud.** An unknown model, a missing setting or an unreachable service stops with an error
  that names the fix, logged in the `ev=<event> key=value` shape. No silent fallback.
- **Synthetic test data only.** Unit tests never hold real note content, real paths or names.
  Use made-up sections (`# Section A`, `- [ ] Task A1.1`) and generic paths (`Calendar/2025-01-15.md`).
- **Never remove or skip a test** without discussion; fix the code, or the test's data.
- **The repo is public.** Raw transcripts, captions and NotePlan text never go into git;
  `make public-check` and the commit hook enforce the rest.

## Troubleshooting

- `docker compose up` fails with "logging driver loki not found": run `make observability-install`.
- A changed env var in `docker-compose.yml` has no effect: recreate the container
  (`docker compose up -d --force-recreate <service>`).
- The agent fails about a second into every request: see CLAUDE.md gotcha 24 (the bundled CLI is
  too old).
- Embeddings fail: `make lm-studio-status`, then `make lm-studio-load-embeddings`.
