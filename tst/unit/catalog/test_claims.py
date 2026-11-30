"""Tests for checking a model's claims against its batch and writing them as notes (made-up data)."""

from datetime import date
from pathlib import Path

import pytest

from knowledge_agents.catalog import generate
from knowledge_agents.catalog.check import check_vault
from knowledge_agents.catalog.claims import (
    check,
    claim_notes,
    longest_copied_run,
    note_claim_notes,
    note_source_note,
    seen_before,
    seen_before_in_note,
    video_note,
)
from knowledge_agents.catalog.vault import load_vault

pytestmark = pytest.mark.unit

VID = "AAAAAAAAAAA"
PASSAGE = "so the price per token keeps falling every year but the total bill still goes up because people use far more of it"
BATCH = {"video": VID, "passages": [
    {"n": 1, "start_seconds": 0.5, "end_seconds": 61.2, "marks": 0, "text": "an opening about nothing much"},
    {"n": 2, "start_seconds": 61.2, "end_seconds": 120.0, "marks": 1, "text": PASSAGE,
     "similar_claims": [{"id": "v-BBBBBBBBBBB-01", "statement": "Lower prices raise total use.", "score": 0.8}]},
]}
QUESTIONS = {"q-cost"}


def claim(**over):
    c = {"passage": 2, "statement": "Cheaper tokens lead to more use, so total spend rises.",
         "start_seconds": 70, "end_seconds": 95, "answers": [{"question": "q-cost", "stance": "nuance"}]}
    return {**c, **over}


def test_longest_copied_run_counts_words_in_order():
    assert longest_copied_run("the total bill still goes up", PASSAGE) == 6
    assert longest_copied_run("Spend rises anyway.", PASSAGE) == 0


def test_a_good_claim_passes():
    got = check(BATCH, {"claims": [claim()]}, QUESTIONS)
    assert got.refused == [] and len(got.claims) == 1


@pytest.mark.parametrize("over,why", [
    ({"passage": 9}, "not in the batch"),
    ({"statement": ""}, "empty"),
    ({"statement": "the price per token keeps falling every year but the total bill"}, "copies"),
    ({"start_seconds": 10}, "outside passage"),
    ({"end_seconds": 200}, "outside passage"),
    ({"start_seconds": 70.5}, "whole seconds"),
    ({"answers": []}, "new_questions"),
    ({"answers": [{"question": "q-private", "stance": "agrees"}]}, "not a public"),
    ({"answers": [{"question": "q-cost", "stance": "maybe"}]}, "stance"),
    ({"same_as": "v-CCCCCCCCCCC-02"}, "similar claims"),
    ({"passage": 1, "start_seconds": 5, "end_seconds": 9, "statement": "An opening.",
      "same_as": "v-BBBBBBBBBBB-01"}, "similar claims"),
])
def test_bad_claims_are_refused_with_the_reason(over, why):
    got = check(BATCH, {"claims": [claim(**over)]}, QUESTIONS)
    assert got.claims == [] and why in got.refused[0][1]


@pytest.mark.parametrize("start,end,want", [
    (100, 130, (100, 121)),  # runs 9 s past the end: trimmed to the passage's end
    (55, 80, (61, 80)),      # starts 6 s early: trimmed to the passage's start
])
def test_a_claim_mostly_inside_its_passage_is_trimmed_and_reported(start, end, want):
    got = check(BATCH, {"claims": [claim(start_seconds=start, end_seconds=end)]}, QUESTIONS)
    assert got.refused == [] and len(got.trimmed) == 1 and "trimmed" in got.trimmed[0][1]
    assert (got.claims[0]["start_seconds"], got.claims[0]["end_seconds"]) == want


def test_a_claim_inside_its_passage_is_not_trimmed():
    got = check(BATCH, {"claims": [claim()]}, QUESTIONS)
    assert got.trimmed == []


def test_a_repeat_is_written_as_same_as_not_new():
    got = check(BATCH, {"claims": [claim(same_as="v-BBBBBBBBBBB-01")]}, QUESTIONS)
    assert got.refused == []
    text = next(iter(claim_notes(VID, BATCH, got.claims, date(2026, 11, 29)).values()))
    assert "same_as: v-BBBBBBBBBBB-01" in text and "new:" not in text


def test_new_questions_need_a_real_passage_and_a_question_mark():
    got = check(BATCH, {"new_questions": [{"passage": 2, "question": "Why does spend rise?"},
                                          {"passage": 2, "question": "no mark"},
                                          {"passage": 7, "question": "Lost?"}]}, QUESTIONS)
    assert [q["question"] for q in got.new_questions] == ["Why does spend rise?"]


