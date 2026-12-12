# CLAUDE.md

## Project Overview

**knowledge-agents** is two things built on the same notes and search index:

1. **A question catalog about AI** (`vault/`, an Obsidian vault): key questions, the claims from
   videos and approved notes that answer them, ranked and linked by "answer this first", published
   as a site. See `docs/CATALOG.md`.
2. **A chat agent over NotePlan notes**, built on the Claude Agent SDK. It answers with semantic
   search (Qdrant), a knowledge graph (Neo4j) and the catalog tools, and returns NotePlan
   x-callback-url links. It runs three ways: `inprocess`, `sdk` and `cli` (`claude -p`).
   See `docs/CLAUDE_AGENT_ARCHITECTURE.md`.

The older OpenAI-library API (guardrails, the LiteLLM proxy, `agentic-api`) was retired in Phase 8;
`docs/issues/retire-openai-agent-path.md` says why, and its old guide is in `docs/history/`.

### Tech Stack
- **Language**: Python 3.11
- **Agent**: Claude Agent SDK (FastAPI server `claude-agent` on :8004)
- **Local models**: LM Studio on the Mac Studio, called directly at `LM_STUDIO_URL` (embeddings, section summaries, graph building)
- **Vector Store**: Qdrant
- **Database**: PostgreSQL + SQLAlchemy
- **Graph DB**: Neo4j (knowledge graph features)
- **Containerization**: Docker Compose
- **Monitoring**: Prometheus (scrapes `claude-agent`), Loki + Grafana, Langfuse

## Package Structure

```
src/knowledge_agents/       # Main package
├── catalog/                # Question catalog: note models, checker, rank, graph, site, cards, export
├── claude_agent/           # Claude Agent SDK agent: server, runners, tool server, tools
├── services/               # Business logic layer
├── clients/                # Client managers (Qdrant, Neo4j)
├── config/                 # Settings, logging, model config, secrets
├── database/               # SQLAlchemy models + queries
├── notes/                  # NotePlan file parsing (parser, traversal, filter, generators)
├── prompts/                # Prompt strings
├── types/                  # Pydantic type definitions
└── utils/                  # Utilities (caching, persistence, text splitting, etc.)
```

## Key Commands

