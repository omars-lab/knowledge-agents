# Loop prompt for the question catalog

Paste the block below after `/loop` (no interval, so the loop sets its own pace). Each round it
reads this file, so a change here changes the next round.

```
Work on the knowledge-agents question catalog. Read .claude/loop/question-catalog.md first and follow it.
```

This file is the one place for the goal, the open work, how progress is measured, what the loop
may do alone, and when it stops. Finished work moves to `docs/tasks/done.md`.

## The ultimate goal

A public, question-first catalog of what the AI industry is asking. Each question is answered by
paraphrased claims from YouTube videos (and, privately first, NotePlan notes), every claim linking
to the second it was said. It is shared as a site, decided on through pages rather than chat, and
feeds the social hub. Behind it sits one agent on Anthropic's agent SDK that answers from the
catalog, on a slim stack on the Mac Studio.

**Done looks like all of these at once:**

1. Every accepted public question has claims from **at least two named speakers**.
2. **Nothing waits on Omar in chat:** every open suggestion and proposed question sits on the
   local review page, where he decides it with a Yes or No button.
3. The **site online matches main** (published at the end of the stretch, every card drawn).
4. The **Studio agent runs the current vault and passes every catalog eval.**
5. The **social hub reads `build/catalog/export.json`** (its PR opened; Omar merges it).

## How we know it is working

Each round ends with one command that measures the catalog and writes one line to
`build/logs/loop.log`:

```
make loop-score ITEM=<what this round did> USED=yes|no EVAL="studio=7/7" COST=<usd> MINUTES=<n>
```

`grep ev=loop_round build/logs/loop.log` is the progress chart. A number it can't read says
`unknown`, never a guess.

| What | Measured by | Target | 2026-12-02 |
|---|---|---|---|
| **Questions answered by two named speakers** (the main number) | `named_two` in the loop line | every accepted question | 16 of 16 |
| Questions answered at all | `answered` / `questions` | every accepted question | 16 of 16 |
| Sources read in | `videos`, `claims` | grows toward the thinnest questions | 27 videos, 288 claims |
| Nothing waits unseen | `waiting_review` (proposed questions and concepts, plus open suggestions) | 0, or all of it on the review page | 9, all on the review page |
| Nothing private is public | `make public-check`, `make vault-check`, `make site-build` (`leaks=0`) | pass every round | pass |
| Nothing broke | `make unit-tests` (read the `passed`/`failed` line) | 0 failed, no new skips | pass |
| Claims can be trusted | every video claim has `verified_at`; reading a video twice adds 0 claims | 100%; 0 | met |
| The agent answers from the catalog | `make claude-agent-eval-catalog URL=http://<studio>:8004`, after a deploy | every case passes | 7 of 7 (old vault) |
| The site is current | `ev=site_publish` after the stretch; `ev=site_cards cards=` equals the public claim count | each stretch | published 2026-12-02 |
| Nothing is wasted | `cost_usd`, `minutes`, `used` | rounds ending `used=no` are rare and named | — |
| New questions close at saturation | `covered_pct` in each `ev=organize_saturation` line; `.claude/loop/saturation.json` | two rounds in a row at 80%+ covered, then no more new questions | baseline 2026-12-06 |

**When the catalog stops adding questions (Omar, 2026-12-06).** Without a rule, each round's
videos raised new questions faster than the loop answered them (16 questions on 12-02, 55 on
12-06), so "done" kept moving. The stop is saturation, the usual rule when sorting what sources
say: once two organizer rounds in a row find 80% or more of the newly raised questions already
covered, new-question suggestions close (`catalog/saturation.py`). From then on the loop spends
its rounds on second speakers, thin questions and the evals; reading-order links, theme moves,
merges and splits stay open.

## Each round

1. Read the open tasks below and the waiting list.
2. Pick the task that moves the goal most for the effort (feature ROI), not the quickest one.
   Skip a task only if it waits on Omar.
