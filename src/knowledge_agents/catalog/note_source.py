"""Read a NotePlan note as a catalog source, only from folders Omar has approved.

NotePlan holds private and work notes, and the vault is public. So a note is read only when it
sits inside a folder on the approved list (`config/noteplan_sources.yaml`, folders relative to
NotePlan's `Notes` folder). Everything else is refused with the reason, never skipped quietly:
an empty list, a missing list, a path outside the list, a path that climbs out with `..` or a
symlink, and the files `should_skip_file` already keeps out (caches, backups, databases).

A note is cut into sections by its headings. Each section keeps its heading path, the claim's
position in a note (a video claim has times instead).

Pure functions apart from reading the list and the note; the skill's scripts do the rest.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

from knowledge_agents.notes.filter import should_skip_file

NOTE_SUFFIXES = {".md", ".txt"}
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
SLUG_RE = re.compile(r"[^a-z0-9]+")


class NoteSourceError(Exception):
    """A note that may not be read, or a list that can't be used. The message names the fix."""


def load_allowed(config: Path) -> list[str]:
    """The approved folders. An empty list is valid and allows nothing."""
    if not config.exists():
        raise NoteSourceError(f"{config} is missing; create it with 'folders: []' and add approved folders")
    try:
        data = yaml.safe_load(config.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as exc:
        raise NoteSourceError(f"{config} is not valid YAML: {exc}") from exc
    folders = data.get("folders") if isinstance(data, dict) else None
    if not isinstance(folders, list) or not all(isinstance(f, str) and f.strip() for f in folders):
        raise NoteSourceError(f"{config} must hold 'folders:' as a list of folder names under NotePlan's Notes folder")
    out = []
    for f in folders:
        parts = Path(f.strip().strip("/")).parts
        if not parts or ".." in parts or Path(f).is_absolute():
            raise NoteSourceError(f"approved folder '{f}' must be a plain path under Notes, with no '..' and no leading '/'")
        out.append("/".join(parts))
    return out


def check_allowed(note: Path, notes_root: Path, folders: list[str]) -> str:
    """The note's path relative to notes_root, if it may be read; else NoteSourceError.

    Both paths are resolved first, so '..' and symlinks can't lead out of an approved folder,
    and folders are compared by whole path parts, so 'AI' does not admit 'AI-work'."""
    if not folders:
        raise NoteSourceError("no folders are approved yet; add one to config/noteplan_sources.yaml (Omar's call)")
    root = notes_root.resolve()
    real = note.resolve()
    try:
        rel = real.relative_to(root)
    except ValueError:
        raise NoteSourceError(f"the note is not under NotePlan's Notes folder ({root})") from None
    if should_skip_file(rel):
        raise NoteSourceError("the file is a cache, backup, database or hidden file, never a source")
    if real.suffix.lower() not in NOTE_SUFFIXES:
        raise NoteSourceError(f"only {sorted(NOTE_SUFFIXES)} notes are read; this is '{real.suffix}'")
    for f in folders:
        fparts = tuple(f.split("/"))
        if rel.parts[: len(fparts)] == fparts and len(rel.parts) > len(fparts):
            return rel.as_posix()
    raise NoteSourceError("the note is not inside an approved folder; only Omar adds folders to config/noteplan_sources.yaml")


def note_id(rel: str) -> str:
    """The catalog id for a note: 'n-' and its file name made into a slug."""
    slug = SLUG_RE.sub("-", Path(rel).stem.lower()).strip("-")
    if not slug:
        raise NoteSourceError("the note's file name has no letters or digits to make an id from; rename it")
    return f"n-{slug}"


@dataclass
class Section:
    n: int
    heading_path: list[str]
    text: str


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5 :]
    return text


def title_of(text: str, fallback: str) -> str:
    for line in strip_frontmatter(text).splitlines():
        m = HEADING_RE.match(line)
        if m and len(m.group(1)) == 1 and m.group(2):
            return m.group(2)
        if line.strip():
            break
    return fallback


def sections(text: str, title: str) -> list[Section]:
    """Cut a note into sections at its headings. A '#' inside a code block is not a heading.
    Text before the first heading belongs to the title, so every section has a heading path.
    The note's own top heading (its title) is the root of every path, not a section of its own."""
    path: list[tuple[int, str]] = []
    out: list[Section] = []
    lines: list[str] = []
    fenced = False

    def flush() -> None:
        body = "\n".join(lines).strip()
        if body:
            hp = [h for _, h in path] or [title]
            if hp[0] != title:
                hp = [title, *hp]
            out.append(Section(n=len(out) + 1, heading_path=hp, text=body))
        lines.clear()

    for line in strip_frontmatter(text).splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
            lines.append(line)
            continue
        m = None if fenced else HEADING_RE.match(line)
        if m and m.group(2):
            flush()
            level = len(m.group(1))
            while path and path[-1][0] >= level:
                path.pop()
            path.append((level, m.group(2)))
            continue
        lines.append(line)
    flush()
    return out
