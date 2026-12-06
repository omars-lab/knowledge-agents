"""When to stop adding questions: saturation.

Each organizer round looks at the questions sources raised. A raised question that no earlier round
saw is counted once, in the round that first sees it: as *new* when one of that round's
new-question suggestions cites it in `asked_by`, else as *covered* (an existing question already
asks it, or it was too weak to suggest). When two measured rounds in a row are at least 80%
covered, new sources mostly repeat what the catalog asks, so new-question suggestions close;
links, theme moves, merges and splits stay open. Omar chose this rule on 2026-12-06.

The record (`.claude/loop/saturation.json`) keeps only what happened: the keys of raised questions
already seen, and each round's counts. The share covered and whether new questions are allowed are
worked out from it when read.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

THRESHOLD = 0.8
RUN = 2


class SaturationError(Exception):
    pass


def key(raised: dict[str, Any]) -> str:
    return f"{raised['source']}@{int(raised['at'])}"


def load(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SaturationError(
            f"no saturation record at {path}; run `organize.py baseline` once to mark the questions "
            "sources have raised so far as seen")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data.get("seen"), list) or not isinstance(data.get("rounds"), list):
        raise SaturationError(f"{path} needs a `seen` list and a `rounds` list")
    return data


def save(path: Path, data: dict[str, Any]) -> None:
    data = {"seen": sorted(set(data["seen"])), "rounds": data["rounds"]}
    path.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")


def baseline(raised: list[dict[str, Any]]) -> dict[str, Any]:
    return {"seen": sorted({key(r) for r in raised}), "rounds": []}


def measure(raised: list[dict[str, Any]], seen: list[str],
            suggested: list[dict[str, Any]]) -> dict[str, int]:
    """Count this round's unseen raised questions as new (cited by a new-question suggestion) or covered."""
    seen_set = set(seen)
    fresh = {key(r) for r in raised} - seen_set
    cited = {key(a) for s in suggested if s.get("kind") == "new-question"
             for a in s.get("asked_by") or [] if "source" in a and "at" in a}
    new = len(fresh & cited)
    return {"raised_new": len(fresh), "new": new, "covered": len(fresh) - new}


def share_covered(row: dict[str, Any]) -> float | None:
    return row["covered"] / row["raised_new"] if row.get("raised_new") else None


def new_questions_allowed(rounds: list[dict[str, Any]],
                          threshold: float = THRESHOLD, run: int = RUN) -> bool:
    """False once the last `run` measured rounds (ones that saw a raised question) were all saturated."""
    measured = [share_covered(r) for r in rounds if r.get("raised_new")]
    last = measured[-run:]
    return not (len(last) == run and all(s >= threshold for s in last))
