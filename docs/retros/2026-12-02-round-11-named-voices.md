---
date: 2026-12-02
repo: knowledge-agents
session: question-catalog loop, round 11
branch: loop/round-11-named-voices, PR #46; loop/speaker-full-name
folded: no
---

## Snags
- `catalog/speakers.py` `check`: accepted a host the details named only as "Dan", which would have
  made `sp-dan`. Caught by a dry run and dropped by hand; the merge now refuses a new speaker with
  one name, and `.claude/agents/speaker-namer.md` says so.
- `.claude/agents/speaker-namer.md`: hosts named only in links or misheard in captions (Joe Walker,
  "Darish") stay unnamed, so interview hosts rarely count toward a question's named speakers.

## Worth copying
- Picking videos whose title or a personal channel names the speaker: all nine named their main
  speaker, and the five target questions each went from 0 or 1 named speakers to 2 to 4.
- Running nine claim readers at once and merging each as it lands kept the round under an hour.
