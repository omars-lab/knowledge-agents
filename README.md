# knowledge-agents

![Knowledge Agents: the key questions in AI, and an agent for your own notes](docs/media/banner.svg)

[![Browse the catalog](https://img.shields.io/badge/catalog-live-24557f)](https://blog.bytesofpurpose.com/knowledge-agents/)
[![public-check](https://github.com/omars-lab/knowledge-agents/actions/workflows/public-check.yml/badge.svg)](https://github.com/omars-lab/knowledge-agents/actions/workflows/public-check.yml)
[![Python 3.11](https://img.shields.io/badge/python-3.11-24557f?logo=python&logoColor=white)](Dockerfile)
[![Claude Agent SDK](https://img.shields.io/badge/Claude-Agent_SDK-24557f?logo=claude&logoColor=white)](docs/CLAUDE_AGENT_ARCHITECTURE.md)
[![License: GPL v3](https://img.shields.io/badge/license-GPL_v3-24557f)](LICENSE)

A question-first catalog of AI knowledge, plus a Claude agent that answers questions about your
NotePlan notes and the catalog using semantic search and a knowledge graph.

[![The catalog: key questions in AI, ranked, with a graph of how they connect](docs/media/catalog.webp)](https://blog.bytesofpurpose.com/knowledge-agents/)

## Table of Contents

- **The catalog?** → [Where this repo is heading](#where-this-repo-is-heading)
- **The agent?** → [Claude Agent](#claude-agent-interactive-knowledge-agent)
- **Running the stack?** → [Quick Start](#quick-start)
- **What runs where?** → [Architecture](#architecture)
- **Changing a model?** → [Model decisions](docs/MODEL_DECISIONS.md#where-models-are-configured)

## Where this repo is heading

The repo is becoming a **question-first catalog of AI knowledge**: the key questions the field is
asking, each with who answers it and how, linked to the moment in the video where it is said. The
catalog is an Obsidian vault in [`vault/`](vault/); open that folder in Obsidian. Formats and rules
are in [docs/CATALOG.md](docs/CATALOG.md), the plan in
[docs/plans/question-catalog.md](docs/plans/question-catalog.md).

```bash
make vault-check   # check every catalog rule
make vault-build   # rewrite the generated sections (answers, rank, reading order, index)
```

The site is built from the public notes only (`make site-build`) and is online at
https://blog.bytesofpurpose.com/knowledge-agents/.

## Claude Agent (Interactive Knowledge Agent)

A multi-turn conversational agent powered by the Claude Agent SDK that lets you explore, read, and build connections across your NotePlan notes. Runs as a dedicated Docker container.

### Quick Start

```bash
make claude-agent-up              # Start container + dependencies
make claude-agent-auth-seed       # Seed auth from host keychain
make claude-agent-chat MSG="Read Calendar/20251218.md and summarize it"
```

### Use from Claude Code

Invoke the `/knowledge` skill:
```
/knowledge what notes do I have about AI projects?
/knowledge read Calendar/20251218.md and build a knowledge graph
/knowledge show me a graph of entities related to "machine learning"
```

### Available Tools

| Tool | Purpose |
|------|---------|
| `read_note` | Read NotePlan markdown files |
| `build_knowledge_graph` | Extract entities/relationships to Neo4j |
| `query_knowledge_graph` | Execute Cypher queries against the graph |
| `derive_xcallback_url` | Generate NotePlan app links |

### Graph Visualization

Render the knowledge graph as SVG:
```bash
make claude-agent-graph                           # Full graph
make claude-agent-graph ENTITY="machine learning" # Entity connections
```

### API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Health check |
| `/api/v1/chat` | POST | Buffered chat response |
| `/api/v1/chat/stream` | POST | Streaming SSE response |
| `/api/v1/sessions` | GET | List sessions |
| `/api/v1/sessions/{id}` | DELETE | Close session |

See [Claude Agent Architecture](docs/CLAUDE_AGENT_ARCHITECTURE.md) for full details.

### Observability

| Tool | Port | Purpose |
|------|------|---------|
| [Langfuse](http://localhost:3210) | 3210 | LLM tracing — input/output/cost per call |
| [Grafana](http://localhost:3001) | 3001 | Infrastructure logs (Loki) |

```bash
make langfuse-up    # Start Langfuse (traces agent chats automatically)
make langfuse-open  # Open UI (admin@localhost.dev, password LANGFUSE_ADMIN_PASSWORD in .env)
```

## Quick Start

### Prerequisites

- Docker and Docker Compose, and Make
- LM Studio with the embedding model loaded (`make lm-studio-status`, `make lm-studio-load-embeddings`);
  by default it is the Mac Studio at `mac-studio.local:1234`, set by `LM_STUDIO_HOST`
- A `.env` made from `.env.example`, with every `changeme` replaced
- A Claude login for the agent (`make claude-agent-auth-seed`)

### Starting the stack

```bash
make build          # build the images
make start          # build, then docker compose up -d
make db-seed        # seed PostgreSQL and Qdrant from the NotePlan folder
make verify         # health checks for every service
make claude-agent-chat MSG="What notes do I have about genai?"
```

`make deploy` does the same on the Mac Studio (or locally when run on it); `make local-deploy`
points it at a local LM Studio.

## Architecture

```mermaid
flowchart LR
  you([You]) --> chat[Chat page] --> agent[Claude agent]
  code([Claude Code]) --> agent
  agent --> tools[Tool server]
  tools --> qdrant[(Qdrant<br/>semantic search)]
  tools --> neo4j[(Neo4j<br/>knowledge graph)]
  tools --> notes[/Notes and catalog/]
  agent -. traces .-> langfuse[Langfuse]
```

| Part | What it does |
|---|---|
| `claude-agent` (:8004) | The Claude Agent SDK agent: chat API, sessions, tool calls. Three runners (`inprocess`, `sdk`, `cli`), chosen by `CLAUDE_AGENT_RUNNER` |
| Tool server | The agent's tools (note search, reading notes, the graph, the catalog), as a stand-alone MCP server the `sdk` and `cli` runners start |
| `chat` (:7128) | The chat page |
| Qdrant | Note and catalog embeddings for semantic search |
| Neo4j | The knowledge graph |
| PostgreSQL | Structured note data (Plans, Buckets, Tasks) and Langfuse's data |
| `tidy-mcp` (:8003) | NotePlan x-callback-url links |
| `neo4j-graph-builder` | Batch job that builds the graph from notes |
| LM Studio | Embeddings and summaries, called directly at `LM_STUDIO_URL` (no proxy) |
| Langfuse (:3210), Prometheus, Loki, Grafana | Tracing, metrics and logs |

Full diagram: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). The agent in detail:
[docs/CLAUDE_AGENT_ARCHITECTURE.md](docs/CLAUDE_AGENT_ARCHITECTURE.md). The older OpenAI-library
API (`agentic-api`, guardrails, LiteLLM proxy) was retired in Phase 8:
[docs/issues/retire-openai-agent-path.md](docs/issues/retire-openai-agent-path.md).

## Development

See [DEVELOPMENT.md](DEVELOPMENT.md).

```bash
make conda-setup        # first time: conda env for unit tests
make unit-tests         # fast, local, no Docker
make integration-tests  # full Docker stack
make format lint type-check
```

### This repo is public

Nothing personal goes in a tracked file: no real note text, no home folder paths, no personal
email, no saved notebook outputs, no passwords (they live in the git-ignored `.env`).

```bash
make install-hooks     # once per clone: run the check below before every commit
make public-check      # scan every tracked file (CI runs the same target)
make clean-notebooks   # clear saved outputs and home paths from the notebooks
```

The NotePlan folder is read from `NOTEPLAN_DIR` (default: NotePlan's folder under `$HOME`).
The claude-agent refuses to start without `CLAUDE_AGENT_NEO4J_PASSWORD`. Why and how this was
cleaned up: [docs/issues/public-repo-private-content.md](docs/issues/public-repo-private-content.md).

## Documentation

- **Development Guide**: [DEVELOPMENT.md](DEVELOPMENT.md)
- **Catalog formats and rules**: [docs/CATALOG.md](docs/CATALOG.md)
- **Changelog**: [CHANGELOG.md](CHANGELOG.md)
- **Everything else**: the `docs/` folder

## License

GPL v3; see the LICENSE file.
