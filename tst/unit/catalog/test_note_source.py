"""Tests for reading NotePlan notes only from approved folders, and cutting them by heading (made-up notes)."""

from pathlib import Path

import pytest

from knowledge_agents.catalog.note_source import (
    NoteSourceError,
    check_allowed,
    load_allowed,
    note_id,
    sections,
    title_of,
)

pytestmark = pytest.mark.unit


@pytest.fixture
def notes(tmp_path: Path) -> Path:
    root = tmp_path / "Notes"
    for rel in ("Reading/AI/a.md", "Reading/AI-work/b.md", "Other/c.md", "Reading/AI/Caches/d.md", "Reading/AI/e.png"):
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("# T\n\nsome text\n")
    return root


def config(tmp_path: Path, text: str) -> Path:
    p = tmp_path / "sources.yaml"
    p.write_text(text)
    return p


def test_an_empty_list_is_valid_and_allows_nothing(tmp_path, notes):
    folders = load_allowed(config(tmp_path, "folders: []\n"))
    assert folders == []
    with pytest.raises(NoteSourceError, match="no folders are approved"):
        check_allowed(notes / "Reading/AI/a.md", notes, folders)


@pytest.mark.parametrize("text,why", [
    ("folders: AI\n", "list of folder names"),
    ("nothing: []\n", "list of folder names"),
    ("folders: [../up]\n", "no '..'"),
    ("folders: [/abs]\n", "no '..'"),
    ("folders: [\n", "not valid YAML"),
])
def test_a_bad_list_is_refused_with_the_fix(tmp_path, text, why):
    with pytest.raises(NoteSourceError, match=why):
        load_allowed(config(tmp_path, text))


def test_a_missing_list_is_refused(tmp_path):
    with pytest.raises(NoteSourceError, match="is missing"):
        load_allowed(tmp_path / "nope.yaml")


def test_a_note_inside_an_approved_folder_is_read(notes):
    assert check_allowed(notes / "Reading/AI/a.md", notes, ["Reading/AI"]) == "Reading/AI/a.md"


@pytest.mark.parametrize("rel,why", [
    ("Reading/AI-work/b.md", "not inside an approved folder"),  # shares a prefix, not a folder
    ("Other/c.md", "not inside an approved folder"),
    ("Reading/AI/../../Other/c.md", "not inside an approved folder"),
    ("Reading/AI/Caches/d.md", "cache, backup"),
    ("Reading/AI/e.png", "notes are read"),
])
def test_a_note_outside_the_list_is_refused(notes, rel, why):
    with pytest.raises(NoteSourceError, match=why):
        check_allowed(notes / rel, notes, ["Reading/AI"])


def test_a_symlink_out_of_an_approved_folder_is_refused(notes):
    link = notes / "Reading/AI/link.md"
    link.symlink_to(notes / "Other/c.md")
    with pytest.raises(NoteSourceError, match="not inside an approved folder"):
        check_allowed(link, notes, ["Reading/AI"])


def test_a_note_outside_notes_is_refused(tmp_path, notes):
    outside = tmp_path / "x.md"
    outside.write_text("x")
    with pytest.raises(NoteSourceError, match="not under NotePlan's Notes folder"):
        check_allowed(outside, notes, ["Reading/AI"])


def test_the_folder_itself_is_not_a_note(notes):
    with pytest.raises(NoteSourceError):
        check_allowed(notes / "Reading/AI", notes, ["Reading/AI"])


def test_note_id_is_a_slug_of_the_file_name():
    assert note_id("Reading/AI/Evals & Benchmarks 2026.md") == "n-evals-benchmarks-2026"
    with pytest.raises(NoteSourceError):
        note_id("Reading/AI/!!!.md")


NOTE = """---
title: ignored
---
# Model notes

An opening line.

## Evals

Benchmarks saturate.

```python
# not a heading
x = 1
```

### Benchmarks

Scores above ninety stop telling models apart.

## Empty

## Cost

Cheaper tokens, bigger bills.
"""


def test_sections_follow_the_heading_path_and_skip_code():
    got = sections(NOTE, title_of(NOTE, "fallback"))
    assert [s.heading_path for s in got] == [
        ["Model notes"],
        ["Model notes", "Evals"],
        ["Model notes", "Evals", "Benchmarks"],
        ["Model notes", "Cost"],
    ]
    assert "# not a heading" in got[1].text
    assert [s.n for s in got] == [1, 2, 3, 4]


def test_text_before_any_heading_belongs_to_the_title():
    got = sections("first words\n\n## Later\n\nmore\n", "Untitled note")
    assert [s.heading_path for s in got] == [["Untitled note"], ["Untitled note", "Later"]]


def test_title_falls_back_when_the_note_starts_with_text():
    assert title_of("plain text first\n# Not the title\n", "file name") == "file name"
