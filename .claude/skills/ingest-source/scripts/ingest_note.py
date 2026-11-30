"""Read one NotePlan note into the private part of the catalog, from an approved folder only.

    python .claude/skills/ingest-source/scripts/ingest_note.py --prepare <note path>
    python .claude/skills/ingest-source/scripts/ingest_note.py --merge <note id> [--dry-run]

--prepare refuses any note outside the folders in config/noteplan_sources.yaml (empty at first,
so every note is refused until Omar adds a folder). It cuts the note into sections by heading,
embeds each section and every public question with the local embedding model, and writes
BATCHES/<note id>.json, the same shape the claim reader reads for a video, with `kind: note` and
a heading path in place of times. The note's text stays in that cache, outside git.

--merge checks the claim reader's answers (knowledge_agents.catalog.claims) and writes
vault/private/sources/notes/<id>.md and vault/private/claims/<id>-NN.md, all private, replacing
that note's earlier claims. vault/private/ is git-ignored, and the public pages are built from
public notes only, so a merge must leave every public file as it was; it checks that and stops
with ev=error if one changed. Proposed new questions go to BATCHES/<id>.new-questions.json
marked private, never to research-fetch. Nothing leaves vault/private/ except through
promote_note.py, after Omar has read the note.

--vault, --notes-root and --config are parameters so the whole path can be tried on a made-up
NotePlan folder and a temporary vault. Logs go to stderr and build/logs/ingest.log as ev= lines,
with the note's id only, never its title or path.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import fetch_captions as fc  # noqa: E402  (same folder; it also puts src/ on the path)
import prepare_batch as pb  # noqa: E402

from knowledge_agents.catalog import claims as cl  # noqa: E402
from knowledge_agents.catalog import generate  # noqa: E402
from knowledge_agents.catalog.check import check_vault  # noqa: E402
from knowledge_agents.catalog.match import TOP_K, closest  # noqa: E402
from knowledge_agents.catalog.note_source import (  # noqa: E402
    NoteSourceError,
    check_allowed,
    load_allowed,
    note_id,
    sections,
    title_of,
)
from knowledge_agents.catalog.vault import load_vault  # noqa: E402
from knowledge_agents.notes.parser import read_noteplan_file  # noqa: E402

NOTEPLAN_DIR = Path(os.environ.get("NOTEPLAN_DIR", Path.home() / "Library" / "Containers" / "co.noteplan.NotePlan3"
                                   / "Data" / "Library" / "Application Support" / "co.noteplan.NotePlan3"))


def parse(argv: list[str]) -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", metavar="NOTE_PATH", type=Path)
    mode.add_argument("--merge", metavar="NOTE_ID")
    ap.add_argument("--dry-run", action="store_true", help="with --merge: report only, write nothing")
    ap.add_argument("--vault", type=Path, default=fc.REPO / "vault")
    ap.add_argument("--notes-root", type=Path, default=NOTEPLAN_DIR / "Notes")
    ap.add_argument("--config", type=Path, default=fc.REPO / "config" / "noteplan_sources.yaml")
    return ap.parse_args(argv)


def public_files(vault: Path) -> dict[str, str]:
    """Hash of every file outside private/, to prove a private merge left them alone."""
    return {p.relative_to(vault).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(vault.rglob("*")) if p.is_file() and p.relative_to(vault).parts[0] != "private"}


def prepare(args: argparse.Namespace) -> bool:
    try:
        rel = check_allowed(args.prepare, args.notes_root, load_allowed(args.config))
        nid = note_id(rel)
        text = read_noteplan_file(args.prepare.resolve())
        title = title_of(text, Path(rel).stem)
        cut = sections(text, title)
        if not cut:
            raise NoteSourceError("the note has no text under any heading; nothing to read")
        vault = load_vault(args.vault)
        qvecs = pb.cached_vectors({n.id: str(n.meta["question"]) for n in vault.of_kind("question", public_only=True)},
                                  "questions")
        public_claims = [n for n in vault.of_kind("claim", public_only=True) if n.meta.get("new") is True
                         and n.meta.get("source") != nid]
        cvecs = pb.cached_vectors({n.id: str(n.meta["statement"]) for n in public_claims}, "claims")
        vecs = pb.embed([s.text for s in cut])
    except (NoteSourceError, fc.FetchError, OSError, UnicodeDecodeError, ValueError) as exc:
        fc.log("error", target="note", msg=str(exc))
        return False
    rows = [{
        "n": s.n,
        "heading_path": s.heading_path,
        "text": s.text,
        "candidates": [c.__dict__ for c in closest(vec, qvecs, TOP_K)],
        "similar_claims": [{"id": c.id, "statement": c.question, "score": c.score}
                           for c in closest(vec, cvecs, TOP_K)] if cvecs else [],
    } for s, vec in zip(cut, vecs)]
    pb.BATCHES.mkdir(parents=True, exist_ok=True)
    out = pb.BATCHES / f"{nid}.json"
    out.write_text(json.dumps({"note": nid, "kind": "note", "title": title, "embed_model": pb.EMBED_MODEL,
                               "answers_file": str(pb.BATCHES / f"{nid}.answers.json"),
                               "passages": rows}, indent=1))
    best = sorted(r["candidates"][0]["score"] for r in rows) if rows and rows[0]["candidates"] else [0]
    fc.log("note_batch", note=nid, sections=len(rows), path=out, best_score_min=best[0], best_score_max=best[-1])
    return True


def merge(args: argparse.Namespace) -> bool:
    nid = args.merge
    vault_dir = args.vault
    try:
        batch_path, answers_path = pb.BATCHES / f"{nid}.json", pb.BATCHES / f"{nid}.answers.json"
        for p, fix in ((batch_path, "run ingest_note.py --prepare <note path>"),
                       (answers_path, "run the claim-reader agent on the batch file")):
            if not p.exists():
                raise fc.FetchError(f"{p} is missing; {fix}")
        batch, answers = json.loads(batch_path.read_text()), json.loads(answers_path.read_text())
        if not cl.is_note_batch(batch) or batch.get("note") != nid:
            raise fc.FetchError(f"{batch_path} is not the note batch for {nid}; re-run --prepare")
        vault = load_vault(vault_dir)
        got = cl.check(batch, answers, {n.id for n in vault.of_kind("question", public_only=True)})
    except (fc.FetchError, json.JSONDecodeError, KeyError, ValueError) as exc:
        fc.log("error", target=nid, msg=str(exc))
        return False
    for i, why in got.refused:
        fc.log("claim_refused", note=nid, claim=i, msg=why)

    private = vault_dir / "private"
    old = sorted((private / "claims").glob(f"{nid}-*.md"))
    notes = cl.note_claim_notes(nid, batch, got.claims)
    passages = {p["n"]: p for p in batch["passages"]}
    earlier = [n.meta for n in vault.of_kind("claim") if n.meta.get("source") == nid]
    repeats = [c for c in got.claims if c.get("same_as")]
    again = [c for c in got.claims if not c.get("same_as")
             and cl.seen_before_in_note(c, passages[c["passage"]]["heading_path"], earlier)]
    for c in repeats:
        fc.log("repeat", note=nid, passage=c["passage"], same_as=c["same_as"])
    fc.log("merge", note=nid, claims=len(notes), new_claims=len(notes) - len(repeats) - len(again),
           already_had=len(again), repeats=len(repeats), refused=len(got.refused), replaced=len(old),
           new_questions=len(got.new_questions), dry_run=args.dry_run)
    if args.dry_run:
        return True

    before = public_files(vault_dir)
    for p in old:
        p.unlink()
    (private / "claims").mkdir(parents=True, exist_ok=True)
    (private / "sources" / "notes").mkdir(parents=True, exist_ok=True)
    (private / "sources" / "notes" / f"{nid}.md").write_text(cl.note_source_note(nid, batch["title"]), encoding="utf-8")
    for cid, text in notes.items():
        (private / "claims" / f"{cid}.md").write_text(text, encoding="utf-8")
    proposed = [{**q, "private": True} for q in got.new_questions]
    (pb.BATCHES / f"{nid}.new-questions.json").write_text(json.dumps(proposed, indent=1))
    fc.log("new_questions_kept_private", note=nid, count=len(proposed))

    generate.write(load_vault(vault_dir))
    changed = sorted(k for k, v in public_files(vault_dir).items() if before.get(k) != v)
    changed += sorted(set(before) - set(public_files(vault_dir)))
    if changed:
        fc.log("error", note=nid, public_changed=len(changed), first=changed[0],
               msg="a private merge changed a public file; a public note may lean on a private one. Revert it with git and run make vault-check")
        return False
    report = check_vault(load_vault(vault_dir))
    for p in report.problems:
        fc.log("vault_problem", msg=str(p))
    fc.log("merged", note=nid, claims=len(notes), public_changed=0, vault_problems=len(report.problems))
    return not report.problems


def main() -> int:
    args = parse(sys.argv[1:])
    ok = prepare(args) if args.prepare else merge(args)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