def test_written_notes_pass_the_vault_check(tmp_path: Path):
    root = tmp_path / "vault"
    files = {
        "themes/t-cost.md": "---\nid: t-cost\ntitle: Cost\nvisibility: public\n---\n",
        "questions/q-cost.md": ("---\nid: q-cost\nquestion: Is intelligence getting cheaper?\ntheme: t-cost\n"
                                "status: open\nstate: proposed\nweight: 0\nvisibility: public\ndepends_on: []\n---\n"),
        f"sources/videos/v-{VID}.md": video_note(VID, "A made-up talk", "Example Channel", date(2026, 10, 1)),
    }
    two = [claim(start_seconds=100, end_seconds=110), claim()]
    for cid, text in claim_notes(VID, BATCH, two, date(2026, 11, 29)).items():
        files[f"claims/{cid}.md"] = text
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    generate.write(load_vault(root))
    vault = load_vault(root)
    assert check_vault(vault).problems == []
    assert vault.notes[f"v-{VID}-01"].meta["start_seconds"] == 70  # numbered in time order


EARLIER = [{"start_seconds": 30, "end_seconds": 60, "answers": [{"question": "q-cost", "stance": "agrees"}]}]


@pytest.mark.parametrize("start,end,question,had", [
    (35, 70, "q-cost", True),     # 25 s shared, over half the shorter claim
    (50, 90, "q-cost", False),    # 10 s shared of 30: a different point nearby
    (35, 55, "q-other", False),   # same moment, a different question
    (45, 45, "q-cost", True),     # a single moment inside it
    (61, 80, "q-cost", False),    # just after it
])
def test_a_rerun_claim_counts_as_had_before_only_on_the_same_time_and_question(start, end, question, had):
    claim = {"start_seconds": start, "end_seconds": end, "answers": [{"question": question, "stance": "agrees"}]}
    assert seen_before(claim, EARLIER) is had


NOTE_ID = "n-model-notes"
NOTE_BATCH = {"note": NOTE_ID, "kind": "note", "passages": [
    {"n": 1, "heading_path": ["Model notes"], "text": "an opening about nothing much"},
    {"n": 2, "heading_path": ["Model notes", "Cost"], "text": PASSAGE, "similar_claims": []},
]}


def note_claim(**over):
    c = {"passage": 2, "statement": "Cheaper tokens lead to more use, so total spend rises.",
         "answers": [{"question": "q-cost", "stance": "nuance"}]}
    return {**c, **over}


def test_a_note_claim_needs_no_times_and_any_given_are_dropped():
    got = check(NOTE_BATCH, {"claims": [note_claim(), note_claim(start_seconds=5, end_seconds=900)]}, QUESTIONS)
    assert got.refused == [] and got.trimmed == []
    assert all("start_seconds" not in c for c in got.claims)


@pytest.mark.parametrize("over,why", [
    ({"passage": 9}, "not in the batch"),
    ({"statement": PASSAGE}, "copies"),
    ({"answers": [{"question": "q-private", "stance": "agrees"}]}, "not a public catalog question"),
])
def test_bad_note_claims_are_refused_like_video_claims(over, why):
    got = check(NOTE_BATCH, {"claims": [note_claim(**over)]}, QUESTIONS)
    assert len(got.refused) == 1 and why in got.refused[0][1]


def test_note_claims_go_to_private_and_leave_the_public_pages_alone(tmp_path: Path):
    root = tmp_path / "vault"
    files = {
        "themes/t-cost.md": "---\nid: t-cost\ntitle: Cost\nvisibility: public\n---\n",
        "questions/q-cost.md": ("---\nid: q-cost\nquestion: Is intelligence getting cheaper?\ntheme: t-cost\n"
                                "status: open\nstate: proposed\nweight: 0\nvisibility: public\ndepends_on: []\n---\n"),
    }
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    generate.write(load_vault(root))
    before = {p: p.read_text() for p in root.rglob("*.md")}

    private = {f"private/sources/notes/{NOTE_ID}.md": note_source_note(NOTE_ID, "Model notes")}
    for cid, text in note_claim_notes(NOTE_ID, NOTE_BATCH, [note_claim()]).items():
        private[f"private/claims/{cid}.md"] = text
    for rel, text in private.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    generate.write(load_vault(root))
    vault = load_vault(root)
    assert check_vault(vault).problems == []
    assert {p: p.read_text() for p in before} == before  # no public page changed
    c = vault.notes[f"{NOTE_ID}-01"]
    assert c.meta["heading_path"] == ["Model notes", "Cost"] and c.meta["visibility"] == "private"


def test_a_note_reread_claim_counts_as_had_before_only_under_the_same_heading_and_question():
    earlier = [{"heading_path": ["Model notes", "Cost"], "answers": [{"question": "q-cost", "stance": "agrees"}]}]
    assert seen_before_in_note(note_claim(), ["Model notes", "Cost"], earlier)
    assert not seen_before_in_note(note_claim(), ["Model notes"], earlier)
    other = note_claim(answers=[{"question": "q-other", "stance": "agrees"}])
    assert not seen_before_in_note(other, ["Model notes", "Cost"], earlier)
