---
name: ingest-source
description: Read a YouTube video, or a NotePlan note from an approved folder, into the question catalog. For a video it fetches the raw automatic captions, finds where the speaker changes, cuts them into passages and writes a batch file pairing each passage with its closest public questions, has a model write paraphrased claims from it, merges the checked claims into vault/claims, and names who speaks from the video's own details. For a note it cuts the note by heading, reads it the same way, writes the claims to the private vault, and makes them public only with Omar's OK.
user_invocable: true
---

# Ingest a source

Phase 2 of `docs/plans/question-catalog.md`. This skill takes a YouTube link or a NotePlan note
from an approved folder, cuts it into passages, and writes claims against the catalog's
questions. **Built: captions, passages, the batch, the model's read, the merge into
`vault/claims`, naming speakers, and NotePlan notes (see "A NotePlan note" below).** The note path
has been run end to end on a made-up NotePlan folder and a copy of the vault only: no folder is
approved yet, so no real note has been read.

## Why the raw caption track

YouTube's automatic captions come in two English tracks. Only the raw one, `en-orig`, keeps the
speaker-change marks: a word flagged `isSpeakerChange` whose text starts with `>>`. The `en` track
drops them, and so does the shared `yt-transcript.sh` in the youtube repo, because it fetches `en`
and turns it into SRT. So this skill fetches `en-orig` in json3 format with its own script, and
leaves the shared script (which the social hub also uses) alone.

A mark says the speaker changed. It never says who is speaking, and it misses turns: a four-person
panel (`i8Qdq_GSAGc`, 14 min) has only 4. Many videos have none at all (4 of 6 tried, a
two-person clip among them; `docs/issues/caption-speaker-marks-missing.md`), and then only a
one-voice video can be named. So the marks are a hint. To name who said a passage, use
in order:

1. the creator's own named transcript, when there is one;
2. cues in the words ("I'm …", a host introducing a guest);
3. the marks.

Anything still unclear is "unattributed".

**First sweep, 2026-11-29: 10 videos the catalog already cites.**
- 9 had an `en-orig` track. One (`cTWRgnBm384`) had none and stopped with `ev=error`, as it should.
- 2 had marks: `glttBBNorlQ` (50 marks, median turn 7 s) and `0Iqqy3nCp54` (56 marks, median 3 s).
  Short turns like these look like back-and-forth talk, not a talk with a few long answers.
- 7 had no marks at all. This sweep can't tell a talk by one person from a conversation whose
  marks YouTube left out. Only watching them settles that (open check 2).

## Rules

- Raw captions are cached outside git (`~/Library/Caches/knowledge-agents/captions/`, or
  `CAPTIONS_CACHE`) and never committed. `make vault-check` refuses raw transcript text in `vault/`.
- A video with no `en-orig` track, or a failed fetch, stops with `ev=error` and the reason. It is
  never counted as "0 marks".
- Logs go to stderr and `build/logs/ingest.log` in the `ev=` shape.

## Scripts — when to use each