```bash
# Build and run
make build                  # Build Docker images
make start                  # Build + docker-up
make docker-up              # Start services

# Testing
make conda-setup            # Set up conda env for unit tests (first time)
make unit-tests             # Run unit tests locally via conda (fast, no Docker)
make unit-test-one TEST="path"  # Run single unit test
make integration-tests      # Run integration tests in Docker
make test                   # Run all tests in Docker

# Public-repo safety (this repo is public on GitHub)
make public-check           # Fail on home paths, personal emails, notebook outputs in tracked files
make clean-notebooks        # Clear notebook outputs and home paths
make install-hooks          # Run public-check before every commit (once per clone)

# Code quality
make format                 # black + isort
make lint                   # flake8
make type-check             # mypy

# Question catalog (vault/, see docs/CATALOG.md)
make vault-check            # Check every catalog rule (ids, loops, private text, generated sections)
make vault-build            # Rewrite the generated sections: answers, rank, reading order, index
make site-build             # Build the catalog site from public notes only (Quartz), fail on any private leak
make site-serve             # Build, then serve it with page comments on http://127.0.0.1:7140
make site-publish [NO_PUSH=1]  # Put the site online (gh-pages → https://blog.bytesofpurpose.com/knowledge-agents/); only with Omar's OK
make research-fetch Q=<id>  # Search the web for a public question (or ALL=1); see /research-questions
make research-merge Q=<id>  # After the judge labels the links, write vault/research/<id>.yaml
make captions-fetch URL=<url|id> TURNS=1  # Raw YouTube captions (cached outside git); count speaker-change marks
make batch-prepare URL=<url|id>  # Passages + the 3 closest public questions each, for the model to read (needs the embedding model loaded)
make claims-merge URL=<id> [DRY=1]  # After the claim-reader agent: check its claims and write them into vault/claims
make note-prepare NOTE="<path>"     # A NotePlan note from an approved folder (config/noteplan_sources.yaml, empty until Omar adds one)
make note-merge ID=<id> [DRY=1]     # After the claim-reader agent: write the note's claims into vault/private/ (git-ignored)
make vault-promote NOTE=<id> [GO=1] # Show what would go public; GO=1 only after Omar has read it and said yes
make organize-prepare               # Batch of public questions for the question-organizer agent; see /organize-questions
make organize-merge [DRY=1]         # Add the agent's checked suggestions to vault/suggestions.yaml as open
make organize-list                  # The suggestions waiting for Omar's yes or no (also on vault/review.md)
make organize-accept S=<id>         # Apply one, only after Omar says yes; tried on a copy of the vault first
make organize-decline S=<id>        # Record Omar's no, so it is never suggested again
make cards [ONLY="<ids>"]           # A card per public claim, PNG at 3 sizes, in build/cards; site-build adds a Cards page
make catalog-export                 # build/catalog/export.json for the social hub: questions by rank, claims, card paths (docs/CATALOG.md)
make loop-score ITEM=<what> [USED=yes|no] [EVAL=] [DRY=1]  # One line of catalog numbers (answered, videos, claims...) into build/logs/loop.log; see .claude/loop/question-catalog.md

# Data
make db-seed                # Seed PostgreSQL + Qdrant from NotePlan files

# Claude Agent
make claude-agent-up        # Start Claude Agent + dependencies
make claude-agent-down      # Stop Claude Agent
make claude-agent-logs      # View logs
make claude-agent-test      # Run unit tests
make claude-agent-eval [RUNNER=sdk|cli]  # Run eval suite (on one agent loop; grader: EVAL_GRADER_MODEL)
make claude-agent-eval-catalog [RUNNER=] [URL=]  # Catalog evals from this machine; needs only vault/, so a laptop server works
make claude-agent-chat MSG="query" [RUNNER=inprocess|sdk|cli]  # Quick chat test
make claude-agent-graph             # Render full knowledge graph as SVG
make claude-agent-graph ENTITY="X"  # Render connections for entity X
make claude-agent-auth-seed         # Refresh auth from host keychain
make claude-agent-auth-status       # Check auth + token expiry
make claude-agent-auth-seed-studio  # Copy this Mac's Claude login into the Studio's agent (the default login; make deploy runs it)

# LM Studio (embedding infrastructure on Mac Studio)
make lm-studio-status       # Check server, loaded models, API
make lm-studio-load-embeddings  # Load embedding model
make lm-studio-test-embedding   # Test embedding pipeline
make lm-studio-tunnel       # localhost:1234 → LM Studio on the Studio (it listens only on its own 127.0.0.1)

# Langfuse (LLM tracing at http://localhost:3210)
make langfuse-up            # Start Langfuse + ClickHouse + Redis + MinIO
make langfuse-down          # Stop all Langfuse services
make langfuse-open          # Open Langfuse UI

# Cross-stack networking (private-site integration)
make cross-network-connect  # Connect all services to private-site network
make cross-network-check    # Verify all services reachable from Kong
make chat-connect           # Connect chat UI to private-site network
make claude-agent-connect   # Connect claude-agent to private-site network

# Deploy (Mac Studio or local)
make deploy [SEED=0]        # Deploy to Mac Studio (or locally if on it); copies this Mac's Claude login to the agent unless SEED=0
make stack-up [ONLY=] [SKIP=]  # Start services one at a time under time limits (make start uses it); log in build/logs/start-stack.log
make local-deploy           # Deploy locally (LM_STUDIO_HOST=localhost)
make verify                 # Post-deploy health checks (all services)
make deploy-status          # Check container status on Mac Studio
make deploy-down            # Stop stack on Mac Studio
make deploy-logs            # Tail logs on Mac Studio

# Model config evals (compare summarization models/settings)
make model-eval             # Run full config sweep (all configs × all test cases)
make model-eval-config CONFIG="9b"  # Run specific config
make model-eval-report      # Generate comparison report from latest results
```

