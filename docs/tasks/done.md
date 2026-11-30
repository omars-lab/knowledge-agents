# Done

Finished work on the question catalog (branch `phase1/vault`, PR #4), moved here from the
session's task list on 2026-11-29. What each piece does is in `docs/CATALOG.md`; why the plan
looks the way it does is in `docs/plans/question-catalog.md`.

## Making the public repo safe
- Phase 0: private content cleaned out of the tracked files, and `make public-check` added.
- The old default password (`knowledge123`) moved out of scripts and docs.
- Private text scrubbed from git history (Omar's call), then the branches pushed.
- Licence made consistent: GPL v3 in both `LICENSE` and `pyproject.toml`.
- Nine old unit test failures that were hidden on main fixed.

## Picking the tools
- Two independent researchers on the tool picks (site builder, card renderer, speaker naming).
- One checker read both and wrote the combined recommendation.

## The catalog
- Phase 1: `vault/`, the note formats, `make vault-check`, the first draft questions.
- Key concepts: concept notes and their checker, then the matcher, concept pages and glossary.
- Phase 3: the question organiser (suggest, review on `vault/review.md`, accept or decline).
- Phase 5: a card per public claim, as a page and as PNGs at three sizes.
- Phase 7: `make catalog-export` for the social hub.

## Reading sources in
- Phase 2: the original-language caption track, which carries the speaker-change marks.
- Captions cut into ~60 s passages.
- A batch file of passages, each with its three closest catalog questions.
- The read step (the model writes claims) and the merge into `vault/claims`.
- Claims that repeat one already in the vault are spotted (`same_as`).
- Speakers named from the video's details and cues in the captions.
- NotePlan notes as a source, behind an approved-folders list.
- NotePlan folders: Omar named none, so none are read.

## The site
- The vault site built locally with Quartz 5.3.1 and added to the hub.
- First publish, online at https://blog.bytesofpurpose.com/knowledge-agents/.
