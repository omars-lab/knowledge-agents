"""Check who a model says is speaking in one video, and work out each claim's speaker from it.

The speaker step hands back an answers file:

    {"speakers": [{"key": "A", "name": "Ada Example", "role": "...", "same_as": "sp-ada-example"}],
     "turns": [{"n": 2, "speaker": "A"}, {"n": 3, "speaker": "A"}]}

A turn left out stays unattributed. Two rules keep a confident wrong name off a public page:

- a name must be spelled out in the video's own written details (title, description or chapter
  titles). Captions mishear names, so a name heard only in them is refused. The channel's name
  never counts: a channel is not a person;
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
    """The title, description and chapter titles. The channel's name is left out on purpose: it
    never stands in for a speaker (Omar, 2026-11-29), so a name found only there is refused."""
    chapters = " ".join(str(c.get("title", "")) for c in details.get("chapters") or [])
    return _fold(" ".join(str(details.get(k) or "") for k in ("title", "description")) + " " + chapters)


def check(batch: dict[str, Any], answers: dict[str, Any]) -> Named:
    out = Named()
    details = f" {written_details(batch.get('details') or {})} "
    known = {s["id"]: s["name"] for s in batch.get("known_speakers") or []}
    keys: dict[str, str] = {}
    for s in answers.get("speakers") or []:
        key, name = str(s.get("key", "")).strip(), str(s.get("name", "")).strip()
        if not key or not name:
            out.refused.append(f"speaker {s!r} needs a key and a name")
            continue
        if f" {_fold(name)} " not in details:
            out.refused.append(f"speaker {key} '{name}' is not spelled in the video's title, "
                               "description or chapters (the channel's name does not count); "
                               "leave them unattributed")
            continue
        same = s.get("same_as")
        if same is not None and same not in known:
            out.refused.append(f"speaker {key} same_as {same!r} is not one of the batch's known speakers")
            continue
        sid = same or speaker_id(name)
        keys[key] = sid
        out.speakers[sid] = {"name": known.get(sid, name), "role": str(s.get("role") or "").strip(),
                             "new": sid not in known}
    turns = {t["n"]: t for t in batch.get("turns") or []}
    labels: dict[int, str] = {}
    for t in answers.get("turns") or []:
        n, key = t.get("n"), t.get("speaker")
        if n not in turns:
            out.refused.append(f"turn {n!r} is not in the batch")
        elif key not in keys:
            out.refused.append(f"turn {n} names speaker {key!r}, which is not a kept speaker")
        else:
            labels[n] = keys[key]
    out.spans = spans([turns[n] for n in sorted(turns)], labels)
    return out


def spans(turns: list[dict[str, Any]], labels: dict[int, str]) -> list[dict[str, Any]]:
    """Run labelled turns together while the speaker stays the same; a gap or unlabelled turn ends a span."""
    out: list[dict[str, Any]] = []
    last = None
    for t in turns:
        sid = labels.get(t["n"])
        if sid is None:
            last = None
            continue
        start, end = int(t["start_seconds"]), int(round(t["end_seconds"]))
        if last is not None and out[-1]["speaker"] == sid and last == t["n"] - 1:
            out[-1]["end_seconds"] = end
        else:
            out.append({"start_seconds": start, "end_seconds": end, "speaker": sid})
        last = t["n"]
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
