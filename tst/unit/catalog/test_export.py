"""The export for the social hub: public notes only, rank order, links and card paths (made-up data only)."""

import json
from pathlib import Path

import pytest

from knowledge_agents.catalog.export import FORMAT, ExportError, build_export, check_export, write_export
from knowledge_agents.catalog.vault import load_vault

pytestmark = pytest.mark.unit


def claim(cid: str, question: str, stance: str = "agrees", speaker: str = "sp-ada", source: str = "v-made",
          visibility: str = "public", extra: str = "") -> str:
    return (f"---\nid: {cid}\nstatement: Made-up statement {cid}.\nsource: {source}\nspeaker: {speaker}\n"
            f"answers:\n  - {{question: {question}, stance: {stance}}}\nnew: true\nstart_seconds: 60\n"
            f"end_seconds: 90\nlink: https://www.youtube.com/watch?v=AAAAAAAAAAA&t=60s\n{extra}"
            f"visibility: {visibility}\n---\n")


FILES = {
    "themes/t-one.md": "---\nid: t-one\ntitle: Theme one\nvisibility: public\n---\n",
    "questions/q-base.md": "---\nid: q-base\nquestion: What is a widget?\ntheme: t-one\nvisibility: public\n---\n",
    "questions/q-next.md": ("---\nid: q-next\nquestion: Are widgets worth it?\ntheme: t-one\nweight: 3\n"
                            "depends_on:\n  - {id: q-base, reason: you need to know what one is}\n"
                            "  - {id: q-secret, reason: hidden}\nvisibility: public\n---\n"),
    "questions/q-secret.md": ("---\nid: q-secret\nquestion: A made-up private question about gadgets?\n"
                              "theme: t-one\nvisibility: private\n---\n"),
    "speakers/sp-ada.md": "---\nid: sp-ada\nname: Ada Example\nvisibility: public\n---\n",
    "speakers/sp-hidden.md": "---\nid: sp-hidden\nname: Hidden Person\nvisibility: private\n---\n",
    "sources/videos/v-made.md": ("---\nid: v-made\ntitle: A made-up talk\nchannel: Example Channel\n"
                                 "url: https://www.youtube.com/watch?v=AAAAAAAAAAA\nvisibility: public\n---\n"),
    "claims/v-made-01.md": claim("v-made-01", "q-next"),
    "claims/v-made-02.md": claim("v-made-02", "q-next", stance="disagrees", speaker="sp-hidden",
                                 extra="same_as: v-made-01\n"),
    "claims/v-made-03.md": claim("v-made-03", "q-secret"),
    "claims/v-made-04.md": claim("v-made-04", "q-base", visibility="private"),
}


@pytest.fixture
def vault(tmp_path: Path):
    for rel, text in FILES.items():
        p = tmp_path / "vault" / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return load_vault(tmp_path / "vault")


MANIFEST = {"cards": [{"id": "v-made-01", "alt": "Card. Question: Are widgets worth it?",
                       "files": {"1200x1200": "1200x1200.png", "1080x1350": "1080x1350.png"}}]}


def test_questions_are_public_and_in_rank_order(vault):
    data = build_export(vault)
    assert data["format"] == FORMAT
    ids = [q["id"] for q in data["questions"]]
    assert ids == ["q-next", "q-base"]  # q-next carries weight 3 and two answers
    scores = [q["rank"]["score"] for q in data["questions"]]
    assert scores == sorted(scores, reverse=True)
    nxt = data["questions"][0]
    assert nxt["depends_on"] == [{"id": "q-base", "reason": "you need to know what one is"}]
    assert nxt["answers"] == {"agrees": ["v-made-01"], "disagrees": ["v-made-02"]}
    assert data["questions"][1]["dependents"] == ["q-next"]
    assert nxt["rank"]["reasons"]


def test_claims_carry_links_and_hide_private_people(vault):
    claims = {c["id"]: c for c in build_export(vault)["claims"]}
    assert sorted(claims) == ["v-made-01", "v-made-02"]  # 03 answers only a private question, 04 is private
    one = claims["v-made-01"]
    assert one["speaker"] == {"id": "sp-ada", "name": "Ada Example"}
    assert one["source"]["channel"] == "Example Channel" and one["start_seconds"] == 60
    assert one["link"].endswith("&t=60s")
    assert claims["v-made-02"]["speaker"] is None and claims["v-made-02"]["same_as"] == "v-made-01"


def test_card_paths_come_from_the_manifest(vault):
    claims = {c["id"]: c for c in build_export(vault, MANIFEST)["claims"]}
    assert claims["v-made-01"]["cards"]["1200x1200"] == "build/cards/v-made-01/1200x1200.png"
    assert claims["v-made-01"]["card_alt"] == "Card. Question: Are widgets worth it?"
    assert claims["v-made-02"]["cards"] == {} and claims["v-made-02"]["card_alt"] == ""


def test_nothing_private_in_the_written_file(vault, tmp_path):
    out = tmp_path / "out" / "export.json"
    write_export(vault, out, MANIFEST)
    text = out.read_text(encoding="utf-8")
    for private in ("q-secret", "gadgets", "sp-hidden", "Hidden Person", "v-made-03", "v-made-04"):
        assert private not in text
    assert json.loads(text)["claims"]


def test_scan_refuses_private_text(vault):
    with pytest.raises(ExportError, match="private text"):
        check_export(vault, '{"note": "q-secret"}')