| Script | What it does | When to reach for it | Command |
|---|---|---|---|
| `scripts/fetch_captions.py` | Fetches the `en-orig` json3 track with yt-dlp (cached), then logs words, marks, turns and turn lengths per video. `--turns` lists each turn's start and first words | Before reading a video, and for open check 2: on about 10 videos, compare the listed turns with the video to count the turns the marks miss | `make captions-fetch URL=<url or id> TURNS=1`, or `python .claude/skills/ingest-source/scripts/fetch_captions.py <id> [<id> ...] [--turns] [--refresh]` |
| `scripts/prepare_batch.py` | Cuts the video into passages, embeds each passage and every public question with the local embedding model, and writes `~/Library/Caches/knowledge-agents/batches/<id>.json`: each passage's times, link, text, its 3 closest questions, and its 3 closest claims already in the vault from other sources (`similar_claims`, so the reader can mark a repeat). No video title goes in, so a passage attaches by what is said. Question and claim vectors are cached by model and text. `--offer <question id>` adds that question to every passage's candidates when it is not already in the top 3 (with its real score): a talk picked for a question can miss it when others are worded closer (round 21: Sam Bowman's debate talk never had the oversight question in its top 3) | Before the model reads a video; `--offer` when the video was chosen to answer one question | `make batch-prepare URL=<url or id>`, or `python .claude/skills/ingest-source/scripts/prepare_batch.py [--offer <question id>] <id> [<id> ...]` |
| `scripts/merge_claims.py` | Checks the claims the model wrote (`batches/<id>.answers.json`) against the batch: a real passage, a time inside it, an offered public question and stance, under 40 words, no run of 10+ words copied from the captions, and a `same_as` only to a claim the batch listed as similar. A repeat is written with `same_as` instead of `new: true` and logged as `ev=repeat`. Refused claims are logged with the reason. Writes `vault/sources/videos/v-<id>.md` (title, channel, date from yt-dlp) and `vault/claims/v-<id>-NN.md` as unattributed, replacing that video's earlier claims, then rebuilds and checks the vault. On a rerun the report's `already_had` counts the claims that restate one of the video's earlier claims (half their time shared and a question in common, `claims.seen_before`), so `new_claims` counts only points it did not have. A fresh second read of the WEKA interview (2026-11-29): 9 already had, 1 new (a point the first read skipped), 1 refused. A claim whose times run a little past its passage (at least half its time still inside) is trimmed to the passage and logged as `ev=claim_time_trimmed`, not refused: the model guesses where a point ends. The third video (`xCRvOUykOX0`, 2026-11-30) had 2 of 14 claims trimmed this way, and the link still lands on the words. Proposed new questions go to `batches/<id>.new-questions.json`, not the vault | After the claim reader has written the answers file | `make claims-merge URL=<id> [DRY=1]` |
| `scripts/name_speakers.py` | `--prepare` writes `batches/<id>.speakers.json`: the video's title, channel, description and chapters (`fetch_captions.info`, cached as `<id>.info.json`), its turns split at the speaker-change marks, and the speakers already in the vault. A separate batch, so the claim reader stays title-blind. `--merge` checks the speaker-namer's answers: a name must be spelled in the written details (captions mishear names), or be the channel's name when the channel is a full personal name, the video has one voice (one turn, one speaker, no sign of a guest or interview) and the speaker introduces themselves by it in the captions (`speakers.channel_speaker`; the channel's own spelling is saved), a `same_as` must be a listed speaker, and the id is made from the name by the script. It writes new `vault/speakers/sp-<name>.md`, saves `speaker_spans` on the video note, and re-runs the claim merge so each claim gets the speaker holding 75% of its time, else unattributed. A talk with no speaker-change marks is one turn, so a host's or audience questions at its end used to keep the whole talk unnamed (Bengio, Kwiatkowska, 2026-12-04); the agent may now name such a turn with `until_words`, the second voice's first words, and the merge ends the span where the cached captions say them once, else refuses it. A host's introduction at the start did the same (David Chalmers, 2026-12-05), so `from_words`, the speaker's own first words, starts the span there; a turn may carry both. The description never enters the vault | After the claims merge, once per video | `python .claude/skills/ingest-source/scripts/name_speakers.py --prepare <id>`, run the agent, then `--merge <id> [--dry-run]` |
| `scripts/ingest_note.py` | `--prepare <note path>` refuses any note outside the folders in `config/noteplan_sources.yaml` (or a list that is missing, empty or holds `..`), cuts the note by heading (a `#` inside a code block is not a heading), embeds each section, and writes `batches/n-<slug>.json` with `kind: note` and each section's heading path in place of times. `--merge <id>` checks the claim reader's answers (no times; same word-copy and question rules), writes `vault/private/sources/notes/<id>.md` (title only, never the path) and `vault/private/claims/<id>-NN.md`, all `visibility: private`, replacing that note's earlier claims, and stops with `ev=error` if any public file changed. On a rerun `already_had` counts claims under the same heading with a question in common. Proposed questions go to `batches/<id>.new-questions.json` marked private and never to research. `--vault`, `--notes-root` and `--config` let it run on a made-up folder and a copy of the vault | To read a note Omar's list allows | `make note-prepare NOTE="<path>"`, run the agent, then `make note-merge ID=<id> [DRY=1]` |
| `scripts/promote_note.py` | Without `--go`, prints every file that would leave `vault/private/` for that note, with its text, and changes nothing. With `--go`, promotes it in a copy of the vault, rebuilds and checks the copy, and only if that is clean does the same in the real vault (`catalog.promote`) | Only after Omar has read the printed text and said yes in the chat. Never on your own | `make vault-promote NOTE=<id>` to preview, `make vault-promote NOTE=<id> GO=1` to do it |

