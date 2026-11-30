"""Check the claims a model wrote from one batch, and turn the good ones into vault notes.

The read step hands back an answers file:

    {"claims": [{"passage": 3, "statement": "...", "start_seconds": 130, "end_seconds": 170,
                 "answers": [{"question": "q-x", "stance": "agrees"}],
                 "same_as": "v-abc-03"}],          # optional: it repeats that claim
     "new_questions": [{"passage": 5, "question": "...?", "why": "..."}]}

Every rule here is checked against the batch itself, so a claim can only point at a passage that
exists, a time inside that passage, a public question that was offered, and (for a repeat) a
claim from another source that the batch listed as similar. A statement that
copies a long run of the passage's words is refused: claims are paraphrases.

Pure functions; the skill's merge script does the file and network work.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from datetime import date
from typing import Any

import yaml

from knowledge_agents.catalog.derive import STANCES
from knowledge_agents.catalog.speakers import speaker_for

MAX_STATEMENT_WORDS = 40
MAX_COPIED_WORDS = 9  # a run of 10+ words taken from the passage is a quote, not a paraphrase
WORD_RE = re.compile(r"[a-z0-9']+")


@dataclass
class Checked:
    claims: list[dict[str, Any]] = field(default_factory=list)  # ready to write
    refused: list[tuple[int, str]] = field(default_factory=list)  # (claim index, why)
    new_questions: list[dict[str, Any]] = field(default_factory=list)
    trimmed: list[tuple[int, str]] = field(default_factory=list)  # (claim index, what was trimmed)


def longest_copied_run(statement: str, passage: str) -> int:
    """The longest run of words the statement shares, in order, with the passage."""
    a, b = WORD_RE.findall(statement.lower()), WORD_RE.findall(passage.lower())
    best, prev = 0, [0] * (len(b) + 1)
    for x in a:
        cur = [0] * (len(b) + 1)
        for j, y in enumerate(b, start=1):
            if x == y:
                cur[j] = prev[j - 1] + 1
                best = max(best, cur[j])
        prev = cur
    return best


def passage_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def is_note_batch(batch: dict[str, Any]) -> bool:
    """A batch cut from a NotePlan note: its passages carry heading paths, not times."""
    return batch.get("kind") == "note"


def check(batch: dict[str, Any], answers: dict[str, Any], public_questions: set[str]) -> Checked:
    passages = {p["n"]: p for p in batch.get("passages", [])}
    timed = not is_note_batch(batch)
    out = Checked()
    for i, c in enumerate(answers.get("claims") or []):
        if timed:
            c, note = _trim_to_passage(c, passages)
            if note:
                out.trimmed.append((i, note))
        else:
            c = {k: v for k, v in c.items() if k not in ("start_seconds", "end_seconds")}
        why = _problem(c, passages, public_questions, timed)
        if why:
            out.refused.append((i, why))
        else:
            out.claims.append(c)
    for q in answers.get("new_questions") or []:
        text = str(q.get("question", "")).strip()
        if q.get("passage") in passages and text.endswith("?"):
            out.new_questions.append({"passage": q["passage"], "question": text, "why": str(q.get("why", "")).strip()})
    return out


MIN_INSIDE = 0.5  # share of a claim's time that must lie inside its passage for it to be trimmed


def _trim_to_passage(c: dict[str, Any], passages: dict[int, dict[str, Any]]) -> tuple[dict[str, Any], str | None]:
    """A claim whose times run past its passage, with at least MIN_INSIDE of them inside, is
    trimmed to the passage: the model guesses where a point ends, and the link still lands on
    the passage that says it. Anything further out is left for _problem to refuse."""
    p = passages.get(c.get("passage"))
    start, end = c.get("start_seconds"), c.get("end_seconds")
    if p is None or not all(isinstance(t, int) and not isinstance(t, bool) for t in (start, end)) or start > end:
        return c, None
    lo, hi = int(p["start_seconds"]), int(p["end_seconds"]) + 1
    if lo <= start and end <= hi:
        return c, None
    inside = min(end, hi) - max(start, lo)
    if inside < MIN_INSIDE * max(end - start, 1):
        return c, None
    new = {**c, "start_seconds": max(start, lo), "end_seconds": min(end, hi)}
    return new, f"{start}-{end}s trimmed to {new['start_seconds']}-{new['end_seconds']}s (passage {p['n']})"


def _problem(c: dict[str, Any], passages: dict[int, dict[str, Any]], public_questions: set[str],
             timed: bool = True) -> str | None:
    p = passages.get(c.get("passage"))
    if p is None:
        return f"passage {c.get('passage')!r} is not in the batch"
    statement = str(c.get("statement", "")).strip()
    if not statement:
        return "statement is empty"
    if len(statement.split()) > MAX_STATEMENT_WORDS:
        return f"statement has {len(statement.split())} words; keep it under {MAX_STATEMENT_WORDS}"
    run = longest_copied_run(statement, p["text"])
    if run > MAX_COPIED_WORDS:
        return f"statement copies {run} words in a row from the passage; paraphrase it"
    if timed:
        start, end = c.get("start_seconds"), c.get("end_seconds")
        if not all(isinstance(t, int) and not isinstance(t, bool) for t in (start, end)):
            return "start_seconds and end_seconds must be whole seconds"
        lo, hi = int(p["start_seconds"]), int(p["end_seconds"]) + 1
        if not lo <= start <= end <= hi:
            return f"{start}-{end}s is outside passage {p['n']} ({lo}-{hi}s)"
    pairs = c.get("answers") or []
    if not pairs:
        return "answers no question; propose it under new_questions instead"
    for a in pairs:
        if not isinstance(a, dict) or a.get("question") not in public_questions:
            return f"question {a.get('question') if isinstance(a, dict) else a!r} is not a public catalog question"
        if a.get("stance") not in STANCES:
            return f"stance {a.get('stance')!r}; use one of {list(STANCES)}"
    same = c.get("same_as")
    if same is not None and same not in {s["id"] for s in p.get("similar_claims") or []}:
        return f"same_as {same!r} was not one of passage {p['n']}'s similar claims"
    return None


SEEN_OVERLAP = 0.5  # share of the shorter claim's time two claims must share to be the same point


def seen_before(claim: dict[str, Any], earlier: list[dict[str, Any]]) -> bool:
    """Whether a rerun's claim restates one of the same video's earlier claims: their times
    overlap by at least SEEN_OVERLAP of the shorter one, and they answer a question in common.
    A rerun replaces the video's own claims (the batch never offers them as same_as targets),
    so this is how its report tells a point it already had from one it adds."""
    asked = {a["question"] for a in claim["answers"]}
    s, e = claim["start_seconds"], max(claim["end_seconds"], claim["start_seconds"] + 1)
    for old in earlier:
        os_, oe = old["start_seconds"], max(old["end_seconds"], old["start_seconds"] + 1)
        shared = min(e, oe) - max(s, os_)
        if shared >= SEEN_OVERLAP * min(e - s, oe - os_) and asked & {a["question"] for a in old["answers"]}:
            return True
    return False


def seen_before_in_note(claim: dict[str, Any], heading_path: list[str], earlier: list[dict[str, Any]]) -> bool:
    """A note has no times, so a re-read's claim restates an earlier one from the same note when
    both sit under the same heading path and answer a question in common."""
    asked = {a["question"] for a in claim["answers"]}
    return any(list(old.get("heading_path") or []) == list(heading_path)
               and asked & {a["question"] for a in old.get("answers") or []} for old in earlier)


def note_claim_notes(nid: str, batch: dict[str, Any], claims: list[dict[str, Any]],
                     visibility: str = "private") -> dict[str, str]:
    """Claim id -> note text for claims from a NotePlan note. Ids are the note id and a number in
    section order, so a rerun on the same answers writes the same files. A note claim carries
    its heading path in place of times and a link; its speaker is the note's author, Omar, so it
    is left unattributed until a note says otherwise."""
    passages = {p["n"]: p for p in batch["passages"]}
    notes = {}
    ordered = sorted(enumerate(claims), key=lambda kc: (kc[1]["passage"], kc[0]))
    for k, (_, c) in enumerate(ordered, start=1):
        cid = f"{nid}-{k:02d}"
        meta = {
            "id": cid,
            "statement": c["statement"].strip(),
            "source": nid,
            "speaker": "unattributed",
            "answers": [{"question": a["question"], "stance": a["stance"]} for a in c["answers"]],
            **({"same_as": c["same_as"]} if c.get("same_as") else {"new": True}),
            "heading_path": list(passages[c["passage"]]["heading_path"]),
            "passage_hash": passage_hash(passages[c["passage"]]["text"]),
            "visibility": visibility,
        }
        where = " › ".join(meta["heading_path"])
        notes[cid] = _note(meta, f"# {meta['statement']}\n\nFrom the note, under {where}.\n")
    return notes


def note_source_note(nid: str, title: str, visibility: str = "private") -> str:
    """The source note for a NotePlan note: its title only. Its file path never enters the vault."""
    return _note({"id": nid, "title": title, "visibility": visibility}, f"# {title}\n\nA NotePlan note.\n")


def video_id_note(vid: str) -> str:
    return f"v-{vid}"


def claim_notes(vid: str, batch: dict[str, Any], claims: list[dict[str, Any]],
                today: date, video_spans: list[dict[str, Any]] | None = None) -> dict[str, str]:
    """Claim id -> note text. Ids are the video note id and a number in time order, so a rerun
    on the same answers writes the same files. Each claim's speaker is worked out from the
    video's speaker spans (unattributed when there are none)."""
    passages = {p["n"]: p for p in batch["passages"]}
    src = video_id_note(vid)
    notes = {}
    for k, c in enumerate(sorted(claims, key=lambda c: (c["start_seconds"], c["passage"])), start=1):
        cid = f"{src}-{k:02d}"
        meta = {
            "id": cid,
            "statement": c["statement"].strip(),
            "source": src,
            "speaker": speaker_for(c["start_seconds"], c["end_seconds"], video_spans or []),
            "answers": [{"question": a["question"], "stance": a["stance"]} for a in c["answers"]],
            **({"same_as": c["same_as"]} if c.get("same_as") else {"new": True}),
            "start_seconds": c["start_seconds"],
            "end_seconds": c["end_seconds"],
            "link": f"https://www.youtube.com/watch?v={vid}&t={c['start_seconds']}s",
            "verified_at": today.isoformat(),
            "passage_hash": passage_hash(passages[c["passage"]]["text"]),
            "visibility": "public",
        }
        body = f"# {meta['statement']}\n\n[At {_clock(c['start_seconds'])} in the video]({meta['link']})\n"
        notes[cid] = _note(meta, body)
    return notes


def video_note(vid: str, title: str, channel: str, published: date,
               video_spans: list[dict[str, Any]] | None = None) -> str:
    meta = {"id": video_id_note(vid), "title": title, "channel": channel,
            "url": f"https://www.youtube.com/watch?v={vid}", "published": published.isoformat(),
            "visibility": "public"}
    if video_spans:
        meta["speakers"] = sorted({s["speaker"] for s in video_spans})
        meta["speaker_spans"] = video_spans
    return _note(meta, f"# {title}\n\n{channel}, {published.isoformat()}.\n")


def _clock(seconds: int) -> str:
    return f"{seconds // 60}:{seconds % 60:02d}"


def _note(meta: dict[str, Any], body: str) -> str:
    front = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000)
    return f"---\n{front}---\n\n{body}"
