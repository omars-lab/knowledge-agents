"""Catalog lookups for the agent's tools: public notes only, word search, dependency order (made-up data only)."""

from pathlib import Path

import pytest

from knowledge_agents.catalog import lookup
from knowledge_agents.catalog.export import build_export
from knowledge_agents.catalog.vault import load_vault

pytestmark = pytest.mark.unit


def claim(cid: str, question: str, statement: str, stance: str = "agrees", visibility: str = "public") -> str:
    return (f"---\nid: {cid}\nstatement: {statement}\nsource: v-made\nspeaker: sp-ada\n"
            f"answers:\n  - {{question: {question}, stance: {stance}}}\nnew: true\nstart_seconds: 60\n"
            f"end_seconds: 90\nlink: https://www.youtube.com/watch?v=AAAAAAAAAAA&t=60s\n"
            f"visibility: {visibility}\n---\n")


def question(qid: str, text: str, deps: list[str] = (), visibility: str = "public", weight: int = 0) -> str:
    dep = "".join(f"  - {{id: {d}, reason: made-up reason}}\n" for d in deps)
    return (f"---\nid: {qid}\nquestion: {text}\ntheme: t-one\nweight: {weight}\n"
            + (f"depends_on:\n{dep}" if deps else "") + f"visibility: {visibility}\n---\n")


FILES = {
    "themes/t-one.md": "---\nid: t-one\ntitle: Widget economics\nvisibility: public\n---\n",
    "questions/q-what.md": question("q-what", "What is a widget?"),
    "questions/q-build.md": question("q-build", "How are widgets built?", deps=["q-what"]),
    "questions/q-worth.md": question("q-worth", "Are widgets worth the cost?", deps=["q-build", "q-secret"], weight=3),
    "questions/q-secret.md": question("q-secret", "A made-up private question about gadgets?", visibility="private"),
    "speakers/sp-ada.md": "---\nid: sp-ada\nname: Ada Example\nvisibility: public\n---\n",
    "sources/videos/v-made.md": ("---\nid: v-made\ntitle: A made-up talk\nchannel: Example Channel\n"
                                 "url: https://www.youtube.com/watch?v=AAAAAAAAAAA\nvisibility: public\n---\n"),
    "claims/v-made-01.md": claim("v-made-01", "q-worth", "Widgets pay back their cost within a year."),
    "claims/v-made-02.md": claim("v-made-02", "q-worth", "Cheap widgets break often.", stance="disagrees"),
    "claims/v-made-03.md": claim("v-made-03", "q-secret", "Gadgets hide a private point."),
    "claims/v-made-04.md": claim("v-made-04", "q-what", "A widget is a private thing.", visibility="private"),
}


@pytest.fixture
def vault_dir(tmp_path: Path) -> Path:
    for rel, text in FILES.items():
        p = tmp_path / "vault" / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return tmp_path / "vault"


@pytest.fixture
def data(vault_dir):
    return build_export(load_vault(vault_dir))


def test_words_drop_stopwords_and_plurals():
    assert lookup.words("What are the Widgets' costs?") == {"widget", "cost"}


def test_search_finds_by_shared_words_and_never_private(data):
    hits = lookup.search_questions(data, "widget cost")
    assert [h["id"] for h in hits][0] == "q-worth"
    assert hits[0]["matched_words"] == ["cost", "widget"] and hits[0]["theme"] == "Widget economics"
    assert all(h["id"] != "q-secret" for h in lookup.search_questions(data, "gadgets private"))


def test_an_empty_search_lists_the_top_questions_by_rank(data):
    ids = [h["id"] for h in lookup.search_questions(data, "", limit=2)]
    assert ids == [q["id"] for q in data["questions"][:2]]


def test_read_question_groups_claims_and_hides_private_links(data):
    q = lookup.read_question(data, "q-worth")
    assert [c["id"] for c in q["answers"]["agrees"]] == ["v-made-01"]
    assert q["answers"]["disagrees"][0]["speaker"] == "Ada Example"
    assert q["answers"]["agrees"][0]["link"].endswith("&t=60s")
    assert [d["id"] for d in q["depends_on"]] == ["q-build"]
    assert lookup.read_question(data, "q-secret") is None
    assert lookup.read_question(data, "q-what")["answers"] == {}


def test_dependencies_come_in_reading_order(data):
    deps = lookup.question_dependencies(data, "q-worth")
    assert [d["id"] for d in deps["read_first"]] == ["q-what", "q-build"]
    assert [d["id"] for d in lookup.question_dependencies(data, "q-what")["leaned_on_by"]] == ["q-build", "q-worth"]
    assert lookup.question_dependencies(data, "q-secret") is None


def test_similar_claims_rank_by_share_of_words_and_skip_private(data):
    hits = lookup.similar_claims(data, "do widgets pay back their cost?")
    assert hits[0]["id"] == "v-made-01"
    assert hits[0]["answers"] == [{"question_id": "q-worth", "question": "Are widgets worth the cost?",
                                   "stance": "agrees"}]
    assert lookup.similar_claims(data, "gadgets private point") == []
    assert lookup.similar_claims(data, "the of and") == []