**The read step, between the two scripts.** Start one agent per batch that follows
`.claude/agents/claim-reader.md` (in a session that wrote that file, a `general-purpose` agent told
to read and follow it). It reads the batch and writes the answers file named in its
`answers_file`. It never sees the title, the web or the vault.

**Naming speakers.** After `name_speakers.py --prepare`, start one agent per video that follows
`.claude/agents/speaker-namer.md` (same new-session note as above). It names only people the
written details spell (or, for a one-voice video, a channel that is a full personal name the
speaker opens by introducing), and leaves out turns it can't place. `merge_claims.py` keeps the saved spans
when it rewrites a video, so a re-merge never wipes the speakers. First run, 2026-11-29:
`glttBBNorlQ`, an interview, named the guest on 21 of 51 turns (the host is never named) and on 8
of its 12 claims. `0Iqqy3nCp54`, a satire channel, named the creator's own commentary on 12 of 57
turns and left the acted characters out; all 6 claims fell inside those turns (at least 34 of 35 s
each). No name was refused.

## A NotePlan note

NotePlan holds private and work notes, and this repo is public. So:

- A note is read only from a folder on `config/noteplan_sources.yaml`. The list starts empty and
  only Omar adds to it. The list is tracked in git, so every folder name on it is public.
- What comes out of a note goes to `vault/private/` (git-ignored) and stays there. The note's file
  path never enters the vault; its title and heading path stay in the private notes until promoted.
- Leaving `vault/private/` takes `make vault-promote NOTE=<id>`, which first prints what would go
  public, then `GO=1` after Omar has read it and said yes. Never promote on your own.
- The read step is the same claim reader; its instructions cover a note batch (no times, the
  note's author makes each point, a to-do list makes no claim).

First run, 2026-11-30, on a made-up NotePlan folder and a copy of the vault: a note outside the
list and the real empty list were both refused with `ev=error`; the note's 4 sections gave 4 claims
over 2 of them (the intro and a to-do list gave none), the public files were unchanged, a second
merge counted all 4 as already had, and promoting it in a copy put the claims on 4 question pages
with the vault check clean.

`prepare_batch.py` needs the embedding model loaded on the Mac Studio (`make lm-studio-status`;
`make lm-studio-load-embeddings` if it is missing). If LM Studio does not answer it stops with
`ev=error` and that command. First run, 2026-11-29, on `glttBBNorlQ`: the catalog cites this video
for one question (the cost of intelligence), and that question was the best match for 9 of its 17
passages, with the title left out. Best-match scores ran 0.47–0.67. The reader wrote 12 claims
over 10 passages, none refused. Second video, `0Iqqy3nCp54`: 6 claims over 5 passages, and no repeats.
Its closest claims from the first video scored 0.44–0.58 and were on the same topic, not the same
point. So a score near 0.5 is not a repeat. A real repeat has so far only been tested on made-up data.

Each run of `fetch_captions.py` also logs `ev=passages`: the video cut into passages of about 60 s, the unit the model
will read. A speaker-change mark starts a new passage once the current one is 20 s long, so a
passage tends to hold one speaker; a tail under 20 s joins the passage before it. On 4 cached
videos every passage ran 20–69 s.

The reading of the track (words, turns, passages, counts) is `src/knowledge_agents/catalog/captions.py`,
tested in `tst/unit/catalog/test_captions.py` on made-up captions.

yt-dlp comes from the youtube repo's `youtube` conda env (`YT_DLP` overrides the path). If YouTube
asks to sign in, set cookies as that repo's `scripts/lib.sh` describes.
