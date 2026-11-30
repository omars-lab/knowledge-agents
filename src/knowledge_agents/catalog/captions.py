"""Read YouTube's raw automatic caption track (`en-orig`, json3) into words and speaker turns.

The raw track is the only one that keeps YouTube's speaker-change marks: a word flagged
`isSpeakerChange: 1` whose text starts with `>>`. The `en` track, and the SRT that the shared
`yt-transcript.sh` converts it to, drop them (docs/research/tool-picks.md, question 3).

A mark says the speaker changed, never who it is, and it misses many turns, so a turn here is a
hint for naming speakers, not an answer.

Shape of a json3 file, as YouTube serves it (checked on a real panel video, 2026-11-29):

    {"events": [
      {"tStartMs": 34400, "dDurationMs": 3700, "segs": [
        {"utf8": ">> All right.", "isSpeakerChange": 1},
        {"utf8": " Hi", "tOffsetMs": 800}, ...]},
      {"tStartMs": 38100, "aAppend": 1, "segs": [{"utf8": "\\n"}]},   # a line break, no words
      ...]}

A word starts at its event's `tStartMs` plus its own `tOffsetMs`.
"""

from __future__ import annotations

from dataclasses import dataclass
from statistics import median
from typing import Any

MARK = ">>"


class CaptionFormatError(ValueError):
    """The file is not a json3 caption track this reader knows; the message says what it found."""


@dataclass(frozen=True)
class Word:
    start_ms: int
    text: str
    speaker_change: bool


@dataclass(frozen=True)
class Turn:
    """The words between one speaker-change mark and the next."""

    start_seconds: float
    end_seconds: float
    text: str
    marked: bool  # False only for the words before the first mark


def words_from_json3(data: Any) -> list[Word]:
    """Every word in the track, in time order, with the `>>` mark taken off its text."""
    if not isinstance(data, dict) or not isinstance(data.get("events"), list):
        found = type(data).__name__ if not isinstance(data, dict) else f"keys {sorted(data)[:8]}"
        raise CaptionFormatError(
            f"expected a json3 caption track with an 'events' list, found {found}; "
            "fetch it with yt-dlp --sub-format json3"
        )
    words: list[Word] = []
    for i, event in enumerate(data["events"]):
        if not isinstance(event, dict):
            raise CaptionFormatError(f"event {i} is a {type(event).__name__}, expected an object")
        segs = event.get("segs")
        if not segs:
            continue  # a window or style event, with no text
        if "tStartMs" not in event:
            raise CaptionFormatError(f"event {i} has words but no tStartMs")
        start = int(event["tStartMs"])
        for seg in segs:
            raw = seg.get("utf8", "")
            changed = bool(seg.get("isSpeakerChange")) or raw.lstrip().startswith(MARK)
            text = raw.strip()
            if text.startswith(MARK):
                text = text[len(MARK):].strip()
            if not text and not changed:
                continue  # a line break
            words.append(Word(start + int(seg.get("tOffsetMs", 0)), text, changed))
    words.sort(key=lambda w: w.start_ms)
    return words


def turns(words: list[Word], end_ms: int | None = None) -> list[Turn]:
    """Split the words at each speaker-change mark.

    A turn ends where the next one starts; the last ends at `end_ms` (the video's length) when
    given, else at its last word.
    """
    groups: list[list[Word]] = []
    for w in words:
        if w.speaker_change or not groups:
            groups.append([])
        groups[-1].append(w)
    out: list[Turn] = []
    for i, group in enumerate(groups):
        nxt = groups[i + 1][0].start_ms if i + 1 < len(groups) else (end_ms or group[-1].start_ms)
        text = " ".join(w.text for w in group if w.text)
        out.append(Turn(group[0].start_ms / 1000, nxt / 1000, text, group[0].speaker_change))
    return out


@dataclass(frozen=True)
class Passage:
    """About a minute of the video: the unit the model reads and writes claims against."""

    start_seconds: float
    end_seconds: float
    text: str
    marks: int  # speaker-change marks inside it, the first word's included


TARGET_SECONDS = 60
MIN_SECONDS = 20  # a mark closes a passage only once it is at least this long


def passages(words: list[Word], end_ms: int | None = None,
             target_seconds: int = TARGET_SECONDS, min_seconds: int = MIN_SECONDS) -> list[Passage]:
    """Cut the words into passages of about `target_seconds`.

    A speaker-change mark starts a new passage once the current one is `min_seconds` long, so a
    passage tends to hold one speaker; with no mark, a passage closes at the first word past
    `target_seconds`. A passage ends where the next starts; the last at `end_ms` when given.
    """
    if min_seconds > target_seconds:
        raise ValueError(f"min_seconds ({min_seconds}) must not exceed target_seconds ({target_seconds})")
    groups: list[list[Word]] = []
    for w in words:
        if groups:
            length = (w.start_ms - groups[-1][0].start_ms) / 1000
            if length >= target_seconds or (w.speaker_change and length >= min_seconds):
                groups.append([])
        else:
            groups.append([])
        groups[-1].append(w)
    # A short tail (the last few words) joins the passage before it rather than standing alone.
    last_end = end_ms or (words[-1].start_ms if words else 0)
    if len(groups) > 1 and (last_end - groups[-1][0].start_ms) / 1000 < min_seconds:
        groups[-2].extend(groups.pop())
    out: list[Passage] = []
    for i, group in enumerate(groups):
        nxt = groups[i + 1][0].start_ms if i + 1 < len(groups) else (end_ms or group[-1].start_ms)
        text = " ".join(w.text for w in group if w.text)
        out.append(Passage(group[0].start_ms / 1000, nxt / 1000, text, sum(w.speaker_change for w in group)))
    return out


def summary(words: list[Word], track_turns: list[Turn]) -> dict[str, Any]:
    """Counts for the log and for open check 2 (how many real turns the marks miss)."""
    marked = [t for t in track_turns if t.marked]
    lengths = [t.end_seconds - t.start_seconds for t in marked]
    return {
        "words": len(words),
        "marks": sum(1 for w in words if w.speaker_change),
        "turns": len(track_turns),
        "first_mark_seconds": marked[0].start_seconds if marked else None,
        "median_turn_seconds": round(median(lengths), 1) if lengths else None,
        "longest_turn_seconds": round(max(lengths), 1) if lengths else None,
    }
