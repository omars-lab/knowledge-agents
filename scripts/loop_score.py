"""Print, and append to build/logs/loop.log, one line that measures the question catalog.

Each round of the catalog loop (.claude/loop/question-catalog.md) ends with this command, so
progress is a series of numbers in one log, not a feeling. Counts come from the vault and from
build/catalog/export.json (run `make catalog-export` first; the Make target does). A number that
can't be read is written as `unknown`, never guessed.

    make loop-score ITEM=<what this round did> [USED=yes|no] [EVAL="cli=7/7"] [COST=0.20] [MINUTES=30]
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT / "vault"
EXPORT = ROOT / "build" / "catalog" / "export.json"
LOG = ROOT / "build" / "logs" / "loop.log"


def _count_state(folder: Path, state: str) -> int:
    return sum(
        1
        for note in folder.glob("*.md")
        if f"\nstate: {state}\n" in note.read_text(encoding="utf-8")
    )


def _count_open_suggestions(path: Path) -> int:
    """Suggestions in vault/suggestions.yaml still waiting for Omar's yes or no."""
    if not path.exists():
        return 0
    rows = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("suggestions") or []
    return sum(1 for row in rows if row.get("decision") == "open")


def named_speakers(questions: list[dict], claims: list[dict]) -> dict[str, int]:
    """How many different named speakers answer each accepted question, in the export's order."""
    speaker_of = {c["id"]: (c.get("speaker") or {}).get("id") for c in claims}
    counts = {}
    for q in questions:
        if q.get("state") != "accepted":
            continue
        ids = [cid for group in (q.get("answers") or {}).values() for cid in group]
        counts[q["id"]] = len({speaker_of.get(cid) for cid in ids} - {None})
    return counts


def count_named_two(questions: list[dict], claims: list[dict]) -> int:
    """Accepted questions answered by claims from two or more different named speakers."""
    return sum(1 for n in named_speakers(questions, claims).values() if n >= 2)


def thin(questions: list[dict], claims: list[dict], top: int, below: int = 3) -> list[tuple[int, str, int]]:
    """Among the `top` highest-ranked accepted questions, those with fewer than `below` named
    speakers, as (place in the ranking, id, named speakers)."""
    counts = named_speakers(questions, claims)
    ranked = [qid for qid in counts][:top]
    return [(i + 1, qid, counts[qid]) for i, qid in enumerate(ranked) if counts[qid] < below]


def measure() -> dict[str, str]:
    if not EXPORT.exists():
        sys.exit(
            f"ev=loop_score_error msg=\"{EXPORT.relative_to(ROOT)} is missing; run make catalog-export\""
        )
    export = json.loads(EXPORT.read_text(encoding="utf-8"))
    questions = export["questions"]
    answered = sum(1 for q in questions if q.get("answers"))
    research = VAULT / "research"
    return {
        "questions": str(len(questions)),
        "answered": str(answered),
        "unanswered": str(len(questions) - answered),
        "named_two": str(count_named_two(questions, export["claims"])),
        "named_three": str(sum(1 for n in named_speakers(questions, export["claims"]).values() if n >= 3)),
        "researched": str(len(list(research.glob("q-*.yaml")))) if research.is_dir() else "unknown",
        "videos": str(len(list((VAULT / "sources" / "videos").glob("v-*.md")))),
        "claims": str(len(export["claims"])),
        "concepts": str(len(export.get("concepts", []))),
        "waiting_review": str(
            _count_state(VAULT / "questions", "proposed")
            + _count_state(VAULT / "concepts", "proposed")
            + _count_open_suggestions(VAULT / "suggestions.yaml")
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--item", default="none", help="what this round worked on, no spaces")
    parser.add_argument("--used", choices=["yes", "no", "unknown"], default="unknown")
    parser.add_argument("--eval", default="unknown", help='last catalog eval, e.g. "cli=7/7"')
    parser.add_argument("--cost", default="unknown", help="dollars this round spent")
    parser.add_argument("--minutes", default="unknown", help="minutes this round took")
    parser.add_argument("--dry", action="store_true", help="print only; don't append to the log")
    parser.add_argument("--thin", type=int, metavar="N",
                        help="list the N highest-ranked questions with under 3 named speakers, and log nothing")
    args = parser.parse_args()
    if args.thin is not None:
        if not EXPORT.exists():
            sys.exit(f"ev=loop_score_error msg=\"{EXPORT.relative_to(ROOT)} is missing; run make catalog-export\"")
        export = json.loads(EXPORT.read_text(encoding="utf-8"))
        for place, qid, named in thin(export["questions"], export["claims"], args.thin):
            print(f"ev=thin_question place={place} id={qid} named_speakers={named}")
        return

    fields = {"item": args.item.replace(" ", "-"), **measure(), "eval": args.eval.replace(" ", ""),
              "cost_usd": args.cost, "minutes": args.minutes, "used": args.used}
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    line = f"{stamp} pid={os.getpid()} ev=loop_round " + " ".join(f"{k}={v}" for k, v in fields.items())
    print(line)
    if not args.dry:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a", encoding="utf-8") as log:
            log.write(line + "\n")


if __name__ == "__main__":
    main()
