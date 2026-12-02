"""Tests for the local yes/no page (made-up vault)."""

import importlib.util
from datetime import date
from pathlib import Path

import pytest

from knowledge_agents.catalog import generate, review_page, suggestions
from knowledge_agents.catalog.vault import load_vault

pytestmark = pytest.mark.unit

TODAY = date(2026, 1, 2)


def q(qid: str, text: str, state: str = "accepted") -> str:
    return (f"---\nid: {qid}\nquestion: {text}\ntheme: t-one\nstatus: open\nstate: {state}\n"
            f"weight: 0\ndepends_on: []\nvisibility: public\n---\n\nA made-up blurb.\n")


FILES = {
    "themes/t-one.md": "---\nid: t-one\ntitle: Theme one\nvisibility: public\n---\n\nMade up.\n",
    "themes/t-two.md": "---\nid: t-two\ntitle: Theme two\nvisibility: public\n---\n\nMade up.\n",
    "questions/q-base.md": q("q-base", "What is a widget?"),
    "questions/q-side.md": q("q-side", "Who sells widgets?"),
    "questions/q-new.md": q("q-new", "Do widgets <break>?", state="proposed"),
    "index.md": "# Key questions\n",
    "review.md": "# Waiting for review\n",
}


@pytest.fixture
def root(tmp_path: Path) -> Path:
    r = tmp_path / "vault"
    for rel, text in FILES.items():
        p = r / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    rows = [{"id": "s-001", "kind": "depends-on", "decision": "open", "question": "q-side", "on": "q-base",
             "reason": "you need the term first"},
            {"id": "s-002", "kind": "theme", "decision": "declined", "question": "q-side", "theme": "t-two",
             "reason": "made up"}]
    suggestions.write_rows(r, rows)
    generate.write(load_vault(r))
    return r


def test_open_suggestions_and_proposed_questions_are_listed(root):
    items = review_page.items(load_vault(root))
    assert [i["id"] for i in items] == ["suggestion-s-001", "question-q-new"]
    assert items[0]["what"] == "Answer “What is a widget?” before “Who sells widgets?”."


def test_the_why_line_is_written_text_never_the_generated_links(root):
    block = f"{generate.START}\n## Mentioned in\n\n- [[q-base]] (question, as \"gizmo\")\n{generate.END}"
    concept = ("---\nid: c-gizmo\nname: gizmo\ntype: method\naliases: []\ndefinition: A made-up part of a widget.\n"
               f"state: proposed\nvisibility: public\n---\n\n# gizmo\n\n{block}\n")
    (root / "concepts").mkdir()
    (root / "concepts/c-gizmo.md").write_text(concept, encoding="utf-8")
    question = (root / "questions/q-new.md").read_text(encoding="utf-8").replace(
        "A made-up blurb.", f"{block}\n\nA made-up blurb.")
    (root / "questions/q-new.md").write_text(question, encoding="utf-8")
    why = {i["ref"]: i["why"] for i in review_page.items(load_vault(root))}
    assert why["c-gizmo"] == "A made-up part of a widget."
    assert why["q-new"] == "A made-up blurb."


def test_each_card_has_its_comment_id_and_both_buttons(root):
    page = review_page.page_html(load_vault(root))
    assert 'data-comment-id="suggestion-s-001"' in page
    assert page.count('data-answer="yes"') == 2 and page.count('data-answer="no"') == 2
    assert "Do widgets &lt;break&gt;?" in page  # text is escaped
    assert "s-002" not in page  # a decided suggestion is gone


def test_nothing_waiting_says_so(root):
    suggestions.decide(root, load_vault(root), "s-001", "declined", TODAY)
    (root / "questions/q-new.md").write_text(q("q-new", "Do widgets break?"), encoding="utf-8")
    assert "Nothing is waiting for you." in review_page.page_html(load_vault(root))


SITE = Path(__file__).resolve().parents[3] / ".claude" / "skills" / "publish-hub" / "scripts" / "site.py"


_spec = importlib.util.spec_from_file_location("site_script", SITE)
site = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(site)


def test_only_the_local_build_adds_the_page(root, tmp_path):
    local, published = tmp_path / "local", tmp_path / "published"
    local.mkdir(), published.mkdir()
    assert site.add_local_pages(load_vault(root), local, None)
    assert (local / review_page.PAGE).exists()
    assert not site.add_local_pages(load_vault(root), published, site.PAGES_BASE_URL)
    assert list(published.iterdir()) == []