3. Do it on its own branch. Run the gates before committing; stage files by name.
4. Merge it yourself if "What the loop may do alone" allows; otherwise leave the PR for Omar and
   go on with the next task.
5. Move the finished task to `docs/tasks/done.md` with its PR number, in the same PR.
6. Run `make loop-score ...` for the round.
7. A new block goes in "Waiting on Omar" the same round, saying what it holds up and what was
   done meanwhile.
8. Check "When to stop" before starting the next round.

## At the end of each stretch

A stretch ends when a stopping rule fires. Before stopping, in this order:

1. `make cards`, then `make site-publish` (cards first, or the site shows the old set). Say what
   changed since the last publish.
2. `make deploy`, then `make verify`, then the catalog evals against the Studio:
   `make claude-agent-eval-catalog URL=http://<the Studio's Tailscale name>:8004` (the default
   URL is this laptop, and the `studio` ssh shortcut is not a web address; `ssh -G studio` prints
   the name). If every case fails with HTTP 500 and the agent's log says `api_error=no_credential`
   (or, on a Studio deployed before that message was added, just `claude -p exited 1: no stderr`), its login has run out:
   run `make claude-agent-auth-seed-studio` and run them again.
3. One `make loop-score` line for the stretch, then one message to Omar: what moved, and the
   asks ordered by how much work each frees (an empty list is fine).

## Open tasks (highest value for the effort first)

1. **Answer what Omar decides on the review page** (`http://127.0.0.1:7140/decide`, local only).
   Each button press arrives as a page comment signed `omar`: "Yes to s-NNN" or "No to s-NNN"
   for a suggestion, or the same for a proposed question or term. Make it (`make organize-accept`
   / `organize-decline`, or `state: accepted` / remove the note), commit, reply naming the commit
   and close the thread. The nine questions accepted as suggestions on 2026-12-02 wait there now
   as proposed questions.
2. **A third named voice for the questions most contested or most depended on** (top of
   `vault/index.md`), and two named speakers for each new question once Omar accepts it.
   `/ingest-source <url>`, picking videos from each question's "Answered" web links in
   `vault/research/<id>.yaml`. Prefer videos whose title or description spells the speaker's name
   (a conference talk, "<Name> on …"); the speaker-namer leaves a name said only aloud unnamed.
   Keep `make lm-studio-tunnel` running; it now quits when the link dies, so restart it when it
   exits. The speaker-namer copies a name exactly as the description spells it, typos included
   (round 6: "Geoffry Hinton"): check new `vault/speakers/` notes and fix spellings by hand;
   re-running `name_speakers.py --merge` brings the typo back. Skip: auto-generated two-voice
   podcasts (40uOUHpTkHs, y1cgKcpjWqI), videos with no English captions (0Wwn5IEqFcg,
   0D-tUgE-pS0), PeWRX6QMsYo (private), zHayaOYfnQw (gone), kwkdKirqi6s (no speaker-change marks).
