"""Check who a model says is speaking in one video, and work out each claim's speaker from it.

The speaker step hands back an answers file:

    {"speakers": [{"key": "A", "name": "Ada Example", "role": "...", "same_as": "sp-ada-example"}],
     "turns": [{"n": 2, "speaker": "A"}, {"n": 3, "speaker": "A", "until_words": "so what about the"}]}

A turn left out stays unattributed. `until_words` names a turn's speaker only up to where those
words start, and `from_words` only from where they start (each found exactly once in the caption
words), for a talk with a host's questions at its end or a host's introduction at its start.
Two rules keep a confident wrong name off a public page:

- a name must be spelled out in the video's own written details (title, description or chapter
  titles). Captions mishear names, so a name heard only in them is refused. The channel's name
  counts only within limits (`channel_speaker`): a full personal name, a video with one voice,
  and that voice saying the name;
- `same_as` may only point at a speaker the batch listed, and a new speaker's id is made here from
  the name, never by the model, so one person gets one id.

What is saved is the decision: the video's speaker spans (turns run together). A claim's speaker
is worked out from those spans: the one speaker holding at least SHARE of the claim's time, or
unattributed.

Pure functions; the skill's script does the file and network work.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from typing import Any

import yaml

from knowledge_agents.catalog.captions import Word
from knowledge_agents.catalog.rank import UNATTRIBUTED

SHARE = 0.75  # of a claim's time one speaker must hold to be named on it


@dataclass
class Named:
    speakers: dict[str, dict[str, Any]] = field(default_factory=dict)  # id -> {name, role, new}
    spans: list[dict[str, Any]] = field(default_factory=list)  # {start_seconds, end_seconds, speaker}
    refused: list[str] = field(default_factory=list)


def _fold(text: str) -> str:
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return " ".join(re.findall(r"[a-z0-9]+", plain.lower()))


def speaker_id(name: str) -> str:
    return "sp-" + _fold(name).replace(" ", "-")


def written_details(details: dict[str, Any]) -> str:
    """The title, description and chapter titles. The channel's name is left out: it stands in for
    a speaker only within the limits `channel_speaker` checks."""
    chapters = " ".join(str(c.get("title", "")) for c in details.get("chapters") or [])
    return _fold(" ".join(str(details.get(k) or "") for k in ("title", "description")) + " " + chapters)


# Words that mark a channel as a brand or a show, not one person's name.
NOT_A_PERSON = frozenset(
    "ai academy agency channel clips club co company daily digital ft hq inc institute lab labs "
    "learn live llc ltd media network news official podcast school show studio studios tech "
    "the tv university videos weekly".split())


# How a speaker introduces themselves, folded ("I'm" folds to "i m"). A brand channel is said as
# "this is <channel>", never after one of these, so this is also the check that a name is a person's.
INTRODUCTIONS = ("i m", "im", "i am", "my name is", "my name s")

# Words in the captions, title, description or chapters that mean a second voice is in the video.
# A video with no speaker-change marks comes out as one turn whoever speaks, so one turn alone is
# no proof. Matched on folded text as whole words; the stems also catch "interviews", "guests".
SECOND_VOICE = re.compile(
    r"\b(?:guest\w*|interview\w*|podcast\w*|episode\w*|panels?|feat|ft|q a|qa|joining (?:me|us)|joined by"
    r"|with me (?:today|is|here)|welcome to the show|thanks? (?:you )?for having me|great to be here"
    r"|in conversation|conversation with|(?:talking|speaking|chatting|chat|sitting down) (?:with|to))\b")

# The introduction must come in the turn's first words, as creators open a video; one heard later
# may be a quoted clip or a sponsor read in a compilation.
INTRO_WITHIN = 40


def channel_speaker(name: str, batch: dict[str, Any], speakers: int) -> str | None:
    """Why a channel's name may not stand for this speaker, or None when it may.

    Omar, 2026-12-02: a channel name counts as the speaker's name only when it is a full personal
    name, the video has one voice, and the speaker says that name. As checked here:

    - full personal name: 2 to 4 words, no digit, no word that marks a brand (NOT_A_PERSON);
    - one voice: one turn, one speaker listed, and no sign of a guest (SECOND_VOICE) in the
      captions, title, description or chapters;
    - says the name: the captions open with the whole name right after an introduction ("I'm
      ...", "my name is ...") within the first INTRO_WITHIN words. That also keeps out a brand
      said as "this is <channel>".
    """
    details = batch.get("details") or {}
    channel = _fold(str(details.get("channel") or ""))
    if _fold(name) != channel:
        return "is not spelled in the video's title, description or chapters, nor is it the channel's name"
    words = channel.split()
    if not 2 <= len(words) <= 4 or any(w.isdigit() or w in NOT_A_PERSON for w in words):
        return "is the channel's name, but the channel is not a full personal name"
    turns = batch.get("turns") or []
    said = _fold(' '.join(str(t.get('text') or '') for t in turns))
    written = written_details(details)
    if len(turns) != 1 or speakers != 1 or SECOND_VOICE.search(said) or SECOND_VOICE.search(written):
        return "is the channel's name, but the video has more than one voice"
    opening = f" {' '.join(said.split()[:INTRO_WITHIN + len(words) + 3])} "
    if not any(f" {intro} {channel} " in opening for intro in INTRODUCTIONS):
        return "is the channel's name, but the speaker never introduces themselves by it at the start of the captions"
    return None


def channel_spelling(channel: str) -> str:
    """The channel's name as a person's name: its letters (accents kept), spaces, hyphens and
    apostrophes, so a decorated channel ("Cara Quill ✨") is saved as "Cara Quill"."""
    return " ".join(re.sub(r"[^\w\s'’-]|[\d_]", " ", channel).split())


def check(batch: dict[str, Any], answers: dict[str, Any], words: list[Word] | None = None) -> Named:
    out = Named()
    details = f" {written_details(batch.get('details') or {})} "
    known = {s["id"]: s["name"] for s in batch.get("known_speakers") or []}
    keys: dict[str, str] = {}
    listed = answers.get("speakers") or []
    people = {_fold(str(s.get("name", ""))) for s in listed
              if str(s.get("key", "")).strip() and str(s.get("name", "")).strip()}
    for s in listed:
        key, name = str(s.get("key", "")).strip(), str(s.get("name", "")).strip()
        if not key or not name:
            out.refused.append(f"speaker {s!r} needs a key and a name")
            continue
        if f" {_fold(name)} " not in details:
            why = channel_speaker(name, batch, len(people))
            if why:
                out.refused.append(f"speaker {key} '{name}' {why}; leave them unattributed")
                continue
            name = channel_spelling(str((batch.get("details") or {}).get("channel")))  # not the model's spelling
        same = s.get("same_as")
        if same is not None and same not in known:
            out.refused.append(f"speaker {key} same_as {same!r} is not one of the batch's known speakers")
            continue
        if same is None and len(name.split()) < 2:
            # A first name alone ("Dan") would make an id that any later Dan collides with.
            out.refused.append(f"speaker {key} '{name}' is only one name; a new speaker needs "
                               "the full name the details spell, else leave them unattributed")
            continue
        sid = same or speaker_id(name)
        keys[key] = sid
        out.speakers[sid] = {"name": known.get(sid, name), "role": str(s.get("role") or "").strip(),
                             "new": sid not in known}
    turns = {t["n"]: t for t in batch.get("turns") or []}
    labels: dict[int, str] = {}
    starts: dict[int, float] = {}
    ends: dict[int, float] = {}
    for t in answers.get("turns") or []:
        n, key = t.get("n"), t.get("speaker")
        if n not in turns:
            out.refused.append(f"turn {n!r} is not in the batch")
            continue
        if key not in keys:
            out.refused.append(f"turn {n} names speaker {key!r}, which is not a kept speaker")
            continue
        cuts: dict[str, float] = {}
        for cut in CUTS:
            if t.get(cut) is None:
                continue
            at = phrase_seconds(words, turns[n], str(t[cut]))
            if isinstance(at, str):
                out.refused.append(f"turn {n} {cut} {t[cut]!r} {at}; the turn stays unattributed")
                break
            cuts[cut] = at
        else:
            if cuts.get("from_words", -1.0) >= cuts.get("until_words", float("inf")):
                out.refused.append(f"turn {n} from_words come after its until_words; the turn stays unattributed")
                continue
            labels[n] = keys[key]
            if "from_words" in cuts:
                starts[n] = cuts["from_words"]
            if "until_words" in cuts:
                ends[n] = cuts["until_words"]
    out.spans = spans([turns[n] for n in sorted(turns)], labels, ends, starts)
    for sid in [s for s in out.speakers if s not in labels.values()]:
        # A new speaker with no turn would get a page that links to nothing they said.
        if out.speakers[sid]["new"]:
            del out.speakers[sid]
            out.refused.append(f"speaker {sid} has no named turn, so no page is made for them")
    return out


UNTIL_MIN_WORDS = 4  # fewer words than this ("so", "thank you") turn up too often to pin a moment

# A turn's speaker may be named only from where `from_words` start (a host's introduction comes
# first) and only up to where `until_words` start (a host's questions come last).
CUTS = ("from_words", "until_words")


def phrase_seconds(words: list[Word] | None, turn: dict[str, Any], phrase: str) -> float | str:
    """Where a voice changes inside a turn: the time of the first of `phrase`'s words, found
    exactly once among the caption words inside the turn. A turn with no marks holds a whole talk,
    and a host's introduction before it or questions after it would otherwise keep the whole talk
    unnamed. Returns why not, as text, when the phrase can't pin one moment."""
    want = _fold(phrase).split()
    if len(want) < UNTIL_MIN_WORDS:
        return f"has fewer than {UNTIL_MIN_WORDS} words"
    if not words:
        return "can't be placed: no caption words were given"
    start, end = float(turn["start_seconds"]), float(turn["end_seconds"])
    inside = [(w.start_ms / 1000, piece) for w in words if start <= w.start_ms / 1000 <= end
              for piece in _fold(w.text).split()]
    said = [piece for _, piece in inside]
    hits = [i for i in range(len(said) - len(want) + 1) if said[i:i + len(want)] == want]
    if len(hits) != 1:
        return f"is found {len(hits)} times in the turn, not once"
    at = inside[hits[0]][0]
    if at <= start:
        return "is where the turn starts, so no one speaks before it"
    return at


def spans(turns: list[dict[str, Any]], labels: dict[int, str],
          ends: dict[int, float] | None = None,
          starts: dict[int, float] | None = None) -> list[dict[str, Any]]:
    """Run labelled turns together while the speaker stays the same; a gap or unlabelled turn ends a
    span, and so does a turn cut short where a second voice starts (`ends`). A turn whose speaker
    starts partway in (`starts`) never joins the turn before it."""
    ends, starts = ends or {}, starts or {}
    out: list[dict[str, Any]] = []
    last = None
    for t in turns:
        sid = labels.get(t["n"])
        if sid is None:
            last = None
            continue
        start = int(starts[t["n"]]) if t["n"] in starts else int(t["start_seconds"])
        end = int(ends[t["n"]]) if t["n"] in ends else int(round(t["end_seconds"]))
        if (last is not None and out[-1]["speaker"] == sid and last == t["n"] - 1
                and t["n"] not in starts):
            out[-1]["end_seconds"] = end
        else:
            out.append({"start_seconds": start, "end_seconds": end, "speaker": sid})
        last = None if t["n"] in ends else t["n"]
    return out


def speaker_for(start: int, end: int, video_spans: list[dict[str, Any]]) -> str:
    """The speaker holding at least SHARE of [start, end], or unattributed."""
    end = max(end, start + 1)
    length = end - start
    held: dict[str, int] = {}
    for s in video_spans:
        overlap = min(end, s["end_seconds"]) - max(start, s["start_seconds"])
        if overlap > 0:
            held[s["speaker"]] = held.get(s["speaker"], 0) + overlap
    best = max(held.items(), key=lambda kv: kv[1], default=(UNATTRIBUTED, 0))
    return best[0] if best[1] / length >= SHARE else UNATTRIBUTED


def speaker_note(sid: str, name: str, role: str) -> str:
    front = yaml.safe_dump({"id": sid, "name": name, "visibility": "public"}, sort_keys=False,
                           allow_unicode=True, width=1000)
    body = f"# {name}\n\n{role}\n" if role else f"# {name}\n"
    return f"---\n{front}---\n\n{body}"
