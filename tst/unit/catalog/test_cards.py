"""Claim cards: which claims get one, what they say, and the private-text scan (made-up data only)."""

from pathlib import Path

import pytest

from knowledge_agents.catalog import cards as cards_mod
from knowledge_agents.catalog.cards import CardError, card_for, card_html, cards, gallery_markdown
from knowledge_agents.catalog.leaks import private_markers, scan_text
from knowledge_agents.catalog.vault import load_vault

pytestmark = pytest.mark.unit


def claim(cid: str, statement: str, question: str = "q-widgets", speaker: str = "sp-ada",
          visibility: str = "public", start: int = 125) -> str:
    return (f"---\nid: {cid}\nstatement: {statement}\nsource: v-made\nspeaker: {speaker}\n"
            f"answers:\n  - {{question: {question}, stance: disagrees}}\nnew: true\n"
            f"start_seconds: {start}\nend_seconds: {start + 30}\n"
            f"link: https://www.youtube.com/watch?v=AAAAAAAAAAA&t={start}s\nvisibility: {visibility}\n---\n")


FILES = {
    "questions/q-widgets.md": ("---\nid: q-widgets\nquestion: Are widgets worth <it>?\ntheme: t-one\n"
                               "visibility: public\n---\n"),
    "questions/q-secret.md": ("---\nid: q-secret\nquestion: A made-up private question about gadgets?\n"
                              "theme: t-one\nvisibility: private\n---\n"),
    "speakers/sp-ada.md": "---\nid: sp-ada\nname: Ada Example\nvisibility: public\n---\n\n# Ada Example\n\nmaker of widgets\n",
    "sources/videos/v-made.md": ("---\nid: v-made\ntitle: A made-up talk\nchannel: Example Channel\n"
                                 "url: https://www.youtube.com/watch?v=AAAAAAAAAAA\nvisibility: public\n---\n"),
    "claims/v-made-01.md": claim("v-made-01", "Widgets cost more than they save & break often."),
    "claims/v-made-02.md": claim("v-made-02", "Nobody is named for this one.", speaker="unattributed", start=3725),
    "claims/v-made-03.md": claim("v-made-03", "Answers only the private question.", question="q-secret"),
    "claims/v-made-04.md": claim("v-made-04", "A made-up private claim about gadgets.", visibility="private"),
}


@pytest.fixture
def vault(tmp_path: Path):
    for rel, text in FILES.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return load_vault(tmp_path)


def test_card_carries_question_answer_speaker_and_moment(vault):
    card = card_for(vault, vault.notes["v-made-01"])
    assert card.question == "Are widgets worth <it>?" and card.stance == "disagrees"
    assert card.speaker == "Ada Example" and card.speaker_role == "Maker of widgets"
    assert card.channel == "Example Channel" and card.clock == "2:05"
    assert "Disagrees" in card.alt.title() and "A made-up talk" in card.alt


def test_unnamed_speaker_and_long_video_clock(vault):
    card = card_for(vault, vault.notes["v-made-02"])
    assert card.speaker == "" and card.clock == "1:02:05"
    assert "Speaker not named" in card_html(card, 1200, 1200)


def test_only_public_claims_on_public_questions_get_cards(vault):
    made, skipped = cards(vault)
    assert sorted(c.id for c in made) == ["v-made-01", "v-made-02"]
    assert skipped == ["v-made-03 answers no public question"]
    with pytest.raises(CardError):
        card_for(vault, vault.notes["v-made-04"])


def test_html_is_exact_size_and_escaped(vault):
    page = card_html(card_for(vault, vault.notes["v-made-01"]), 1080, 1350)
    assert "width: 1080px; height: 1350px" in page
    assert "worth &lt;it&gt;?" in page and "save &amp; break" in page
    assert "<it>" not in page


def test_scan_finds_private_titles_and_paths(vault):
    markers = private_markers(vault)
    assert "q-secret" in markers and "A made-up private claim about gadgets." in markers
    page = card_html(card_for(vault, vault.notes["v-made-01"]), 1200, 1200)
    assert scan_text(page, markers) == []
    home = "/" + "Users/someone/notes"  # built here so the repo's public-check doesn't flag this file
    assert scan_text(f"see {home} and q-secret", markers)


def test_every_size_is_one_the_social_hub_posts_at():
    assert cards_mod.SIZES == ((1080, 1350), (1200, 1200), (1600, 900))


def test_gallery_lists_square_cards_with_alt_and_links():
    rows = [{"id": "v-made-01", "question_id": "q-widgets", "alt": "Card [one]", "link": "https://example.com/v",
             "files": {"1200x1200": "1200x1200.png"}},
            {"id": "v-made-02", "question_id": "q-widgets", "alt": "x", "link": "", "files": {}}]
    text = gallery_markdown(rows)
    assert "![Card (one)](card-pictures/v-made-01/1200x1200.png)" in text
    assert "[Watch the moment](https://example.com/v)" in text
    assert "v-made-02" not in text
