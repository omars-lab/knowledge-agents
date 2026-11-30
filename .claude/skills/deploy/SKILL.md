---
name: deploy
description: Deploy the knowledge-agents stack locally or to the Mac Studio
user_invocable: true
---

# /deploy — Deploy the knowledge-agents stack

Deploy the full knowledge-agents stack locally or to the Mac Studio. Uses git-based sync (never rsync) and auto-detects which machine you're on.

## How to use

```
/deploy           # Deploy to Mac Studio (or locally if already on it)
/deploy local     # Deploy locally on the current machine
/deploy status    # Check container status
/deploy verify    # Post-deploy health checks
/deploy down      # Stop the stack
```

## Workflow

### 1. Ensure hosts.yml exists

`hosts.yml` is gitignored (contains hardware serials). If missing locally, pull it from the Mac Studio:

```bash
if [ ! -f hosts.yml ]; then
  scp mac-studio:~/Workspace/git/knowledge-agents/hosts.yml hosts.yml
fi
```

### 2. Detect the current machine

```bash
system_profiler SPHardwareDataType 2>/dev/null | awk '/Serial Number/ {print $NF}'
cat hosts.yml
```

Cross-reference the serial against `hosts.yml`:
- Serial matching `role: prod` → Mac Studio — deploy runs locally
- Otherwise → dev machine — deploy goes via SSH

### 3. Determine deploy target

Based on the user's argument:

| Argument | Action |
|----------|--------|
| (none) | `make deploy` — pushes to origin, pulls on Mac Studio, starts stack |
| `local` | `make local-deploy` — starts stack locally with `LM_STUDIO_HOST=localhost` |
| `status` | `make deploy-status` — shows container status |
| `verify` | `make verify` — runs full health check suite |
| `down` | `make deploy-down` — stops the stack |
| `logs` | `make deploy-logs` — tails logs |

### 4. For remote deploy (MacBook → Mac Studio)

Pre-flight checks before running `make deploy`:

```bash
# 1. Working tree clean?
git status -s --ignore-submodules

# 2. Branch pushed?
git rev-parse HEAD
git rev-parse origin/$(git rev-parse --abbrev-ref HEAD)

# 3. SSH reachable?
ssh -o ConnectTimeout=5 mac-studio "echo OK"

# 4. Docker running on Mac Studio?
ssh mac-studio "docker info > /dev/null 2>&1 && echo OK"
```

If pre-flight passes, run:
```bash
make deploy
```

This will:
1. Verify clean working tree and branch pushed to origin
2. SSH to Mac Studio and `git pull`
3. Build + start stack with `LM_STUDIO_HOST=localhost`
4. Show container status

### 5. For local deploy

```bash
make local-deploy
```

Starts the full stack with `LM_STUDIO_HOST=localhost` (assumes LM Studio is running on the same machine).

### 6. Post-deploy verification

Always run after deploying:
```bash
make verify
```

Checks 5 categories:
1. **Service health** — claude-agent (:8004), tidy-mcp (:8003)
2. **Database connectivity** — Qdrant (:6333), Neo4j (:7474), Postgres
3. **LM Studio** — embedding model loaded (:1234)
4. **Container status** — no Restarting/Exit containers
5. **Observability** — Prometheus (:9090), Grafana (`GRAFANA_HOST_PORT`, default :3002), Langfuse (:3210, optional)

It does not check chat (:7128) or Loki (:3100). A failed check prints `got 000` when nothing answered.

### 7. Seed Claude Agent auth

The claude-agent container needs OAuth credentials. On remote deploys the Mac Studio keychain is typically locked, so seed from the MacBook's keychain:

```bash
# Cross-machine seed (MacBook → Mac Studio container)
CREDS=$(security find-generic-password -s 'Claude Code-credentials' -w)
echo "$CREDS" | ssh mac-studio "zsh -l -c 'cat > /tmp/claude_creds.json && \
  docker cp /tmp/claude_creds.json knowledge-agents-claude-agent-1:/home/agent/.claude/.credentials.json && \
  docker exec -u root knowledge-agents-claude-agent-1 chown agent:agent /home/agent/.claude/.credentials.json && \
  rm /tmp/claude_creds.json'"
```

Or if the keychain is unlocked on the Mac Studio: `make claude-agent-auth-seed`

Verify with: `make claude-agent-auth-status`

See `/refresh-auth` for full auth management details.

## Scripts — when to use each

