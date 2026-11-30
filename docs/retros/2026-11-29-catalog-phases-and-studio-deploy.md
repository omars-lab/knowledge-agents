---
date: 2026-11-29
repo: knowledge-agents
session: b384ddce
branch: phase1/vault, PR #4 (and phase8/retire-openai-path, not pushed)
folded: no
---

## Snags
- `make deploy` on the Mac Studio: once containers log through the `loki` log driver, `docker
  compose up` hangs with them at "Created" whenever Loki is not up first, and later even
  `docker start` and `docker inspect` hang. A hang here looks like a slow deploy, not an error.
  Correction 2026-11-30: starting Loki first did not help. After a Docker Desktop restart the
  daemon wedged again on the all-at-once `up`, and even a plain `alpine` on the `local` driver
  hung, so the cause is still unknown. Start services one at a time to name it.
- `requirements-claude-agent.txt` lacked PyYAML, so the agent container crash-looped in Docker
  while every laptop run passed (conda has it). `docker compose logs` showed nothing because the
  service logs to Loki. Fixed, plus `tst/unit/claude_agent/test_image_requirements.py` and
  `.claude/skills/deploy/scripts/service_logs.sh` so neither is silent again.
- The graph builder had the same gap (`markdown`, `beautifulsoup4` missing from
  `requirements-graph-builder.txt`), older than this branch. The image test now takes one row per
  image in `IMAGES`; a new image with its own requirements file should get a row.
- `requirements-claude-agent.txt`: the SDK asks only for `mcp>=0.1.0`, so a fresh Studio build
  took mcp 2.3.0 (no `Server.list_tools`) and every chat returned 500 while the health check
  passed. Capped `mcp<2`, and the server now builds the tool server at startup so this fails there.
- `make cross-network-check` said "run make chat-connect" when the private site had simply been
  stopped for months on the Studio; it now says the private site is down.
- `Dockerfile`: Claude Code was installed unpinned, so the Studio's build cache kept 2.1.197 while
  the laptop ran 2.1.332. On the old one the sdk and cli runners failed every case ("tool server
  pending"). Pinned, and both then passed 17 of 17. The inprocess runner's 5-minute hangs after
  tool calls were blamed on the old version at first, wrongly: they happen on 2.1.332 too
  (`docs/issues/inprocess-runner-hangs-after-tool-calls.md`), so `cli` is now the default runner.
  My wrapper around the eval logged `exit=0` with every case in error, because it took the exit
  code of a pipe's last command; the eval itself exits 1. Use `set -o pipefail` in such wrappers.
- An eval run from the laptop over ssh died when the Studio rebooted mid-run. Long runs on the
  Studio now go through `.claude/skills/run-eval/scripts/eval_runners.sh` under `nohup`, which
  writes `ev=` lines to `build/logs/eval-runners.log`. After the reboot only some containers came
  back; `make stack-up` brought the rest.
- `scripts/build_neo4j_graph.py` exited after each pass, so Docker restarted it every minute and
  `make verify` called it unhealthy. It now waits `GRAPH_BUILD_INTERVAL_SECONDS` between passes.
- `.claude/skills/deploy/scripts/service_logs.sh` crashed with a traceback when Loki answered
  with something that was not JSON; it now prints `ev=loki_bad_reply` and falls back.
- `scripts/verify.sh` checked Grafana on 3001 (it is on 3002) and printed `000000` for a failure.
- The Edit tool often refused edits in the Phase 8 worktree; small python exact-replace scripts
  that print `ev=edited` or raise `ev=edit_miss` worked every time.

## Worth copying
- When the Studio stack was stuck, running the agent server on the laptop (CLAUDE.md gotcha 25,
  any non-empty Neo4j password) let `make claude-agent-eval-catalog` run on all three runners
  anyway: 5 of 5 each, $0.93 in all. Do the half that does not need the blocked machine.
- The staged start (`make stack-up`) got past the Docker freeze on the first try after the
  restart and stopped at the first broken service with its name, instead of hanging.
- Phase 8 on its own branch and worktree kept the deletions out of PR #4 until the eval passes.
