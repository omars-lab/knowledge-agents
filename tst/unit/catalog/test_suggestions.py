"""Suggestions for organising the questions: checking, merging, applying (made-up data only)."""

from datetime import date
from pathlib import Path

import pytest
import yaml

from knowledge_agents.catalog import generate, suggestions, trial
from knowledge_agents.catalog.check import check_vault
from knowledge_agents.catalog.vault import load_vault, split_frontmatter

pytestmark = pytest.mark.unit

TODAY = date(2026, 1, 2)


def q(qid: str, text: str, theme: str = "t-one", deps: str = "depends_on: []") -> str:
    return (f"---\nid: {qid}\nquestion: {text}\ntheme: {theme}\nstatus: open\nstate: proposed\n"
            f"weight: 0\n{deps}\nvisibility: public\n---\n\nA made-up blurb.\n")


FILES = {
    "themes/t-one.md": "---\nid: t-one\ntitle: Theme one\nvisibility: public\n---\n\nMade up.\n",
    "themes/t-two.md": "---\nid: t-two\ntitle: Theme two\nvisibility: public\n---\n\nMade up.\n",
    "questions/q-base.md": q("q-base", "What is a widget?"),
    "questions/q-top.md": q("q-top", "Are widgets worth it?",
                            deps="depends_on:\n  - {id: q-base, reason: the term comes first}"),
    "questions/q-side.md": q("q-side", "Who sells widgets?"),
    "sources/videos/v-made.md": ("---\nid: v-made\ntitle: A made-up talk\nchannel: Example\n"
                                 "url: https://www.youtube.com/watch?v=AAAAAAAAAAA\npublished: 2026-01-01\n"
                                 "speakers: []\nvisibility: public\n---\n"),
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
    generate.write(load_vault(r))
    return r


def dep(question: str, on: str, reason: str = "made-up reason") -> dict:
    return {"kind": "depends-on", "question": question, "on": on, "reason": reason}


NEW_Q = {"kind": "new-question", "text": "Do widgets break?", "id_new": "q-widgets-break",
         "theme": "t-two", "why": "a source asked it", "blurb": "Whether widgets break.",
         "search_terms": ["widgets break"], "asked_by": [{"source": "v-made", "at": 42}]}


def merged(root: Path, new: list[dict]) -> tuple[list[dict], list[str]]:
    added, refused = suggestions.merge(load_vault(root), new, TODAY)
    suggestions.write_rows(root, suggestions.rows(load_vault(root)) + added)
    return added, refused


def test_valid_vault_with_suggestions_passes(root):
    merged(root, [dep("q-side", "q-base"), NEW_Q])
    generate.write(load_vault(root))
    assert check_vault(load_vault(root)).problems == []


def test_merge_numbers_rows_and_refuses_repeats_and_bad_ids(root):
    added, refused = merged(root, [dep("q-side", "q-base"), dep("q-side", "q-base"),
                                   dep("q-side", "q-nope"), dep("q-top", "q-base")])
    assert [s["id"] for s in added] == ["s-001"]
    assert len(refused) == 3
    assert any("repeats s-001" in r for r in refused)
    assert any("q-nope" in r for r in refused)
    assert any("already depends on" in r for r in refused)


def test_a_declined_suggestion_is_never_suggested_again(root):
    merged(root, [dep("q-side", "q-base")])
    suggestions.decide(root, load_vault(root), "s-001", "declined", TODAY)
    added, refused = merged(root, [{**dep("q-side", "q-base"), "reason": "said another way"}])
    assert added == [] and "repeats s-001" in refused[0]


def test_new_question_that_the_catalog_already_asks_is_refused(root):
    _, refused = merged(root, [{**NEW_Q, "text": "what is a WIDGET?"}])
    assert "already asks this as q-base" in refused[0]


def test_accept_adds_only_the_dependency_line(root):
    merged(root, [dep("q-side", "q-base", "you need the term")])
    before = (root / "questions/q-side.md").read_text()
    assert trial.change_and_check(root, lambda r: suggestions.apply(r, load_vault(r), "s-001", TODAY)) == []
    after = (root / "questions/q-side.md").read_text()
    meta, _ = split_frontmatter(after)
    assert meta["depends_on"] == [{"id": "q-base", "reason": "you need the term"}]
    assert after.split("\n---\n", 1)[1].startswith(before.split("\n---\n", 1)[1][:10])
    row = suggestions.rows(load_vault(root))[0]
    assert row["decision"] == "accepted" and row["decided_at"] == "2026-01-02"


def test_accept_refuses_a_loop_and_leaves_the_vault_alone(root):
    merged(root, [dep("q-base", "q-top")])  # q-top already depends on q-base
    before = (root / "questions/q-base.md").read_text()
    with pytest.raises(suggestions.SuggestionError, match="loop"):
        trial.on_copy(root, lambda r: suggestions.apply(r, load_vault(r), "s-001", TODAY))
    assert (root / "questions/q-base.md").read_text() == before
    assert suggestions.rows(load_vault(root))[0]["decision"] == "open"


def test_accept_moves_the_theme(root):
    merged(root, [{"kind": "theme", "question": "q-side", "theme": "t-two", "reason": "made up"}])
    assert trial.change_and_check(root, lambda r: suggestions.apply(r, load_vault(r), "s-001", TODAY)) == []
    assert load_vault(root).notes["q-side"].meta["theme"] == "t-two"


def test_accept_writes_a_new_proposed_question(root):
    merged(root, [NEW_Q])
    assert trial.change_and_check(root, lambda r: suggestions.apply(r, load_vault(r), "s-001", TODAY)) == []
    note = load_vault(root).notes["q-widgets-break"]
    assert note.meta["state"] == "proposed" and note.meta["weight"] == 0
    assert note.meta["asked_by"] == [{"source": "v-made", "at": 42}]


def test_merge_and_split_are_shown_but_not_applied(root):
    merged(root, [{"kind": "merge", "questions": ["q-side", "q-top"], "into": "q-top", "reason": "same"}])
    with pytest.raises(suggestions.SuggestionError, match="by hand"):
        suggestions.apply(root, load_vault(root), "s-001", TODAY)


def test_review_page_lists_open_suggestions_only(root):
    merged(root, [dep("q-side", "q-base"), NEW_Q])
    suggestions.decide(root, load_vault(root), "s-002", "declined", TODAY)
    generate.write(load_vault(root))
    text = (root / "review.md").read_text()
    assert "`s-001` **Answer [[q-base]] before [[q-side]]**" in text
    assert "s-002" not in text


def test_checker_reports_a_broken_row(root):
    merged(root, [dep("q-side", "q-base")])
    data = yaml.safe_load((root / "suggestions.yaml").read_text())
    data["suggestions"][0]["on"] = "q-gone"
    (root / "suggestions.yaml").write_text(yaml.safe_dump(data))
    rules = {p.rule for p in check_vault(load_vault(root)).problems}
    assert "suggestion" in rules


def test_checker_reports_private_text_in_the_file(root):
    home_path = "/" + "Users/someone/notes"  # built here so the repo's own public-check doesn't flag this file
    merged(root, [dep("q-side", "q-base", f"see {home_path}")])
    rules = {p.rule for p in check_vault(load_vault(root)).problems}
    assert rules - {"generated-stale"}
