"""Suggest how to organise the catalog's questions, and apply only what Omar accepts.

    python .claude/skills/organize-questions/scripts/organize.py prepare
    python .claude/skills/organize-questions/scripts/organize.py merge [--dry]
    python .claude/skills/organize-questions/scripts/organize.py list
    python .claude/skills/organize-questions/scripts/organize.py accept S-ID
    python .claude/skills/organize-questions/scripts/organize.py decline S-ID [--note "why"]
    python .claude/skills/organize-questions/scripts/organize.py decide S-ID --accepted   # a merge or split done by hand
    python .claude/skills/organize-questions/scripts/organize.py baseline   # once: mark what sources raised so far as seen

prepare writes one batch to the cache (BATCH): every public question (id, text, theme, what it
depends on, its first paragraph), the themes, the new questions the claim-reader suggested while
reading sources, and every suggestion already made (so none is made twice). Private notes never go
in it. The question-organizer agent reads it and writes its suggestions to ANSWERS.

merge checks each suggestion against the vault (ids, reasons, repeats) and adds the good ones to
vault/suggestions.yaml as open rows; a refused one is logged with why. vault/review.md lists the
open rows after `make vault-build`.

Saturation (catalog/saturation.py, Omar's rule of 2026-12-06): merge counts the raised questions no
earlier round saw as new (a new-question suggestion cites them) or covered, and records the round in
.claude/loop/saturation.json. Once two measured rounds in a row are 80% covered, prepare tells the
agent new questions are closed and merge refuses them; links, theme moves, merges and splits go on.

accept makes one suggestion's change on a copy of the vault first, rebuilds it and runs every
rule, loops included; only when the copy is clean does it make the change in the real vault.
Run it only after Omar says yes to that suggestion.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import date
from pathlib import Path

REPO = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / ".claude" / "skills" / "ingest-source" / "scripts"))

import fetch_captions as fc  # noqa: E402  (for log(); it writes the ev= lines)

from knowledge_agents.catalog import graph, saturation, suggestions, trial  # noqa: E402
from knowledge_agents.catalog.vault import load_vault  # noqa: E402

CACHE = Path(os.environ.get("KA_CACHE", Path.home() / "Library" / "Caches" / "knowledge-agents"))
BATCH = CACHE / "organize" / "batch.json"
ANSWERS = CACHE / "organize" / "answers.json"
NEW_QUESTIONS = CACHE / "batches"
SATURATION = REPO / ".claude" / "loop" / "saturation.json"


def first_paragraph(body: str) -> str:
    for block in body.split("\n\n"):
        block = block.strip()
        if block and not block.startswith(("#", "<!--")):
            return block
    return ""


def raised_questions(batches: Path) -> tuple[list[dict], int]:
    """The new questions the claim-reader suggested, with the source and second they came from.
    Returns (questions, how many were skipped as private or unplaceable)."""
    out, skipped = [], 0
    for path in sorted(batches.glob("*.new-questions.json")):
        vid = path.name.split(".")[0]
        batch_path = batches / f"{vid}.json"
        starts = {}
        if batch_path.exists():
            starts = {p["n"]: p["start_seconds"] for p in json.loads(batch_path.read_text())["passages"]}
        for item in json.loads(path.read_text()):
            if item.get("private") or item.get("passage") not in starts:
                skipped += 1
                continue
            out.append({"question": item["question"], "why": item.get("why", ""),
                        "source": f"v-{vid}", "at": int(starts[item["passage"]])})
    return out, skipped


def public_raised(vault, batches: Path) -> tuple[list[dict], int]:
    """Raised questions from public sources only, and how many were skipped as private."""
    raised, skipped = raised_questions(batches)
    known_sources = {n.id for n in vault.notes.values() if n.public}
    return [r for r in raised if r["source"] in known_sources], skipped


def prepare(args) -> int:
    try:
        record = saturation.load(args.saturation)
    except saturation.SaturationError as exc:
        fc.log("error", msg=str(exc))
        return 1
    allowed = saturation.new_questions_allowed(record["rounds"])
    vault = load_vault(args.vault)
    questions = [{
        "id": q.id, "question": q.meta.get("question"), "theme": q.meta.get("theme"),
        "depends_on": [{"id": d, "reason": r} for d, r in _deps(q.meta)],
        "about": first_paragraph(q.body),
    } for q in vault.of_kind("question", public_only=True)]
    themes = [{"id": t.id, "title": t.meta.get("title", t.id), "about": first_paragraph(t.body)}
              for t in vault.of_kind("theme", public_only=True)]
    raised, skipped = public_raised(vault, args.batches)
    batch = {
        "questions": questions, "themes": themes, "raised_by_sources": raised,
        "new_questions_allowed": allowed,
        "already_suggested": suggestions.rows(vault),
        "answers_file": str(args.answers),
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(batch, indent=1, ensure_ascii=False), encoding="utf-8")
    fc.log("organize_prepared", questions=len(questions), themes=len(themes), raised=len(raised),
           skipped_private=skipped, already=len(batch["already_suggested"]), batch=args.out)
    fc.log("saturation_state", new_questions_allowed=allowed, measured_rounds=len(record["rounds"]),
           msg="new questions are closed: sources mostly repeat what the catalog asks" if not allowed
           else "new questions are open")
    return 0


def baseline(args) -> int:
    if args.saturation.exists():
        fc.log("error", msg=f"{args.saturation} already exists; baseline runs once, before the first measured round")
        return 1
    raised, _ = public_raised(load_vault(args.vault), args.batches)
    saturation.save(args.saturation, saturation.baseline(raised))
    fc.log("saturation_baseline", seen=len(raised), out=args.saturation)
    return 0


def _deps(meta: dict) -> list[tuple[str, str]]:
    out = []
    for d in meta.get("depends_on") or []:
        if isinstance(d, dict):
            out.append((str(d.get("id")), str(d.get("reason", ""))))
        else:
            out.append((str(d), ""))
    return out


def merge(args) -> int:
    if not args.answers.exists():
        fc.log("error", msg=f"no answers at {args.answers}; run the question-organizer agent on {BATCH} first")
        return 1
    data = json.loads(args.answers.read_text(encoding="utf-8"))
    new = data.get("suggestions") if isinstance(data, dict) else data
    if not isinstance(new, list):
        fc.log("error", msg="answers must be a list of suggestions, or {suggestions: [...]}")
        return 1
    try:
        record = saturation.load(args.saturation)
    except saturation.SaturationError as exc:
        fc.log("error", msg=str(exc))
        return 1
    if not saturation.new_questions_allowed(record["rounds"]):
        closed = [s for s in new if isinstance(s, dict) and s.get("kind") == "new-question"]
        for s in closed:
            fc.log("suggestion_refused", msg=f"new question {s.get('id_new')!r}: new questions are closed "
                   "(two rounds in a row were 80%+ covered; .claude/loop/saturation.json)")
        new = [s for s in new if s not in closed]
    vault = load_vault(args.vault)
    added, refused = suggestions.merge(vault, new, date.today())
    for r in refused:
        fc.log("suggestion_refused", msg=r)
    # A dependency suggestion that would make a loop together with the questions as they stand.
    edges = {q.id: graph.depends_on(q.meta) for q in vault.of_kind("question")}
    for s in added:
        if s["kind"] == "depends-on":
            trial_edges = {k: list(v) for k, v in edges.items()}
            trial_edges[s["question"]] = trial_edges.get(s["question"], []) + [s["on"]]
            loop = graph.find_cycle(trial_edges)
            if loop:
                s["warning"] = "makes a loop with the questions as they stand: " + " -> ".join(loop)
    for s in added:
        fc.log("suggestion_added", id=s["id"], kind=s["kind"])
    fc.log("organize_merged", added=len(added), refused=len(refused), dry=bool(args.dry))
    raised, _ = public_raised(vault, args.batches)
    counts = saturation.measure(raised, record["seen"], added)
    share = saturation.share_covered(counts)
    rounds = record["rounds"] + ([{"date": date.today().isoformat(), **counts}] if counts["raised_new"] else [])
    fc.log("organize_saturation", **counts,
           covered_pct="none" if share is None else round(100 * share),
           new_questions_allowed_next=saturation.new_questions_allowed(rounds), dry=bool(args.dry))
    if args.dry:
        print(suggestions.dump(added))
        return 0
    saturation.save(args.saturation, {"seen": record["seen"] + [saturation.key(r) for r in raised],
                                      "rounds": rounds})
    if added:
        suggestions.write_rows(args.vault, suggestions.rows(vault) + added)
        fc.log("next", msg="run make vault-build so vault/review.md lists them")
    return 0


def list_open(args) -> int:
    vault = load_vault(args.vault)
    open_rows = [s for s in suggestions.rows(vault) if s.get("decision", "open") == "open"]
    for s in open_rows:
        print(f"{s['id']}  {suggestions.describe(s)}")
    fc.log("organize_open", open=len(open_rows))
    return 0


def accept(args) -> int:
    sid, today = args.sid, date.today()

    def change(root: Path) -> None:
        suggestions.apply(root, load_vault(root), sid, today)

    try:
        problems = trial.on_copy(args.vault, change)
    except suggestions.SuggestionError as exc:
        fc.log("error", id=sid, msg=str(exc))
        return 1
    if problems:
        for p in problems:
            fc.log("vault_problem", id=sid, msg=p)
        fc.log("error", id=sid, problems=len(problems),
               msg="making it in a copy of the vault broke a rule; the real vault is unchanged. Decline it or fix the row")
        return 1
    if args.dry:
        fc.log("suggestion_tried", id=sid, msg="clean on a copy of the vault; the real vault is unchanged")
        return 0
    problems = trial.change_and_check(args.vault, change)
    fc.log("suggestion_accepted", id=sid, vault_problems=len(problems))
    return 1 if problems else 0


def decline(args) -> int:
    return _decide(args, "declined")


def decide(args) -> int:
    if not args.accepted:
        fc.log("error", msg="decide records a change made by hand; pass --accepted, or use decline")
        return 1
    return _decide(args, "accepted")


def _decide(args, decision: str) -> int:
    try:
        suggestions.decide(args.vault, load_vault(args.vault), args.sid, decision, date.today(), args.note)
    except suggestions.SuggestionError as exc:
        fc.log("error", id=args.sid, msg=str(exc))
        return 1
    fc.log(f"suggestion_{decision}", id=args.sid)
    fc.log("next", msg="run make vault-build so vault/review.md drops it")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--vault", type=Path, default=REPO / "vault")
    ap.add_argument("--saturation", type=Path, default=SATURATION)
    ap.add_argument("--batches", type=Path, default=NEW_QUESTIONS)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--out", type=Path, default=BATCH)
    p.add_argument("--answers", type=Path, default=ANSWERS)
    p.set_defaults(fn=prepare)
    sub.add_parser("baseline").set_defaults(fn=baseline)
    m = sub.add_parser("merge")
    m.add_argument("--answers", type=Path, default=ANSWERS)
    m.add_argument("--dry", action="store_true", help="print what would be added; write nothing")
    m.set_defaults(fn=merge)
    sub.add_parser("list").set_defaults(fn=list_open)
    a = sub.add_parser("accept")
    a.add_argument("sid")
    a.add_argument("--dry", action="store_true", help="only try it on a copy of the vault")
    a.set_defaults(fn=accept)
    for name, fn in (("decline", decline), ("decide", decide)):
        d = sub.add_parser(name)
        d.add_argument("sid")
        d.add_argument("--note", default="")
        if name == "decide":
            d.add_argument("--accepted", action="store_true")
        d.set_defaults(fn=fn)
    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
