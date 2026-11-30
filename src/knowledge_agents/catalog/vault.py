"""Read the vault: one `Note` per markdown file, its kind taken from the folder it sits in."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

# Folder (relative to the vault root, or to vault/private/) -> kind of note.
KIND_DIRS = {
    "questions": "question",
    "claims": "claim",
    "sources/videos": "video",
    "sources/notes": "note",
    "speakers": "speaker",
    "themes": "theme",
    "concepts": "concept",
}
PRIVATE_DIR = "private"
# Written by the research-questions skill, one file per public question: <question id>.yaml.
RESEARCH_DIR = "research"
# Written by the organize-questions skill: suggestions waiting for Omar's yes or no.
SUGGESTIONS_FILE = "suggestions.yaml"
# Files at the vault root that are pages, not catalog notes.
ROOT_PAGES = {"index.md", "README.md", "review.md", "glossary.md"}


class VaultError(Exception):
    """A note that cannot be read at all (no frontmatter, bad YAML)."""


@dataclass
class Note:
    id: str
    kind: str
    path: str  # relative to the vault root
    meta: dict[str, Any]
    body: str
    text: str  # the whole file, as on disk

    @property
    def in_private_dir(self) -> bool:
        return self.path.split("/", 1)[0] == PRIVATE_DIR

    @property
    def visibility(self) -> str:
        return str(self.meta.get("visibility", ""))

    @property
    def public(self) -> bool:
        return self.visibility == "public"


@dataclass
class Vault:
    root: Path
    notes: dict[str, Note] = field(default_factory=dict)  # id -> note
    pages: dict[str, str] = field(default_factory=dict)  # root page path -> text
    duplicates: list[tuple[str, str, str]] = field(default_factory=list)  # (id, first, second)
    unread: list[tuple[str, str]] = field(default_factory=list)  # (path, why)
    research: dict[str, dict[str, Any]] = field(default_factory=dict)  # question id -> research file
    research_text: dict[str, str] = field(default_factory=dict)  # question id -> the file as on disk
    suggestions: dict[str, Any] | None = None  # suggestions.yaml, or None when there is none
    suggestions_text: str = ""

    def of_kind(self, kind: str, public_only: bool = False) -> list[Note]:
        notes = [n for n in self.notes.values() if n.kind == kind]
        if public_only:
            notes = [n for n in notes if n.public]
        return sorted(notes, key=lambda n: n.id)


def split_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Return (frontmatter, body). Raises VaultError if the file has no YAML block."""
    if not text.startswith("---\n"):
        raise VaultError("no frontmatter: the file must start with a '---' line")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise VaultError("frontmatter is not closed: add a '---' line after it")
    try:
        meta = yaml.safe_load(text[4:end]) or {}
    except yaml.YAMLError as exc:
        raise VaultError(f"frontmatter is not valid YAML: {exc}") from exc
    if not isinstance(meta, dict):
        raise VaultError("frontmatter must be a mapping of field: value")
    return meta, text[end + 5 :]


def kind_for(rel: str) -> str | None:
    parts = rel.split("/")
    if parts[0] == PRIVATE_DIR:
        parts = parts[1:]
    folder = "/".join(parts[:-1])
    return KIND_DIRS.get(folder)


def load_vault(root: Path) -> Vault:
    """Read every markdown note under root (skipping .obsidian). Never raises for one bad file;
    files that can't be read are listed in `unread` so the checker reports each one."""
    vault = Vault(root=root)
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        if rel.startswith(".obsidian/"):
            continue
        text = path.read_text(encoding="utf-8")
        if rel in ROOT_PAGES:
            vault.pages[rel] = text
            continue
        kind = kind_for(rel)
        if kind is None:
            vault.unread.append((rel, f"not in a known folder; put it under one of {sorted(KIND_DIRS)}"))
            continue
        try:
            meta, body = split_frontmatter(text)
        except VaultError as exc:
            vault.unread.append((rel, str(exc)))
            continue
        note = Note(id=path.stem, kind=kind, path=rel, meta=meta, body=body, text=text)
        if note.id in vault.notes:
            vault.duplicates.append((note.id, vault.notes[note.id].path, rel))
            continue
        vault.notes[note.id] = note
    for path in sorted((root / RESEARCH_DIR).glob("*")):
        rel = path.relative_to(root).as_posix()
        if path.suffix != ".yaml":
            vault.unread.append((rel, "only <question id>.yaml files belong in research/"))
            continue
        text = path.read_text(encoding="utf-8")
        try:
            data = yaml.safe_load(text)
        except yaml.YAMLError as exc:
            vault.unread.append((rel, f"not valid YAML: {exc}"))
            continue
        if not isinstance(data, dict):
            vault.unread.append((rel, "must be a mapping of field: value"))
            continue
        vault.research[path.stem] = data
        vault.research_text[path.stem] = text
    sugg = root / SUGGESTIONS_FILE
    if sugg.exists():
        text = sugg.read_text(encoding="utf-8")
        try:
            data = yaml.safe_load(text) or {}
        except yaml.YAMLError as exc:
            vault.unread.append((SUGGESTIONS_FILE, f"not valid YAML: {exc}"))
        else:
            if isinstance(data, dict):
                vault.suggestions, vault.suggestions_text = data, text
            else:
                vault.unread.append((SUGGESTIONS_FILE, "must be a mapping with a suggestions: list"))
    return vault
