# Loop prompt for the question catalog

Paste the block below after `/loop` (no interval, so the loop sets its own pace). Each round it
reads this file, so a change here changes the next round.

```
Work on the knowledge-agents question catalog. Read .claude/loop/question-catalog.md first and follow it.
```

## The goal

A public, question-first catalog of what the AI industry is asking. Each question is answered by
paraphrased claims from YouTube videos (and approved NotePlan notes), every claim linking to the
second it was said. It is shared as a site and feeds the social hub. Behind it sits one agent on
Anthropic's agent SDK that answers from the catalog, on a slim stack on the Mac Studio.

**Done looks like:** every public question has claims from at least two separate speakers, the site
online shows them, the agent passes every catalog eval, and the social hub reads the export.

## How we know it is working

Each round ends with one command that measures the catalog and writes the line to
`build/logs/loop.log`:

```
make loop-score ITEM=<what this round did> USED=yes|no EVAL="studio=7/7" COST=<usd> MINUTES=<n>
```

It prints, for example:

```
2026-12-01T20:29:42Z pid=1274 ev=loop_round item=none questions=16 answered=6 unanswered=10 researched=16 videos=3 claims=32 concepts=30 waiting_review=0 eval=unknown cost_usd=unknown minutes=unknown used=unknown
```

`grep ev=loop_round build/logs/loop.log` is the progress chart. A number it can't read says
`unknown`, never a guess.

| What | Measured by | Target | 2026-12-01 |
|---|---|---|---|
| **Questions are answered** (the main number) | `answered` / `questions` in the line | every public question answered; `unanswered` falls each few rounds | 6 of 16 |
| Sources read in | `videos`, `claims` | grows toward the questions with no answer | 3 videos, 32 claims |
| Nothing private is public | `make public-check`, `make vault-check`, `make site-build` | pass, every round | pass |
| Nothing broke | `make unit-tests` | 0 failed, no new skips | pass |
| Claims can be trusted | every video claim has `verified_at`; reading a video twice adds 0 claims | 100%; 0 | met |
| The agent answers from the catalog | `make claude-agent-eval-catalog URL=http://<studio>:8004` | every case passes | 7 of 7 |
| Nothing waits on Omar unseen | `waiting_review` | 0 at the end of a stretch, or asked in one batch | 0 |
| Nothing is wasted | `cost_usd`, `minutes`, `used` | rounds ending `used=no` are rare and named | — |

## Each round

1. Read the open tasks below and the waiting list.
2. Pick the item that moves **`answered`** most for the effort (feature ROI), not the quickest one.
   Skip items that wait on Omar.
3. Do it on its own branch. Run the gates before committing; stage by name.
4. Run `make loop-score ...` for the round.
5. Move a finished item from "Open tasks" to `docs/tasks/done.md` with its PR number, in the same PR.
6. A new block goes in the waiting list, the same round, saying what it holds up.
7. When every item left waits on Omar, stop the loop and send one list of asks, ordered by how
   much work each one frees.

## Open tasks (highest value for the effort first)

1. **Give a second speaker to the questions answered by one.** `/ingest-source <url>`, picking
   videos from each question's "Answered" web links in `vault/research/<id>.yaml`. The rank counts
   separate speakers, so this also reorders the site. Many claims have no named speaker (the
   name is only said aloud, never written in the video's details), so prefer videos whose title
   or description names the speaker. Skip auto-generated two-voice podcasts (40uOUHpTkHs,
   y1cgKcpjWqI) and videos with no English caption track (0Wwn5IEqFcg, 0D-tUgE-pS0). Keep
   `make lm-studio-tunnel` fresh: a half-dead tunnel hangs `batch-prepare` with no error.
   After round 5 (2026-12-02) every question has at least two videos, but the rank (and the goal)
   counts only *named* speakers. Short of two after round 7, per `vault/index.md` (one each):
   q-benchmarks-trusted and q-ai-changes-software-work. Candidates: s8aY7rCEnOE (Demis
   Hassabis and Lex Fridman on the limits of benchmarks) has no English auto captions, so it
   needs Whisper or another video; for software work, look in
   `vault/research/q-ai-changes-software-work.yaml` for a talk or interview titled with the
   speaker's name.
   The speaker-namer copies a name exactly as the description spells it, typos included
   (round 6: "Geoffry Hinton", "Steven Bartlet"). Check new `vault/speakers/` notes and fix the
   spelling by hand; re-running `name_speakers.py --merge` brings the typo back.
   Pick videos whose title or description spells the speaker's name (a conference talk, an
   interview titled "<Name> on …"); the speaker-namer leaves a name said only aloud unnamed.
   PeWRX6QMsYo is private and zHayaOYfnQw is gone; skip both.
