"""Strings that must never reach anything a reader sees (the site, the cards), and a scan for them."""

from __future__ import annotations

from knowledge_agents.catalog.patterns import HOME_RE, NOTEPLAN_PATH_RE, bad_emails
from knowledge_agents.catalog.vault import Vault

MIN_MARKER = 12  # shorter titles would match ordinary words


def private_markers(vault: Vault) -> dict[str, str]:
    """Each private note's id and title (question, statement, name), mapped to its path."""
    markers: dict[str, str] = {}
    for note in vault.notes.values():
        if note.public:
            continue
        markers[note.id] = note.path
        for key in ("question", "title", "statement", "name"):
            value = str(note.meta.get(key, "")).strip()
            if len(value) >= MIN_MARKER:
                markers[value] = note.path
    return markers


def scan_text(text: str, markers: dict[str, str]) -> list[str]:
    """What in `text` is private: a private note's id or title, a home path, a personal email, a
    NotePlan path. Empty when clean."""
    hits = [f"'{m}' from {src}" for m, src in markers.items() if m in text]
    if HOME_RE.search(text):
        hits.append("a home-folder path")
    hits += [f"the email {e}" for e in bad_emails(text)]
    if NOTEPLAN_PATH_RE.search(text):
        hits.append("a NotePlan path")
    return hits
