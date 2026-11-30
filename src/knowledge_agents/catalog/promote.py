"""Move one NotePlan note's private notes into the public vault, after Omar has read them.

A note read from NotePlan lands in vault/private/ (its source note and its claims). Promoting it
writes the same files outside private/ with `visibility: public`, so the public pages and the
site pick them up. Nothing is promoted automatically: `plan()` says what would go public, and
`apply()` writes it only into the vault it is given. The script runs it on a copy of the vault
first and checks that copy, so a note that would break a rule never reaches the real one.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from knowledge_agents.catalog.vault import Vault, split_frontmatter


class PromoteError(Exception):
    """The note cannot be promoted as it stands; the message says why and what to do."""


@dataclass
class Move:
    private_path: str  # relative to the vault root, under private/
    public_path: str  # the same path with private/ taken off
    text: str  # the file as it will be written, visibility: public


def make_public(text: str, path: str) -> str:
    """The same file with its one `visibility: private` frontmatter line set to public."""
    meta, _ = split_frontmatter(text)
    if meta.get("visibility") != "private":
        raise PromoteError(f"{path}: visibility is '{meta.get('visibility')}', expected private")
    end = text.find("\n---\n", 4)
    front = text[: end + 1]
    lines = front.split("\n")
    hits = [i for i, line in enumerate(lines) if line == "visibility: private"]
    if len(hits) != 1:
        raise PromoteError(f"{path}: found {len(hits)} 'visibility: private' lines in the frontmatter; fix it by hand")
    lines[hits[0]] = "visibility: public"
    return "\n".join(lines) + text[end + 1 :]


def plan(vault: Vault, nid: str) -> list[Move]:
    """Every file that promoting note `nid` would write: its source note, then its claims."""
    src = vault.notes.get(nid)
    if src is None or src.kind != "note":
        raise PromoteError(f"no NotePlan source note '{nid}' in the vault; read it first with ingest_note.py --prepare and --merge")
    claims = [n for n in vault.of_kind("claim") if n.meta.get("source") == nid]
    moves = []
    for n in [src, *claims]:
        if not n.in_private_dir:
            raise PromoteError(f"{n.path} is already outside private/; '{nid}' looks promoted already")
        public_path = n.path.split("/", 1)[1]
        if (vault.root / public_path).exists():
            raise PromoteError(f"{public_path} already exists; remove it or pick another note")
        moves.append(Move(n.path, public_path, make_public(n.text, n.path)))
    if len(moves) == 1:
        raise PromoteError(f"'{nid}' has no claims; there is nothing to make public")
    return moves


def apply(root: Path, moves: list[Move]) -> None:
    """Write each file outside private/ and remove its private copy."""
    for m in moves:
        out = root / m.public_path
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(m.text, encoding="utf-8")
        (root / m.private_path).unlink()