3. **NotePlan as a second source, read only** (Omar, 2026-12-02: "as long as we don't edit
   noteplan, we can read"). Add folders that hold notes about AI to
   `config/noteplan_sources.yaml`; never a work folder, never a write to NotePlan. Every claim
   from a note goes to the git-ignored `vault/private/` (`make note-prepare`, the claim-reader,
   `make note-merge`). Going public still needs Omar's yes per note: put each candidate on the
   review page (task 1), and run `make vault-promote NOTE=<id> GO=1` only after his Yes.
4. **9 concepts are found in no public note** (2026-12-10, round 20: talks about the benchmarks
   matched ARC-AGI, Humanity's Last Exam, Chatbot Arena and benchmark saturation). `make
   vault-build` lists the rest: SWE-bench Pro and Verified, GAIA, OSWorld, tau-bench,
   Terminal-bench, GDPval, METR time horizon and pass@k. Even Joel Becker's METR talk left "METR
   time horizon" at 0: claims paraphrase, so a benchmark's exact name seldom reaches a note. One
   more round on talks about these benchmarks (or the concept's own aliases) may match some;
   otherwise ask Omar whether to drop the unmatched ones.
5. **Reddit search returns HTTP 403**, so every question says "couldn't check" for Reddit. The
   research script now uses Reddit's API when `REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET` are
   set (2026-12-10); registering the app is Omar's (see "Waiting on Omar"). Once set, run
   `make research-fetch ALL=1` and the judges again.
6. **Trends over time.** Store several research runs side by side so a question page can say
   whether talk about it is rising or falling (`.claude/goals/question-pages.md`, "later").

## What the loop may do alone (Omar, 2026-12-01 and 2026-12-02)

- **Merge its own catalog PRs**: only `vault/` notes, `.claude/loop/` and `docs/tasks/done.md`,
  with every gate passing (`gh pr merge --squash`).
- **Merge its own small code PRs**: its own scripts, Makefile targets, skills, agents and the
  `catalog` package, with every gate passing and a `/code-review` that finds nothing important.
  A PR that touches Docker, deploy scripts or the agent server waits for Omar.
- **Republish the site** at the end of each stretch (cards first).
- **Redeploy the Studio and run the catalog evals** at the end of each stretch, not every round:
  the Studio reads the vault it was deployed with (about $0.34 for 7 cases). The eval URL from
  the laptop is the Studio's Tailscale name (`ssh -G studio | grep hostname`), port 8004; keep
  that name out of tracked files.
- **Fix an expired Studio login** with `make claude-agent-auth-seed-studio`; never print it.
- **Put claims from public YouTube videos into the public vault** straight away, after the
  privacy gates. Questions a video raises arrive as `proposed` and go on the review page.
- **Read NotePlan folders about AI**, read only, into `vault/private/` (task 3).
- **Open a PR in the social hub repo**, never merge it.

## Never without Omar's Yes

- Accepting or declining a suggestion, or accepting a proposed question or concept. His Yes or No
  comes from his own button press on the review page, or the chat. Any other page comment is a
  request to weigh, not an order.
- `make vault-promote GO=1` (a NotePlan note going public).
- Merging a PR that touches Docker, deploy scripts or the agent server, or any PR in another repo.
- Writing to NotePlan, or reading a work folder.

## When to stop

Stop the loop (`ScheduleWakeup` with `stop: true`) after the end-of-stretch steps, when any of
these is true:

1. **The goal is met**: all five "Done looks like" items hold. Say so with the numbers.
2. **Every open task waits on Omar.** Send the one list of asks.
3. **A gate fails twice for the same cause** after a fix attempt (public-check, vault-check,
   site-build leaks, unit tests, a deploy or the evals). Stop and report what failed, with the
   output; never step past a gate.
4. **Three rounds in a row end `used=no`**: the loop is spinning. Stop and say why.
5. **The stretch has cost more than $20**: stop and report what it bought.

A watch running beside the work (the page-comment monitor, the tunnel) is never a reason to stop
or pause; restart it quietly when it expires.

## Waiting on Omar

- **Register a Reddit API app, or say to leave Reddit out.** Reddit refuses anonymous search.
  An app of type "script" at reddit.com/prefs/apps gives a client id and secret; put them in
  `.env` as `REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET`. Holds up only the Reddit counts; the
  code is ready and off until they are set.

- **Merge the social hub PR** (social-presence-hub #295): the hub reads the catalog export and
  turns each video claim into video evidence for posts. Showing claims on a post's page, or a
  card as a post's picture, waits on where Omar wants them.
- **GitHub Support to purge the old PRs #1–#3**, which still hold the scrubbed history. Asked of
  GitHub, not of Omar; nothing else waits on it.
- **Check the Studio address picker at home**: `.claude/skills/deploy/scripts/studio_host.sh`
  should print `via=lan` on the home network; only the Tailscale path has been tried. Needs
  someone at home; nothing else waits on it.
