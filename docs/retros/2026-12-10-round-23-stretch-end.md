---
date: 2026-12-10
repo: knowledge-agents
session: question-catalog loop, round 23, trends, Studio login, hub export
branch: loop/retro-round-23
folded: no
---

## Snags
- `.claude/loop/question-catalog.md` "Waiting on Omar": hub PR #295 was listed as an ask for a
  week after it had been folded into hub #302 and merged. Check each ask's PR state with `gh pr
  view` before sending the list.
- The social hub's `make ai-catalog` reads the main checkout's `build/catalog/export.json`, but
  every stretch exported from the loop's worktree, so the hub saw 31 questions instead of 59. The
  end-of-stretch steps now refresh it there (PR #89).
- The Studio's "login expires after deploy" was not the deploy: the copied login dies while idle
  and the evals are its first call (`docs/issues/studio-login-expires.md`, PR #86). Read the
  agent's log line before naming a cause.
- `.claude/skills/ingest-source`: a video titled "<Name> on …" can still be hosts summarising that
  person's paper (IMcWYlW1-ks); the speaker-namer caught it, but only after the claims were read.

## Worth copying
- `scripts/loop_score.py --thin N` turned "a third voice for the top questions" into a list of 3,
  so the round read 3 talks instead of guessing.
