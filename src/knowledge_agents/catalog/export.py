"""The one file the social presence hub reads: public questions in rank order, the claims that
answer them with their links, and the card pictures for each claim. Worked out from public notes
only, every time; never committed. The shape is documented in docs/CATALOG.md ("Export file").
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from knowledge_agents.catalog import concepts
from knowledge_agents.catalog.derive import claim_answers, derive
from knowledge_agents.catalog.leaks import private_markers, scan_text
from knowledge_agents.catalog.vault import Note, Vault

# Bump when a field is renamed or removed, so the reader can refuse a shape it does not know.
FORMAT = 1


class ExportError(Exception):
    """The export would carry private text; the message names it and the fix."""


def _public(vault: Vault, nid: Any) -> Note | None:
    note = vault.notes.get(str(nid)) if nid else None
    return note if note is not None and note.public and not note.in_private_dir else None


def _depends_on(meta: dict, public_ids: set[str]) -> list[dict[str, str]]:
    out = []
    for item in meta.get("depends_on") or []:
        if isinstance(item, dict) and str(item.get("id", "")) in public_ids:
            out.append({"id": str(item["id"]), "reason": str(item.get("reason", ""))})
    return out


def _card_files(manifest: dict | None, cards_dir: str) -> dict[str, dict[str, Any]]:
    """claim id -> {"files": {size: path relative to the repo}, "alt": text}, from build/cards/manifest.json."""
    out: dict[str, dict[str, Any]] = {}
    for row in (manifest or {}).get("cards", []):
        files = {size: f"{cards_dir}/{row['id']}/{name}" for size, name in row.get("files", {}).items()}
        out[row["id"]] = {"files": files, "alt": str(row.get("alt", ""))}
    return out


def build_export(vault: Vault, manifest: dict | None = None, cards_dir: str = "build/cards") -> dict:
    """The export as a dict. Raises ExportError when any of it is private text."""
    d = derive(vault)
    questions = {q.id: q for q in vault.of_kind("question", public_only=True) if not q.in_private_dir}
    themes = {t.id: t for t in vault.of_kind("theme", public_only=True) if not t.in_private_dir}
    cards = _card_files(manifest, cards_dir)

    q_rows = []
    for qid, q in questions.items():
        rank = d.ranks[qid]
        by_stance: dict[str, list[str]] = {}
        for a in d.answers.get(qid, []):
            if vault.notes[a.claim_id].in_private_dir:
                continue
            by_stance.setdefault(a.stance, []).append(a.claim_id)
        theme = str(q.meta.get("theme", ""))
        q_rows.append({
            "id": qid,
            "question": str(q.meta.get("question", "")),
            "theme": theme if theme in themes else "",
            "status": str(q.meta.get("status", "")),
            "state": str(q.meta.get("state", "")),
            "rank": {"score": round(rank.score, 2), "reasons": list(rank.reasons)},
            "depends_on": _depends_on(q.meta, set(questions)),
            "dependents": sorted(d.dependents.get(qid, [])),
            "answers": {s: sorted(ids) for s, ids in sorted(by_stance.items())},
        })
    # Sort on the unrounded score, as index.md does; the rounded one is only for reading.
    q_rows.sort(key=lambda r: (-d.ranks[r["id"]].score, r["id"]))

    c_rows = []
    for claim in vault.of_kind("claim", public_only=True):
        if claim.in_private_dir:
            continue
        answers = [{"question": q, "stance": s} for q, s in claim_answers(claim.meta) if q in questions]
        if not answers:
            continue
        speaker = _public(vault, claim.meta.get("speaker"))
        source = _public(vault, claim.meta.get("source"))
        same_as = _public(vault, claim.meta.get("same_as"))
        c_rows.append({
            "id": claim.id,
            "statement": str(claim.meta.get("statement", "")).strip(),
            "answers": answers,
            "speaker": {"id": speaker.id, "name": str(speaker.meta.get("name", ""))} if speaker else None,
            "source": ({"id": source.id, "kind": source.kind, "title": str(source.meta.get("title", "")),
                        "channel": str(source.meta.get("channel", "")), "url": str(source.meta.get("url", ""))}
                       if source else None),
            "start_seconds": claim.meta.get("start_seconds"),
            "end_seconds": claim.meta.get("end_seconds"),
            "link": str(claim.meta.get("link", "")),
            "same_as": same_as.id if same_as else None,
            "cards": cards.get(claim.id, {}).get("files", {}),
            "card_alt": cards.get(claim.id, {}).get("alt", ""),
        })

    return {
        "format": FORMAT,
        "themes": [{"id": t.id, "title": str(t.meta.get("title", ""))} for t in themes.values()],
        "questions": q_rows,
        "claims": c_rows,
        "concepts": _concept_rows(vault, set(questions), {c["id"] for c in c_rows}),
    }


def _concept_rows(vault: Vault, question_ids: set[str], claim_ids: set[str]) -> list[dict[str, Any]]:
    """The glossary: public accepted concepts, each with every name it goes by (hidden ones too,
    since search matches on them) and the public questions and claims its names are found in."""
    accepted = [c for c in vault.of_kind("concept", public_only=True)
                if not c.in_private_dir and c.meta.get("state") == "accepted"]
    notes = [n for n in vault.notes.values() if n.public and not n.in_private_dir and n.kind != "concept"]
    found = concepts.mentions(notes, accepted)
    rows = []
    for c in sorted(accepted, key=lambda c: c.id):
        marked = [nid for nid, hits in found.items() if c.id in hits]
        rows.append({
            "id": c.id,
            "name": str(c.meta.get("name", "")),
            "type": str(c.meta.get("type", "")),
            "definition": str(c.meta.get("definition", "")).strip(),
            "names": [text for text, _ in concepts.labels(c.meta)],
            "broader": [b for b in concepts.ids(c.meta, "broader") if b in {a.id for a in accepted}],
            "questions": sorted(n for n in marked if n in question_ids),
            "claims": sorted(n for n in marked if n in claim_ids),
        })
    return rows


def check_export(vault: Vault, text: str) -> None:
    hits = scan_text(text, private_markers(vault))
    if hits:
        raise ExportError(f"the export holds private text: {'; '.join(hits)}. Fix: the note it comes from, "
                          "or what export.py copies from it")


def load_manifest(path: Path) -> dict | None:
    """The cards manifest, or None when `make cards` has not run (the export then has no card paths)."""
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def write_export(vault: Vault, out: Path, manifest: dict | None, cards_dir: str = "build/cards") -> dict:
    """Write the export to `out`, after the private-text scan. Nothing is written when it fails."""
    data = build_export(vault, manifest, cards_dir)
    text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    check_export(vault, text)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return data
