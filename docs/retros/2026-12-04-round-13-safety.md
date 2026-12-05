---
date: 2026-12-04
repo: knowledge-agents
session: question-catalog loop, rounds 12 and 13
branch: loop/round-13-safety
folded: no
---

## Snags
- `.claude/skills/ingest-source/scripts/name_speakers.py`: a talk with no speaker-change marks is
  one turn, so a host's questions at its end left three of six talks unnamed. Fixed with
  `until_words`; a talk where the voices go back and forth all through still can't be named.
- `.claude/agents/speaker-namer.md`: an edited agent file is not reloaded in the session that
  edited it; the namer ran on the old rules. CLAUDE.md gotcha 21 now says so; use a
  `general-purpose` agent told to read the file.
- The agent's Write tool can't overwrite an answers file it was told never to read, so a rerun
  wrote nothing. `--prepare` now removes the old answers file. The claim reader has the same rule
  and may hit the same snag on a rerun.

## Worth copying
- Picking videos from the research judge's "answers"/"discusses" YouTube links whose title names
  the speaker gave a round of six named talks with no extra searching.