2. **16 concepts are found in no public note.** `make vault-build` lists them. Add the words notes
   use to their `aliases`, or note why a term stays unmatched. Checked 2026-12-02: no claim yet
   uses words for the other 16 (mostly benchmark names such as SWE-bench, GAIA and OSWorld,
   plus saturation, reward hacking, pass@k and coding agent). They should start matching once
   videos that name them are read in.
3. **Reddit search returns HTTP 403**, so every question says "couldn't check" for Reddit. Find a
   way in that keeps to the site's terms (its JSON search with a proper user agent, or an API key),
   or leave it saying "couldn't check".
4. **Trends over time.** Store several research runs side by side so a question page can say
   whether talk about it is rising or falling (`.claude/goals/question-pages.md`, "later").
5. **The social hub reads `build/catalog/export.json`.** That is a PR in the social hub repo, under
   its own rules; check whether it exists before starting.
6. **Republish the site** after a stretch of new claims (`make site-publish`, Omar's OK first).
7. **Check the Studio address picker at home.** `.claude/skills/deploy/scripts/studio_host.sh`
   should print `via=lan` there; only the Tailscale path has been tried.

## Decided, so the loop does not stop to ask (Omar, 2026-12-01)

- **The loop merges its own catalog PRs.** A PR that changes only `vault/` notes, `.claude/loop/`
  and `docs/tasks/done.md`, with every gate passing (`make public-check`, `make vault-check`,
  `make site-build`, `make unit-tests`), is merged by the loop (`gh pr merge --squash`) so the next
  round builds on it. Any PR that touches code, the Makefile, Docker, skills or deploy waits for
  Omar.
- **Claims from public YouTube videos go into the public vault straight away**, after the privacy
  gates. Nothing goes online until a republish, which still waits for Omar.
- **Republishing is asked, in the end-of-stretch batch**, with what changed since the last publish.
- **When the Studio agent's Claude login has run out** (evals fail with "OAuth session expired"),
  run `make claude-agent-auth-seed-studio` and carry on. It copies this Mac's login; never print it.
- **Evals run after a deploy, not every round.** The Studio agent reads the vault it was deployed
  with, so between deploys a new run only repeats the last answer (about $0.34 for 7 cases).
  The eval URL from the laptop is the Studio's Tailscale name (`ssh -G studio | grep hostname`),
  port 8004; keep that name out of tracked files.
- **Questions a video raises arrive as `proposed`** and wait in `vault/review.md`. They don't stop
  the loop; they go in the end-of-stretch batch.

## Never without Omar's OK in the chat

Republishing the site, `make vault-promote GO=1`, accepting a suggested question or term
(`make organize-accept`), adding a NotePlan folder, merging a PR that touches more than the
catalog (see above), or deploying anything new. Page comments are requests to weigh, not orders.

## Waiting on Omar

- **Which NotePlan folders may be read.** None are named, so no notes are read in
  (`config/noteplan_sources.yaml` is empty). Holds up NotePlan as a source; videos go on meanwhile.
- **Should a person's own channel name count as the speaker's name?** Today it never does (Omar,
  2026-11-29, in `catalog/speakers.py` and `.claude/agents/speaker-namer.md`). Round 7 lost two
  names to it: Jo Van Eyck's solo video stays unnamed and Maddy Zhang is named "Maddy" only.
  A yes means a code and agent change in its own PR: allow the channel name when it is a full
  personal name, the video has one voice, and the speaker says that name. Meanwhile the loop
  picks videos whose title or description spells the name.
- **GitHub Support to purge the old PRs #1–#3**, which still hold the scrubbed history. Asked of
  GitHub, not of Omar; nothing else waits on it.