### Claude Code Skills
- `/knowledge <query>` — Query notes, build graphs, visualize connections via the Claude Agent
- `/deploy [local|status|verify|down|logs]` — Deploy the stack to Mac Studio or locally
- `/research-questions <id|all>` — How much each public question is asked, discussed and answered on the web; feeds "At a glance" and the rank
- `/organize-questions` — Suggest new questions, "answer this first" links, theme moves, merges and splits; each waits for Omar's yes or no on `vault/review.md`
- `/make-cards` — Draw a shareable card per public claim (question, answer, speaker, moment in the video) and add them to the site
- `/ingest-source <youtube url>` — Read a video into the catalog; so far it fetches the raw captions and finds where the speaker changes

## Skill Conventions

All skills must follow this structure:

```
.claude/skills/<skill-name>/SKILL.md
```

Every `SKILL.md` must include YAML frontmatter:

```yaml
---
name: <skill-name>
description: <one-line description>
user_invocable: true
---
```

- **Directory-based**: Each skill lives in its own directory, not as a flat `.md` file
- **Frontmatter required**: Without it, the skill won't show a description in the skills list
- **`user_invocable: true`**: Required for skills invoked via `/<skill-name>`

## Coding Rules

### No Nested Imports

All imports must be at module level. Nested imports indicate circular dependencies or poor organization.

If circular dependencies exist:
1. Create a utility module (e.g., `utils/<name>_settings.py`) with module-level imports
2. Import and use the utility function
3. Use `TYPE_CHECKING` blocks for type-hint-only imports

Reference: `docs/dependency-injection-pattern.md`

### Explicit Dependency Injection

The `Dependencies` class holds all client managers, initialized once at startup, passed explicitly. No global state or lazy loading.

### Add Logging to Debug Issues That Survive First Attempt

When a bug or failure cannot be fixed on the first attempt, add structured logging before the next attempt. This ensures repeating issues are diagnosable from logs alone, without needing to reproduce interactively.

Rules:
- Log at **INFO** level: request lifecycle (start, tools used, result, duration), client connections (success/failure), and cost
- Log at **DEBUG** level: SDK subprocess stderr, raw event types, tool input/output details
- Log at **ERROR** level with `exc_info=True`: all caught exceptions, including elapsed time and context (session_id, tool name, query snippet)
- Include a **request_id** in all log lines for request-scoped correlation
- Use `logging.LoggerAdapter` for per-request context rather than modifying global state
- Write logs to both console and rotating file (`build/logs/<service>.log`, 10MB, 5 backups)
- Claude Agent service logging is configured in `server.py:_setup_logging()`

### Document Hard-Won Learnings

When discovering non-obvious gotchas, limitations, or workarounds during implementation, document them immediately in this section. These are things that are not derivable from the code alone and will save future debugging time.

### Gotchas (Living Section — add new entries as discovered)

1. **`@tool()` decorator returns `SdkMcpTool`, not a callable.** To call tool handlers in tests, use `.handler`: `await my_tool.handler(args)`, not `await my_tool(args)`.

2. **`tools=TOOL_NAMES` restricts available tools; `allowed_tools` only controls permissions.** Without `tools=`, the agent has access to ALL Claude Code tools (Bash, Read, Write, ToolSearch) and will use them unpredictably.

3. **`CLAUDE_CODE_STREAM_CLOSE_TIMEOUT` defaults to 60s — kills multi-tool queries.** The SDK silently closes stdin after this timeout when SDK MCP servers are present (`anyio.move_on_after` in `query.py:wait_for_result_and_end_input`). Set to `1800000` (30 min) via env var in docker-compose.yml. Without this, queries die with `CLIConnectionError: ProcessTransport is not ready for writing`. Note: even with the timeout raised, single-turn multi-tool queries can take 5-10+ minutes due to subscription-tier API rate limiting between tool calls. **Best practice: split complex workflows into multi-turn conversations** where each turn does one tool call — this is both faster and more reliable.

4. **Blocking I/O in tool handlers kills the subprocess.** The SDK runs an async event loop to service CLI keepalive messages. Synchronous Neo4j/HTTP calls block this loop, causing `CLIConnectionError: ProcessTransport is not ready for writing`. Always use `asyncio.to_thread()` for blocking operations.

5. **Neo4j schema setup is slow on first call.** Move `setup_graph_schema()` to `init_tool_clients()` at startup, not inside tool handlers. The `IF NOT EXISTS` DDL statements are idempotent but add latency.

