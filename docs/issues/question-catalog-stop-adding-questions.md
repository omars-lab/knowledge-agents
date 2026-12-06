# The catalog had no rule for when to stop adding questions

## What happened

The question-catalog loop's goal is that every accepted question has claims from two named
speakers. Each round answered the newest questions by reading videos, and those videos raised
new questions: about 8 a round. The organizer turned about 4 of them into suggestions, and Omar
said yes to nearly all. The catalog grew from 16 questions (2026-12-02) to 55 (2026-12-06), so
"done" moved back every round and the loop could never finish. Omar asked (2026-12-06): "when does
our loop stop adding questions? do we have a good stop criterion?" It did not: the loop's stop rules
were about the whole loop (goal met, everything waits on Omar, a gate fails twice, three wasted
rounds, $20 spent), and none limited new questions. The $20 rule could not fire either, since every
loop line logged `cost_usd=unknown`.

## What we chose, and why

Saturation, the usual stop in qualitative research: stop adding categories once new sources mostly
fit the ones you have. The organizer already said this in prose each round ("about a dozen already
covered"); now it is counted. Omar picked it over a fixed cap (arbitrary, blocks a strong late
question), a higher bar per question (slows growth but never ends it) and pausing new questions
until the backlog is answered (good questions wait with no end in sight).

## How it works

`src/knowledge_agents/catalog/saturation.py`, used by `organize.py`:

- Each organizer `merge` counts the raised questions no earlier round saw. One is **new** when a
  new-question suggestion cites it in `asked_by`, else **covered**. The round's counts go to
  `.claude/loop/saturation.json` and `ev=organize_saturation ... covered_pct=`.
- When two measured rounds in a row are 80%+ covered, `prepare` sets `new_questions_allowed: false`
  in the batch and `merge` refuses any new-question suggestion with a logged reason. Links, theme
  moves, merges and splits stay open.
- The record keeps only what happened (seen keys, each round's counts); the share and the open or
  closed state are worked out when read. `organize.py baseline` wrote it once on 2026-12-06 with
  the 166 questions raised so far marked as seen, so the next organizer round is the first measured.

## Still open

The loop does not yet record what a round costs, so the $20 stretch rule stays unchecked.
