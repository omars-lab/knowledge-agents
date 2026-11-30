"""Promoting a NotePlan note's private notes to the public vault (made-up notes only)."""

from pathlib import Path

import pytest

from knowledge_agents.catalog import promote
from knowledge_agents.catalog.claims import note_source_note
from knowledge_agents.catalog.vault import load_vault

pytestmark = pytest.mark.unit

NID = "n-made-up"
CLAIM = """---
id: {cid}
statement: A made-up point about a made-up thing.
source: {src}
speaker: unattributed
answers:
- question: q-made-up
  stance: agrees
new: true
heading_path:
- Made-up title
passage_hash: 0123456789abcdef
visibility: private
---

# A made-up point about a made-up thing.

The words visibility: private in the body stay as they are.
"""


def write(root: Path, rel: str, text: str) -> None:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


@pytest.fixture
def vault_dir(tmp_path: Path) -> Path:
    root = tmp_path / "vault"
    write(root, f"private/sources/notes/{NID}.md", note_source_note(NID, "Made-up title"))
    write(root, f"private/claims/{NID}-01.md", CLAIM.format(cid=f"{NID}-01", src=NID))
    write(root, f"private/claims/{NID}-02.md", CLAIM.format(cid=f"{NID}-02", src=NID))
    write(root, "private/claims/n-other-01.md", CLAIM.format(cid="n-other-01", src="n-other"))
    return root


def test_plan_lists_the_source_then_its_claims_only(vault_dir: Path) -> None:
    moves = promote.plan(load_vault(vault_dir), NID)
    assert [m.public_path for m in moves] == [
        f"sources/notes/{NID}.md", f"claims/{NID}-01.md", f"claims/{NID}-02.md"]


def test_make_public_changes_only_the_frontmatter_line(vault_dir: Path) -> None:
    move = promote.plan(load_vault(vault_dir), NID)[1]
    assert "\nvisibility: public\n---\n" in move.text
    assert "The words visibility: private in the body stay as they are." in move.text


def test_apply_moves_the_files_out_of_private(vault_dir: Path) -> None:
    promote.apply(vault_dir, promote.plan(load_vault(vault_dir), NID))
    vault = load_vault(vault_dir)
    assert all(vault.notes[i].public and not vault.notes[i].in_private_dir for i in (NID, f"{NID}-01", f"{NID}-02"))
    assert vault.notes["n-other-01"].in_private_dir
    assert not (vault_dir / f"private/claims/{NID}-01.md").exists()


def test_refuses_an_unknown_note(vault_dir: Path) -> None:
    with pytest.raises(promote.PromoteError, match="no NotePlan source note"):
        promote.plan(load_vault(vault_dir), "n-missing")


def test_refuses_a_note_with_no_claims(vault_dir: Path) -> None:
    write(vault_dir, "private/sources/notes/n-empty.md", note_source_note("n-empty", "Empty"))
    with pytest.raises(promote.PromoteError, match="no claims"):
        promote.plan(load_vault(vault_dir), "n-empty")


def test_refuses_twice(vault_dir: Path) -> None:
    promote.apply(vault_dir, promote.plan(load_vault(vault_dir), NID))
    with pytest.raises(promote.PromoteError, match="already outside private"):
        promote.plan(load_vault(vault_dir), NID)


def test_refuses_a_file_not_marked_private(vault_dir: Path) -> None:
    with pytest.raises(promote.PromoteError, match="expected private"):
        promote.make_public(CLAIM.format(cid="x", src=NID).replace("visibility: private", "visibility: public", 1), "x.md")
