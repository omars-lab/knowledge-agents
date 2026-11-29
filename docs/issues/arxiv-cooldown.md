# arXiv refuses new searches after a burst (HTTP 429)

**Found:** 2026-11-28, running `make research-fetch ALL=1` for the first time on all 12 questions.

## What happened

The first full run sent about 22 arXiv searches less than a second apart. After that, every new
search came back `HTTP 429` ("too many requests"), and four questions were stored with arXiv as
`couldnt_check`.

Adding a 3.5-second gap between arXiv calls (`MIN_GAP` in
`.claude/skills/research-questions/scripts/research.py`, as arXiv's API terms ask for one call
every 3 seconds) did not help on the second run. The same four questions failed again.

## What the evidence showed

Checked by hand with `curl` during the cooldown:

- a search arXiv had already answered (`"llm evals"`, `"benchmark contamination"`) returned 200;
- a search it had not answered yet (`"scaling laws"`) returned 429, both on `all:` and `ti:`.

So arXiv serves a saved copy of answers it already gave, and turns away anything new from this
machine for a while after a burst. The gap prevents the burst. It cannot lift a cooldown that has
already started.

## What changed

- The script keeps the 3.5-second arXiv gap, so a fresh run never starts a burst, and logs each
  wait as `ev=http_pace`.
- A site that refuses stays `couldnt_check` with its reason. It is never stored as zero links.
- During a cooldown: judge the questions that came back whole, and fetch the refused ones again
  once a new arXiv search returns 200. Fetching overwrites `batch.json` and renumbers the
  candidates, so any question that was fetched again must be judged again too.
