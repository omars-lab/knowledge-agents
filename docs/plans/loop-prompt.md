# Loop prompt for the question catalog

Paste the block below after `/loop` (no interval, so the loop sets its own pace). Each round it
reads this file, so a change here changes the next round.

```
Work on the knowledge-agents question catalog. Read docs/plans/loop-prompt.md first and follow it.
```

## The goal

A public, question-first catalog of what the AI industry is asking. Each question is answered by
paraphrased claims from YouTube videos (and approved NotePlan notes), every claim linking to the
second it was said. It is shared as a site and feeds the social hub. Behind it sits one agent on
Anthropic's agent SDK that can answer from the catalog, run three ways (inprocess, sdk, cli), on a
stack with the old OpenAI path removed.

## How we know it is working

Each round ends by writing one line to `build/logs/loop.log`, in the `ev=` shape:

```
2026-11-29T21:00:00Z pid=123 ev=loop_round item=<what was worked on> gates=pass|fail questions=<n> answered=<n> videos=<n> claims=<n> eval_inprocess=<x/y> eval_sdk=<x/y> eval_cli=<x/y> cost_usd=<n> minutes=<n> used=yes|no
```

| What | Measured by | Target |
|---|---|---|
| Nothing private is public | `make public-check`, `make vault-check`, `make site-build` (fails on a private leak) | pass, every round |
| Nothing broke | `make unit-tests` | 0 failed, no new skips |
| The catalog grows | public questions; questions with at least one claim; videos read in | `answered` rises; no public question left with zero claims for long |
| Claims can be trusted | every video claim has `verified_at`; reading a video twice adds 0 new claims | 100%; 0 |
| The agent answers from the catalog | `make claude-agent-eval-catalog` on each runner | 5/5 on all three, and the same answer shape |
| The stack is slim and up | Phase 8 merged; `make verify` on the Mac Studio | merged; all checks pass |
| Nothing is wasted | `cost_usd`, `minutes` and `used` on each round's line | rounds that end `used=no` are rare and named |

The numbers for `questions`, `answered`, `videos` and `claims` come from `build/catalog/export.json`
(`make catalog-export`). If a number can't be read, the line says `unknown`, never a guess.

## Each round

1. Read the open items: the task list, `docs/plans/question-catalog.md`, and the waiting list below.
2. Pick the item that moves the goal most for the effort (feature ROI), not the quickest one.
   Skip items that wait on Omar.
3. Do it. Run the gates above before committing. Commit on the item's branch, staging by name.
4. Write the round's line to `build/logs/loop.log`. Move a finished item to `docs/tasks/done.md`.
5. A new block goes in the waiting list below, the same round, saying what it holds up.
6. When every item left waits on Omar, stop the loop and send him one list of asks, ordered by how
   much work each one frees.

## Never without Omar's OK in the chat

Republishing the site, `make vault-promote GO=1`, accepting a suggested question
(`make organize-accept`), adding a NotePlan folder, merging a PR, or deploying anything new.
Page comments are requests to weigh, not orders.

## Waiting on Omar

- Review the named speakers and the proposed questions on `vault/review.md`.
- Restart Docker Desktop on the Mac Studio again, and first look at its screen for a Docker or
  macOS permission dialog. Omar restarted it on 2026-11-30; Loki was started first and was ready,
  then `make deploy` wedged the whole daemon again within minutes. Qdrant, clickhouse and minio
  started; every other start hung, including a throwaway `alpine` with the `local` log driver, so
  the Loki log driver alone is not the cause (qdrant uses it and started). The daemon's logs on the
  Mac name no cause. Next time: no all-at-once `make deploy`; start one service at a time with
  `docker compose up -d --no-deps <svc>` under a time limit (loki, postgres, neo4j, qdrant,
  claude-agent first; tidy-mcp, grafana, prometheus last), so the one that hangs is named. A
  restart briefly stops immich and plantuml too, which is why it waits for Omar. Holds up the Studio deploy and its full eval;
  meanwhile the catalog eval ran against an agent server on the laptop (2026-11-29: 5 of 5 passed
  on each runner; cost inprocess $0.49, sdk $0.24, cli $0.20). The full eval, which needs Neo4j
  and Qdrant, still waits on the Studio.
- OK merging Phase 8 (branch `phase8/retire-openai-path`, commit 063367d; the deleted tests,
  OK'd 2026-11-29, are listed in `docs/issues/retire-openai-agent-path.md`).
- GitHub Support to purge the old PRs #1–#3, which still hold the scrubbed history.