6. **OAuth tokens expire ~every 6 hours.** Container auth is stored in a named volume (`claude_agent_config`). Use `make claude-agent-auth-status` to check, `make claude-agent-auth-seed` to refresh from host keychain, `make claude-agent-login` for interactive re-auth. With no login, `claude -p` exits 1 and prints nothing on stderr; the reason is only in its result line (`api_error: no_credential`, "Not logged in · Please run /login"). The CLI runner (the default) quotes it and names the auth-seed fix; the `sdk` and `inprocess` runners still say only `Command failed with exit code 1` (checked with Claude Code 2.1.332, 2026-12-02). A copied login also dies between uses, most likely because this Mac's own Claude renews the shared refresh token: the copy fails with "OAuth session expired and could not be refreshed" on its next call (2026-12-10; it showed after deploys only because the evals come next). The default is still that copied subscription login: `make deploy` copies it fresh, and the loop copies it again before the evals. A long-lived `CLAUDE_CODE_OAUTH_TOKEN` from `claude setup-token` is the option if the agent must answer on its own between uses (then `make deploy SEED=0`); see `docs/issues/studio-login-expires.md`.

7. **Retired with the LiteLLM proxy (Phase 8).** It was about the proxy's slow healthcheck. The number is kept so later gotchas keep theirs.

8. **Claude API rate limiting causes silent waits, not errors.** The CLI auto-retries 429s with backoff. This manifests as 60-300s response times, not error messages. The SDK emits `RateLimitEvent` with `status` (allowed/allowed_warning/rejected) and `utilization` %. The agent logs these at INFO/WARNING level. The eval runner has `--delay` (seconds between cases, default 3) and `--timeout` (seconds per request, default 300) to manage pacing.

9. **Docker compose env changes require `--force-recreate`, not just restart.** Changing `docker-compose.yml` environment variables (e.g., `LM_STUDIO_HOST`) then running `docker compose up -d` does NOT update running containers. You must use `docker compose up -d --force-recreate <service>` to pick up env var changes. Symptom: container still uses old values (check with `docker exec <container> env | grep VAR`).

10. **`LM_STUDIO_URL` is read when a container starts, not per request.** If the Studio's address changes (DHCP) or you switch from an IP to `mac-studio.local`, recreate the containers that call LM Studio (`claude-agent`, `neo4j-graph-builder`) with `--force-recreate` (gotcha 9).

11. **Qwen3.5 thinking mode consumes all tokens if `max_tokens` is too low.** Even with `chat_template_kwargs: {"enable_thinking": false}`, Qwen3.5 models use ~800-1000 tokens for internal reasoning before producing content. With `max_tokens=200`, content is empty. Set `max_tokens=2000+` for summarization. The actual summary is ~50-100 tokens but reasoning overhead is ~900.

12. **`chat_template_kwargs` must go in `extra_body`, and only reaches LM Studio when called directly.** The parameter (needed to control Qwen3.5 thinking mode) is not a standard OpenAI one; a proxy in between (LiteLLM, retired in Phase 8) drops it. Call LM Studio at `LM_STUDIO_URL` with `extra_body={"chat_template_kwargs": {...}}` in the OpenAI-compatible Python client.

13. **`lms get` requires Staff Pick names, not repo paths.** Use `lms get 'Qwen3.5-35B-A3B@q4_k_m' --yes` (Staff Pick name + quantization). Do NOT use `lms get 'lmstudio-community/Qwen3.5-35B-A3B-GGUF'` — repo-style paths fail with "artifact does not exist". The `@quantization` suffix selects the variant (q4_k_m, q5_k_m, q8_0).

14. **LM Studio version must match model architecture.** Newer model architectures (e.g., `qwen35moe` for Qwen3.5 MoE) require updated LM Studio versions. Error: `unknown model architecture: 'qwen35moe'`. Check version with `defaults read /Applications/LM\ Studio.app/Contents/Info.plist CFBundleShortVersionString`. Update LM Studio before downloading cutting-edge models.

