---
date: 2026-12-02
repo: knowledge-agents
session: question-catalog loop, round 10
branch: loop/round-10-first-sources, PR #42; loop/rank-reason-unattributed, PR #43
folded: no
---

## Snags
- `make deploy`: the pre-flight check says "Branch 'main' not pushed" when the main checkout is
  only *behind* origin/main, not ahead. A `git pull --ff-only` cleared it. The message should say
  "behind; pull first" so nobody pushes by mistake.
- `src/knowledge_agents/catalog/rank.py`: a question whose claims all came from unnamed speakers
  read "no answers, dependents or weight yet". Fixed in PR #43; brand channels and talks where the
  speaker never says their name keep producing such questions.
- `make cards` in a fresh worktree draws every card from nothing (3 sizes each, over 30 minutes),
  because `build/cards` is not shared between checkouts. Draw cards in the main checkout, whose
  earlier cards are still there.

## Worth copying
- Picking the videos for the questions Omar had just accepted on the decide page gave every
  question at least one claim in one round (25 of 25 answered).