| Script | What it does | When to reach for it | Command |
|---|---|---|---|
| `scripts/start_stack.sh` | Checks Docker answers and can start a throwaway container, then starts each service on its own (`docker compose up -d --no-deps`) under a time limit and waits for it to be running or healthy. Logs `ev=` lines to `build/logs/start-stack.log`; stops at the first service that hangs or fails and names it | Always: `make start`, `make deploy` and `make local-deploy` use it through `make stack-up`. By hand to start a few services, or to skip one that hangs | `make stack-up`, `make stack-up ONLY="postgres neo4j qdrant claude-agent"`, `make stack-up SKIP="tidy-mcp"` |
| `scripts/service_logs.sh` | Prints a service's recent log lines from Loki, falling back to `docker compose logs`. Services on the loki log driver show nothing in `docker compose logs`, so a crash there looks silent | When a service crashed or never got healthy, or the start script names one | `.claude/skills/deploy/scripts/service_logs.sh claude-agent [lines] [since]` |
| `scripts/studio_host.sh` | Prints the address to reach the Studio at: `mac-studio.local` when it answers ssh within 1 s (at home), else the Studio's `tailscale_ip` from `hosts.yml` (away). `STUDIO_HOST` set in the environment or on the command line wins. One `ev=studio_host via=lan\|tailscale\|override` line to stderr; exits 1 with `ev=studio_host_failed` and the fix when neither answers | Never by hand in normal use: the Makefile's `STUDIO_HOST` (and `LMS_SSH_HOST`) calls it once, only for a target that reaches the Studio. By hand to see which way the laptop reaches the Studio right now | `.claude/skills/deploy/scripts/studio_host.sh` |

Exit codes: 2 Docker is not answering or cannot start any container (restart Docker Desktop, and
check its screen for a dialog first); 3 starting a service hung or failed (the log names it; the
daemon is probably wedged, so restart and rerun with `SKIP=<it>`); 4 a service stopped or never got
healthy (`.claude/skills/deploy/scripts/service_logs.sh <it>`; `docker compose logs` is empty for
services on the loki log driver). A service marked unhealthy while its own log looks fine usually
has a broken health check: read `docker inspect -f '{{json .State.Health.Log}}' <container>`
(Langfuse's image dropped `curl` in 2026-11 and its check failed with "curl: not found").

Why one at a time: a single `docker compose up -d` for the whole stack froze the Studio's Docker
daemon on 2026-11-29 and 2026-11-30, with containers stuck at "Created" and no error.

## Troubleshooting

| Docker hangs: containers stuck at "Created", `docker start` never returns | The daemon is wedged. Restart Docker Desktop on the Studio, then `make deploy`; the start log names the service it stopped at |


### 8. Security and cross-stack checks

After deploy and verification, always run:

```bash
# Verify no OOTB credentials are in use
make check-ootb-secrets

# Reconnect all services to private-site network (lost on container recreate)
make cross-network-connect
make cross-network-check
```

Add these to the post-deploy checklist whenever the stack is redeployed.

| Issue | Fix |
|-------|-----|
| `Uncommitted changes` | Commit and push first |
| `Branch not pushed` | `git push` |
| `Cannot reach mac-studio`, or `ev=studio_host_failed` | Away from home, `mac-studio.local` does not resolve; the Makefile then uses `tailscale_ip` from `hosts.yml`. `reason=no_tailscale_ip`: add it under the `role: prod` host. `reason=unreachable`: `tailscale status` on both Macs. `STUDIO_HOST=<host> make …` forces an address |
| Laptop scripts can't reach LM Studio (`:1234`) on the Studio | LM Studio listens only on the Studio's 127.0.0.1, so no address works from another machine, at home or away. Run the step on the Studio (`ssh` + `make`), or `make lm-studio-tunnel` in another terminal and run the script with `LM_STUDIO_URL=http://localhost:1234` |
| `Docker not running` on Mac Studio | Start Docker Desktop on Mac Studio |
| `LM Studio` check fails | `make lm-studio-status` and `make lm-studio-load-embeddings` |
| Container unhealthy after deploy | `make deploy-logs` to check errors |
| Env var changes not picked up | `docker compose up -d --force-recreate <service>` (see CLAUDE.md gotcha #9) |
| Claude agent 500 errors | Auth not seeded — use cross-machine seed from MacBook (see step 7) |
| `docker build` fails with keychain error | macOS keychain locked — unlock via Screen Sharing or use cross-machine seed |
| `No valid credentials in Keychain` | Run `claude auth login` on the host, or use cross-machine seed |
| Postgres port conflict | Set `POSTGRES_HOST_PORT=5433` in `.env` on Mac Studio |

## Key Files

- `hosts.yml` — Machine serial → role mapping
- `Makefile` — `deploy`, `local-deploy`, `verify`, `deploy-status`, `deploy-down`, `deploy-logs` targets
- `docker-compose.yml` — Service definitions and port mappings
- `.claude/skills/deploy-llm.md` — LM Studio infrastructure (prerequisite)
- `.claude/skills/refresh-auth.md` — Claude Agent auth management (post-deploy)