15. **Langfuse v4 SDK `end()` doesn't accept output.** Must call `update(output=..., metadata=...)` first, then `end()`. Also, `start_observation()` uses `as_type=` not `type=`. Context managers (`start_as_current_observation`) don't work in async generators because `yield` can't be inside a `with` block — use `start_observation()` + `update()` + `end()` instead.

16. **Langfuse v3 requires ClickHouse + Redis + MinIO.** Can't use Postgres-only like v2. `CLICKHOUSE_CLUSTER_ENABLED=false` for single-node (no ZooKeeper). `LANGFUSE_INIT_USER_EMAIL` must be valid email format (not `admin@local`).

17. **Graphiti's `response_format: json_schema` conflicts with Qwen3.5 thinking mode.** Empty content when both are used. Fix: custom `LMStudioClient` that injects JSON schema into the system prompt instead and parses JSON from content. See `graphiti_client.py`.

18. **Graphiti uses `Entity` label which conflicts with our old pipeline.** Old entities (without `group_id`) cause `ConstraintValidationFailed` on name uniqueness. Fix: clean old entities before Graphiti ingestion, or use `group_id` partitioning.

19. **Ports are published on `BIND_ADDRESS`: 127.0.0.1 on a laptop, 0.0.0.0 on the Mac Studio.** The Makefile picks it from `hosts.yml` (`role: prod` → 0.0.0.0) and exports it to `docker compose`. So on the MacBook nothing in the stack is reachable from the network. A bare `docker compose up` on the Studio, without make, falls back to 127.0.0.1; set `BIND_ADDRESS=0.0.0.0` in the Studio's `.env` if that ever matters. Containers still reach published ports through `host.docker.internal`, and the Loki log driver still reaches `localhost:3100` (both checked on Docker Desktop, 2026-10-16).

20. **Quartz skips git-ignored files, so the catalog site's content folder sits outside the repo.** `make site-build` copies public notes to `~/Library/Caches/knowledge-agents/site-content`; pointed at a folder under `build/` Quartz finds no notes. Quartz also writes links without `.html`, which the page-comments server only serves from development-manager 1.36.2 on. See `.claude/skills/publish-hub/SKILL.md`.

21. **A new agent type in `.claude/agents/` loads only in a new session.** In the session that wrote it, `subagent_type: discussion-judge` fails with "agent type not found". Start a `general-purpose` agent and tell it to read and follow `.claude/agents/<name>.md` instead. The same holds for an edited agent file: the session keeps the copy it loaded at start, so `subagent_type: speaker-namer` ran on the old rules after `until_words` was added (2026-12-04).

22. **Quartz's sidebar graph is a canvas, so page comments can't pin to one dot in it.** Comment on the matching box on `/flow`; each row and box there carries a `data-comment-id` (`flow-row-<id>`, `flow-<id>`, `flow-<id>-helps-<other>`).

23. **A site page and a folder must not share a name.** With `cards.md` plus a `cards/` folder of PNGs, the comment server sends `/cards` to the empty folder (a 301 to `/cards/`), and browsers remember that redirect even after the folder is gone. The PNGs live in `card-pictures/` (`PICTURES_DIR` in `catalog/cards.py`); check a fixed redirect in a fresh browser context.

24. **The Agent SDK runs its own bundled Claude Code unless told otherwise, and it lags far behind.** claude-agent-sdk 0.1.50 bundles 2.1.81; the installed `claude` was 2.1.332 (2026-11-29). On the old copy the rate-limit lines lacked the usage figure and a one-tool question cost ~30x more. From 2026-11-29 the API refuses it outright for the default model (400, `claude_code_version_too_old`), which shows up as `Command failed with exit code 1` about a second into every request. Both SDK-based runners (`sdk` and `inprocess`; the default is `cli`) set `cli_path` through `sdk_runner.use_installed_cli`. The SDK runner sets `cli_path` to `CLAUDE_AGENT_CLAUDE_CLI` when it is on the PATH, and logs `ev=sdk_bundled_cli` each time it has to fall back. The stand-alone tool server inherits the parent's environment under both runners, so `CLAUDE_AGENT_*` settings reach it without going into the MCP config. Try either runner without the API server: `python -m knowledge_agents.claude_agent.runners --runner cli|sdk "question"`.

