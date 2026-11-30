# Most videos' captions carry no speaker-change marks

**Found 2026-11-29**, while picking a third video to read into the catalog.

## What was assumed

Speaker naming (`name_speakers.py`, the `speaker-namer` agent) splits a video into turns at the
raw caption track's speaker-change marks (`>>` on a word flagged `isSpeakerChange`, in `en-orig`).
The model then names each turn from the video's title, description and what is said. The first
two videos had marks: the WEKA interview (`glttBBNorlQ`) 50, the satire video (`0Iqqy3nCp54`)
enough for 57 turns. A four-person panel (`i8Qdq_GSAGc`) had only 4, which was already known as
"the marks miss turns".

## What the evidence showed

Four more videos, all from the web research for `q-reasoning-models`, have **no marks at all**,
checked both through the parser (`ev=captions marks=0 turns=1`) and by counting the escaped `>>`
in the raw files:

| Video | Kind | Words | Marks |
|---|---|---|---|
| `w9eQJdBRC5o` | two named people talking (a podcast clip) | 762 | 0 |
| `xCRvOUykOX0` | an explainer | 2,238 | 0 |
| `f0RbwrBcFmc` | a talk | 2,879 | 0 |
| `ebnX5Ur1hBk` | a lecture with one named speaker | 7,692 | 0 |

So YouTube's automatic captions add the marks to some videos and not others. A two-person
conversation can have none. Without marks the whole video is one turn.

## What changed

- `name_speakers.py --prepare` now logs `ev=speaker_marks_none` when a video has no marks, so
  this never passes silently.
- No change to the rules. With one turn, the speaker namer names it only when one voice holds the
  whole video and the details name that person (a lecture, a solo explainer). Otherwise it leaves
  the turn out and every claim stays `unattributed`. That is the safe outcome: claims still answer
  questions, and a wrong name on a public page is worse than none.

## What this leaves open

Naming speakers in a conversation without marks needs the audio: speaker diarization, which
labels "speaker 1 / speaker 2" by voice (pyannote, run locally, is the usual tool). The plan said
audio analysis is added only if real use shows it is needed. This is that evidence, from 4 of 6
videos tried, though not yet a measured share across the catalog. Count marks on the next batch of
videos before building it. If most conversations lack marks, diarization is the next speaker step.
