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
- The Edit tool often refused edits in the Phase 8 worktree; small python exact-replace scripts
  that print `ev=edited` or raise `ev=edit_miss` worked every time.

## Worth copying
- When the Studio stack was stuck, running the agent server on the laptop (CLAUDE.md gotcha 25,
  any non-empty Neo4j password) let `make claude-agent-eval-catalog` run on all three runners
  anyway: 5 of 5 each, $0.93 in all. Do the half that does not need the blocked machine.
- Phase 8 on its own branch and worktree kept the deletions out of PR #4 until the eval passes.