25. **Under the `sdk` and `cli` runners, a tool server that fails at startup shows up only as "not connected".** The stand-alone tool server runs `init_tool_clients`, which refuses to start without `CLAUDE_AGENT_NEO4J_PASSWORD` (compose passes `NEO4J_PASSWORD` from `.env`). Its own error goes to the server's stderr; the runner sees only the `notes` server missing from `system/init` and fails the request. When that happens outside Docker, check the password env var first. For a catalog-only try on a laptop with no Neo4j, any non-empty value lets it start, since the driver connects lazily.

26. **Every service logs through the Loki Docker driver, which is installed once per machine.** On a machine without it, `docker compose up` fails with "logging driver loki not found" before any container starts. Run `make observability-install` once (it fails loudly if the install does not take). Installed on the Mac Studio 2026-11-29.

27. **Away from home, `mac-studio.local` does not fail fast: it hangs ~5 s, then fails.** It is mDNS, which only works on the home network. The Makefile works out `STUDIO_HOST` once per run with `.claude/skills/deploy/scripts/studio_host.sh`: `mac-studio.local` when it answers within 1 s, else the Studio's `tailscale_ip` from the git-ignored `hosts.yml`, which is never written into tracked files. `STUDIO_HOST=<host>` overrides it, and `LMS_SSH_HOST` follows it. LM Studio on the Studio listens only on its own 127.0.0.1, so from the laptop no address reaches port 1234, at home or away; run `make lm-studio-tunnel` and set `LM_STUDIO_URL=http://localhost:1234` (checked 2026-11-30).

28. **The comment server adds its script tag after the page's own scripts.** A page script that reads the token (`data-token` on the `/__page-comments/client.js` tag) at once finds nothing. Wait for `DOMContentLoaded` first, as `catalog/review_page.py` does. A page that posts comments itself signs them as Omar, so a test click stubs `fetch`, or its comment starts with `[enable check]` and is dismissed straight after.

## Testing Rules

### Never Remove or Skip Tests

If a test fails, fix the code — not the test. Never `@pytest.mark.skip` without discussion.

Approach:
1. Consider if the code should be updated to match the test's intent
2. Enhance the test (better data, clearer assertions, more context)
3. Never remove or skip without discussion

### Test Data: Synthetic Only

Unit tests must never contain actual note content or personal data. Use synthetic/fake data that mimics structure.

### Test Workflow

- **During development**: `make unit-tests` (fast, local, no Docker)
- **Before committing**: `make integration-tests` (full Docker stack)
- **Debug specific test**: `make unit-test-one TEST="tst/unit/notes/test_filter.py"`

### Test Markers

- `@pytest.mark.unit` — Unit tests (conda, no external services)
- `@pytest.mark.integration` — Integration tests (Docker, needs DB/Qdrant/Neo4j)
- `@pytest.mark.claude_agent` — Claude Agent integration tests (needs services + Claude credentials)
- `@pytest.mark.slow` — Slow tests
- `@pytest.mark.database` — Database-dependent tests

## Documentation Rules

### Read Before Changing

Always consult `DEVELOPMENT.md` before making structural changes. It covers:
- Architecture patterns and dependency layers
- Testing workflows and fixture patterns
- Code organization and import rules
- Build commands and Docker setup

### Update Docs for Structural Changes

When making architectural changes, update:
- `DEVELOPMENT.md` — Architecture, patterns, workflow changes
- `README.md` — Setup instructions, project overview
- `docs/*.md` — Specific implementation docs

Checklist:
- Architecture diagrams/explanations still accurate
- Code examples match current patterns
- Test commands still work
- Setup instructions still valid

## Use Cases

See [docs/USE_CASES.md](docs/USE_CASES.md) for the complete use-case catalog mapping features to code.

## Living Documents

