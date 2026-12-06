---
name: organize-questions
description: Suggest how to organise the catalog's public questions (new questions that sources raised, "answer this one first" links with a reason, theme moves, merges of duplicates, splits of questions too broad), list them on vault/review.md for Omar's yes or no, and apply only the ones he accepts after trying each on a copy of the vault. Use when asked to organise, group, link or tidy the questions, to turn the questions sources raised into catalog questions, or to act on Omar's yes or no to a suggestion.
user_invocable: true
---

# Organise the questions

`/organize-questions` suggests; Omar decides; the script applies.

This is step 3 of `docs/plans/question-catalog.md`. Nothing here changes a question on its own:
every suggestion is an open row in `vault/suggestions.yaml` and a line under "Suggestions for the
questions" on `vault/review.md`, until Omar says yes or no in the chat.

`vault/suggestions.yaml` is tracked and public, so it holds only public question ids and text
written from public sources. The checker runs the same private-text rules on it as on notes.

## Scripts — when to use each

| Script | What it does | When to reach for it | Command |
|---|---|---|---|
| `scripts/organize.py prepare` | Writes `~/Library/Caches/knowledge-agents/organize/batch.json`: every public question (id, text, theme, links, first paragraph), the themes, the new questions the claim-reader suggested in `batches/*.new-questions.json` (with the second each came from; private ones skipped and counted), and every suggestion already made | Step 1 | `make organize-prepare` |
| `scripts/organize.py merge` | Checks each suggestion in `answers.json` (ids are public, a reason is given, not a repeat of any row, open, accepted or declined) and adds the good ones as open rows `s-NNN`; logs each refusal with why; marks a link that would make a loop | Step 3 | `make organize-merge` (`DRY=1` to only print) |
| `scripts/organize.py list` | Prints the open suggestions | To put them in front of Omar | `make organize-list` |
| `scripts/organize.py accept` | Makes one suggestion on a copy of the vault, rebuilds it and runs every rule (loops included); only when the copy is clean does it make it in the real vault and mark the row accepted | Only after Omar says yes to that id; `DRY=1` only tries it on the copy, safe any time | `make organize-accept S=s-001` (`DRY=1` to only try) |
| `scripts/organize.py decline` | Marks the row declined; the row stays, so it is never suggested again | When Omar says no | `make organize-decline S=s-001` |
| `scripts/organize.py decide --accepted` | Marks a merge or split accepted after it was made by hand (the script does not apply those yet) | After a hand-made merge or split | `PYTHONPATH=src python3 .claude/skills/organize-questions/scripts/organize.py decide s-001 --accepted` |
| `scripts/organize.py baseline` | Writes `.claude/loop/saturation.json` with every question sources have raised so far marked as seen, and no rounds; refuses if the file exists | Once, before the first measured round (done 2026-12-06) | `PYTHONPATH=src python3 .claude/skills/organize-questions/scripts/organize.py baseline` |
| `catalog/saturation.py` | When new questions close. `merge` counts the raised questions no earlier round saw as new (a new-question suggestion cites them in `asked_by`) or covered, logs `ev=organize_saturation` with `covered_pct`, and records the round. Once two measured rounds in a row are 80%+ covered, `prepare` sets `new_questions_allowed: false` and `merge` refuses new questions; links, theme moves, merges and splits go on (Omar, 2026-12-06) | To read or change the stop rule | edit, with `tst/unit/catalog/test_saturation.py` |
| `catalog/suggestions.py` | The rules, the merge, the line-by-line edits (`add_dependency`, `set_theme`, `question_note`) and the review-page section | Change what a suggestion may be or how it is applied | edit, with `tst/unit/catalog/test_suggestions.py` |
| `catalog/trial.py` | Try a change on a copy of the vault, rebuild and check; shared with `promote_note.py` | Any script that must not leave the vault broken | import it |

## Steps

1. **Prepare.** `make organize-prepare`. Read the `ev=organize_prepared` line: how many
   questions, themes and raised questions went in, and how many were skipped as private.
2. **Suggest.** Start one `question-organizer` agent with the batch path. (In the session that
   added the agent file it does not load yet; start a `general-purpose` agent and tell it to read
   and follow `.claude/agents/question-organizer.md`.)
3. **Merge.** `make organize-merge`, then `make vault-build` and `make vault-check`. Read every
   `ev=suggestion_refused` line; a refusal is the agent's mistake, not something to fix by hand.
   Read the `ev=organize_saturation` line too: `covered_pct` for this round and whether new
   questions stay open next round.
4. **Ask Omar.** `make site-build` puts every open row on http://127.0.0.1:7140/decide (served
   by `make site-serve`), one card each with Yes and No buttons; point him there. Each button
   leaves a page comment ("Yes to s-006: …"); when the watcher prints it, follow
   `development-manager:answer-page-comments`, run step 5 for that id, rebuild the site and reply
   on the card naming the commit. He can also answer in the chat (`make organize-list` shows the
   rows). Never accept one he has not said yes to: a "Yes to <id>" comment from him is that yes,
   and only for that id. Any other comment on a card is a question or a note, not an answer.
   The page also lists proposed questions and concepts, whose ref is the note id (`q-…`, `c-…`).
   For "Yes to q-…/c-…", change only the note's `state: proposed` line to `state: accepted`; for
   "No to q-…/c-…", `git rm` the note. Then `make vault-build` and `make vault-check` (a link to
   the removed note fails here; drop that link and say so in the reply).
5. **Apply.** For each yes: `make organize-accept S=<id>`. For each no: `make organize-decline S=<id>`.
   Then `make vault-build`, `make vault-check`, and commit the changed questions with
   `vault/suggestions.yaml` and `vault/review.md`, staged by name.

## What accept does to a file

- **depends-on:** adds one `- {id: ..., reason: ...}` line under the question's `depends_on:`.
- **theme:** replaces the `theme:` line.
- **new-question:** writes `vault/questions/<id>.md` with `state: proposed`, `status: open`,
  `weight: 0`, and `asked_by` from the source and second. Omar's yes to the suggestion is not a yes
  to `state: accepted`; that stays his call on the question itself.

Each edit parses the file again and refuses if anything but that field changed. A merge or split
is listed and can be declined, but is made by hand for now (then `decide --accepted`).