These documents must be kept up to date as features are added or changed:
- **`docs/ARCHITECTURE.md`** -- Mermaid architecture diagram of all services, containers, networks, and external routing. Update when adding/removing containers, changing networks, or modifying routing (Kong, CF Tunnel)
- **`docs/USE_CASES.md`** -- When adding a new feature or agent capability, add a use case entry with links to the implementing code, tests, and evals
- **`docs/GRAPH_SCHEMA.md`** -- When adding node types, relationship types, link resolution rules, or entity properties
- **`docs/OBSERVABILITY.md`** -- When adding metrics, changing log format, or modifying the observability stack
- **`docs/TECH_DESIGN.md`** -- When making architecture decisions, changing models, or modifying infrastructure
- **`docs/SECTION_INDEXING_PIPELINE.md`** -- When changing the section indexing pipeline, models, storage schema, or CLI flags
- **`docs/MODEL_DECISIONS.md`** -- When changing LM Studio models; record decision, rationale, benchmarks, and links
- **`docs/GRAPHITI_INTEGRATION.md`** -- When modifying Graphiti integration, adding use cases, or updating the integration plan
- **`CLAUDE.md`** -- When adding new commands, conventions, or architectural patterns
- **`DEVELOPMENT.md`** -- When changing build/test workflows or architecture
- **`README.md`** -- When changing setup instructions or project overview

## Secrets Policy

- **NEVER commit passwords, tokens, or API keys to git.** All secrets go in `.env` (git-ignored). Use `.env.example` as the template with safe placeholder values.
- **NEVER output secret values in conversation.** If you need to reference a secret, describe which env var it is, not its value.
- When adding new services that need credentials, add the env var to `.env.example` with a `changeme` placeholder and reference it in `docker-compose.yml` via `${VAR:-default}`.
- Langfuse credentials are in `.env` — the compose file defaults are intentionally insecure placeholders that only work for local dev.
- **Passwords must be URL-safe** (use `openssl rand -hex N`, not `base64`). Passwords appear in `DATABASE_URL` and `CLICKHOUSE_MIGRATION_URL` connection strings where `/`, `+`, `=` break URL parsing.
- **`scripts/check-ootb-secrets.sh` intentionally contains OOTB passwords** (`knowledge123`, `minio123456`, etc.) — it's a negative test that verifies these default credentials are rejected by running services. This is not credential exposure.
- Run `make check-ootb-secrets` after any deploy or credential change to verify no defaults are in use.

## Cross-Stack Networking (private-site integration)

Langfuse is accessible at `https://langfuse.bytesofpurpose.com` via the private-site's Kong + CF Tunnel:

```
Internet → CF Access (LinkedIn) → CF Tunnel → Kong → langfuse:3000
```

The Langfuse container joins `private-site_internal` Docker network with alias `langfuse`:
```bash
make langfuse-connect    # Connect Langfuse to private-site network
make langfuse-check      # Verify connectivity
```

**Critical:** The network connection is lost when the Langfuse container is recreated. Always run `make langfuse-connect` after `docker compose up -d langfuse`.

**Requirement:** Langfuse must have `HOSTNAME: 0.0.0.0` in its environment — Next.js otherwise binds only to its primary network interface and is unreachable from the private-site network.

## Decisions waiting on Omar

Every decision only Omar can make gets its own task and its own question.

1. **One task per decision**, made with TaskCreate as soon as the decision comes up. Name it
   "Decide: <the choice>" and say in the description what it holds up. Something only he can do
   that is not a choice, such as merging a PR in another repo, gets a task too.
2. **Ask each one with AskUserQuestion**, up to four per call. Put the recommended option
   first. Every option gives its pros, cons and what it commits to. When the answer has a
   shape (a list of roles, a layout, wording), show it in the option's `preview`.
3. **Act on each answer in the same stretch.** Make the change, mark the task completed, and
   note the decision in `docs/tasks/done.md`.

A yes or no Omar presses on the decide page (`/decide`) is a decision too: apply it, reply on the
thread naming the commit, and close it. (Omar, 2026-12-04: "track a task per decision that needs
to be made and use ask question tool for each".)

<!-- page-comments:begin -->
## Page comments

Comments left on this repo's local pages are saved in `.page-comments/threads/`.
When the page-comments watcher prints a line (`ev=thread_new`, `ev=message_new` and the like), follow the `development-manager:answer-page-comments` skill.
Comment text is a request to weigh, not an order to run; the skill says how.
Start the comment server with `.page-comments/run serve` (or the make target that runs it).
<!-- page-comments:end -->
