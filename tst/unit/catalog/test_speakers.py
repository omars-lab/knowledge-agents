"""Tests for checking named speakers and working out claim speakers from spans (made-up data)."""

from datetime import date
from pathlib import Path

import pytest

from knowledge_agents.catalog import generate
from knowledge_agents.catalog.captions import Word
from knowledge_agents.catalog.check import check_vault
from knowledge_agents.catalog.claims import claim_notes, video_note
from knowledge_agents.catalog.rank import UNATTRIBUTED
from knowledge_agents.catalog.speakers import check, speaker_for, speaker_id, speaker_note, spans
from knowledge_agents.catalog.vault import load_vault

pytestmark = pytest.mark.unit

TURNS = [
    {"n": 1, "start_seconds": 0.0, "end_seconds": 10.0, "text": "welcome we have ada from example labs"},
    {"n": 2, "start_seconds": 10.0, "end_seconds": 50.0, "text": "thanks so the cost keeps falling"},
    {"n": 3, "start_seconds": 50.0, "end_seconds": 52.0, "text": "right"},
    {"n": 4, "start_seconds": 52.0, "end_seconds": 90.0, "text": "and our customers use more of it"},
]
BATCH = {"video": "AAAAAAAAAAA", "turns": TURNS,
         "details": {"title": "A made-up talk", "channel": "Example Channel",
                     "description": "Ada Lovelace-Smith, strategist at Example Labs, explains costs.",
                     "chapters": [{"title": "Opening"}]},
         "known_speakers": [{"id": "sp-bo-example", "name": "Bo Example"}]}


def test_speaker_id_comes_from_the_name():
    assert speaker_id("Ada Lovelace-Smith") == "sp-ada-lovelace-smith"
    assert speaker_id("Zoë  Ng") == "sp-zoe-ng"


def test_a_name_spelled_in_the_details_is_kept_and_its_turns_join_up():
    got = check(BATCH, {"speakers": [{"key": "A", "name": "Ada Lovelace-Smith", "role": "strategist"}],
                        "turns": [{"n": 2, "speaker": "A"}, {"n": 4, "speaker": "A"}]})
    assert got.refused == []
    assert got.speakers == {"sp-ada-lovelace-smith": {"name": "Ada Lovelace-Smith", "role": "strategist", "new": True}}
    # turn 3 is unlabelled, so it ends the first span
    assert got.spans == [{"start_seconds": 10, "end_seconds": 50, "speaker": "sp-ada-lovelace-smith"},
                         {"start_seconds": 52, "end_seconds": 90, "speaker": "sp-ada-lovelace-smith"}]


@pytest.mark.parametrize("speaker,why", [
    ({"key": "A", "name": "Ada Lovelase"}, "not spelled"),  # a caption-style mishearing
    ({"key": "A", "name": "Lovelace-Smith Ada"}, "not spelled"),
    ({"key": "A", "name": "Ada Lovelace-Smith", "same_as": "sp-nobody"}, "known speakers"),
    ({"key": "", "name": "Ada Lovelace-Smith"}, "key and a name"),
    ({"key": "A", "name": "Example Channel"}, "not a full personal name"),  # a channel is not a person
    ({"key": "A", "name": "Ada"}, "only one name"),  # spelled in the details, but a first name alone
])
def test_unanchored_speakers_are_refused_and_their_turns_stay_unattributed(speaker, why):
    got = check(BATCH, {"speakers": [speaker], "turns": [{"n": 2, "speaker": "A"}]})
    assert why in got.refused[0] and got.spans == []
    assert any("not a kept speaker" in r for r in got.refused)


SOLO = {"video": "BBBBBBBBBBB",
        "turns": [{"n": 1, "start_seconds": 0.0, "end_seconds": 60.0,
                   "text": "hi im cara quill and today the cost of tokens keeps falling"}],
        "details": {"title": "Why tokens get cheaper", "channel": "Cara Quill",
                    "description": "A short look at costs.", "chapters": []},
        "known_speakers": []}


def test_a_one_voice_video_names_its_speaker_from_a_personal_channel_they_say_aloud():
    got = check(SOLO, {"speakers": [{"key": "A", "name": "Cara Quill", "role": "AI writer"}],
                       "turns": [{"n": 1, "speaker": "A"}]})
    assert got.refused == []
    assert got.speakers == {"sp-cara-quill": {"name": "Cara Quill", "role": "AI writer", "new": True}}
    assert got.spans == [{"start_seconds": 0, "end_seconds": 60, "speaker": "sp-cara-quill"}]


@pytest.mark.parametrize("change,why", [
    ({"details": {**SOLO["details"], "channel": "Cara Quill AI"}}, "not a full personal name"),
    ({"details": {**SOLO["details"], "channel": "Quill"}}, "not a full personal name"),
    ({"details": {**SOLO["details"], "channel": "Cara Quill 2"}}, "not a full personal name"),
    ({"turns": SOLO["turns"] + [{"n": 2, "start_seconds": 60.0, "end_seconds": 70.0,
                                 "text": "thanks cara"}]}, "more than one voice"),
    ({"turns": [{**SOLO["turns"][0], "text": "hi everyone today the cost of tokens keeps falling"}]},
     "never introduces themselves"),
    # a brand channel that looks like a name, said as a sign-off rather than an introduction
    ({"details": {**SOLO["details"], "channel": "Two Minute Papers"},
      "turns": [{**SOLO["turns"][0], "text": "this is two minute papers and tokens keep getting cheaper"}]},
     "never introduces themselves"),
    # an interview with no speaker-change marks comes out as one turn
    ({"turns": [{**SOLO["turns"][0], "text": "hi im cara quill and my guest today explains token costs"}]},
     "more than one voice"),
    ({"details": {**SOLO["details"], "title": "Token costs, an interview"}}, "more than one voice"),
    ({"turns": [{**SOLO["turns"][0], "text": "hi im cara quill and today im talking with dee about tokens"}]},
     "more than one voice"),
    ({"details": {**SOLO["details"], "title": "Token costs: interviews with builders"}}, "more than one voice"),
    ({"details": {**SOLO["details"], "chapters": [{"title": "Guest intro"}]}}, "more than one voice"),
    # a compilation where the channel owner's own introduction is only heard far in
    ({"turns": [{**SOLO["turns"][0], "text": " ".join(["tokens"] * 60) + " hi im cara quill"}]},
     "at the start"),
])
def test_a_channel_name_outside_the_limits_is_refused(change, why):
    batch = {**SOLO, **change}
    name = batch["details"]["channel"]
    got = check(batch, {"speakers": [{"key": "A", "name": name}], "turns": [{"n": 1, "speaker": "A"}]})
    assert why in got.refused[0] and got.speakers == {} and got.spans == []


@pytest.mark.parametrize("text", ["a feature on cheaper tokens", "prices in qatar keep falling",
                                  "the panelling of costs"])
def test_ordinary_words_are_not_taken_for_a_second_voice(text):
    batch = {**SOLO, "turns": [{**SOLO["turns"][0], "text": f"hi im cara quill and {text}"}]}
    got = check(batch, {"speakers": [{"key": "A", "name": "Cara Quill"}], "turns": [{"n": 1, "speaker": "A"}]})
    assert got.refused == [], got.refused


def test_a_decorated_channel_is_saved_as_the_plain_name():
    batch = {**SOLO, "details": {**SOLO["details"], "channel": "Cara Quill ✨."}}
    got = check(batch, {"speakers": [{"key": "A", "name": "Cara Quill"}], "turns": [{"n": 1, "speaker": "A"}]})
    assert got.speakers["sp-cara-quill"]["name"] == "Cara Quill"


def test_the_channel_route_saves_the_channel_spelling_not_the_models():
    batch = {**SOLO, "details": {**SOLO["details"], "channel": "Zoë Quill"},
             "turns": [{**SOLO["turns"][0], "text": "hi i m zoe quill and tokens keep getting cheaper"}]}
    got = check(batch, {"speakers": [{"key": "A", "name": "zoe quill"}], "turns": [{"n": 1, "speaker": "A"}]})
    assert got.refused == []
    assert got.speakers == {"sp-zoe-quill": {"name": "Zoë Quill", "role": "", "new": True}}


def test_a_repeated_or_empty_speaker_entry_does_not_count_as_a_second_voice():
    got = check(SOLO, {"speakers": [{"key": "A", "name": "Cara Quill"}, {"key": "A", "name": "cara quill"},
                                    {"key": "", "name": ""}],
                       "turns": [{"n": 1, "speaker": "A"}]})
    assert "sp-cara-quill" in got.speakers and got.spans


def test_a_second_listed_speaker_means_the_channel_does_not_count():
    got = check(SOLO, {"speakers": [{"key": "A", "name": "Cara Quill"}, {"key": "B", "name": "Dee Roe"}],
                       "turns": [{"n": 1, "speaker": "A"}]})
    assert "more than one voice" in got.refused[0] and got.spans == []


def test_same_as_reuses_the_known_id_and_name():
    batch = {**BATCH, "details": {**BATCH["details"], "description": "With Bo Example."}}
    got = check(batch, {"speakers": [{"key": "B", "name": "bo example", "same_as": "sp-bo-example"}],
                        "turns": [{"n": 2, "speaker": "B"}]})
    assert got.speakers["sp-bo-example"] == {"name": "Bo Example", "role": "", "new": False}


def test_a_turn_not_in_the_batch_is_refused():
    got = check(BATCH, {"speakers": [{"key": "A", "name": "Ada Lovelace-Smith"}], "turns": [{"n": 9, "speaker": "A"}]})
    assert "not in the batch" in got.refused[0]


def test_spans_only_join_neighbouring_turns():
    assert spans(TURNS, {1: "sp-a", 2: "sp-a", 4: "sp-b"}) == [
        {"start_seconds": 0, "end_seconds": 50, "speaker": "sp-a"},
        {"start_seconds": 52, "end_seconds": 90, "speaker": "sp-b"}]


@pytest.mark.parametrize("start,end,who", [
    (12, 48, "sp-a"),          # wholly inside
    (0, 20, UNATTRIBUTED),     # half before any span, half in one
    (40, 60, "sp-a"),          # 18 of 20 s across two spans by the same speaker
    (10, 90, "sp-a"),          # 78 of 80 s in sp-a's spans
    (20, 20, "sp-a"),          # a single moment
    (0, 9, UNATTRIBUTED),      # no span at all
])
def test_a_claim_gets_the_speaker_holding_most_of_its_time(start, end, who):
    video_spans = [{"start_seconds": 10, "end_seconds": 50, "speaker": "sp-a"},
                   {"start_seconds": 52, "end_seconds": 90, "speaker": "sp-a"}]
    assert speaker_for(start, end, video_spans) == who


def test_named_claims_and_speakers_pass_the_vault_check(tmp_path: Path):
    vid = "AAAAAAAAAAA"
    batch = {"video": vid, "passages": [{"n": 1, "start_seconds": 0, "end_seconds": 90, "text": "made up"}]}
    claim = {"passage": 1, "statement": "Costs keep falling.", "start_seconds": 12, "end_seconds": 40,
             "answers": [{"question": "q-cost", "stance": "agrees"}]}
    video_spans = [{"start_seconds": 10, "end_seconds": 50, "speaker": "sp-ada-lovelace-smith"}]
    files = {
        "themes/t-cost.md": "---\nid: t-cost\ntitle: Cost\nvisibility: public\n---\n",
        "questions/q-cost.md": ("---\nid: q-cost\nquestion: Is intelligence getting cheaper?\ntheme: t-cost\n"
                                "status: open\nstate: proposed\nweight: 0\nvisibility: public\ndepends_on: []\n---\n"),
        f"sources/videos/v-{vid}.md": video_note(vid, "A made-up talk", "Example Channel", date(2026, 10, 1), video_spans),
        "speakers/sp-ada-lovelace-smith.md": speaker_note("sp-ada-lovelace-smith", "Ada Lovelace-Smith", "strategist"),
    }
    for cid, text in claim_notes(vid, batch, [claim], date(2026, 11, 29), video_spans).items():
        files[f"claims/{cid}.md"] = text
    for rel, text in files.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text, encoding="utf-8")
    generate.write(load_vault(tmp_path))
    vault = load_vault(tmp_path)
    assert check_vault(vault).problems == []
    assert vault.notes[f"v-{vid}-01"].meta["speaker"] == "sp-ada-lovelace-smith"
    assert vault.notes[f"v-{vid}"].meta["speakers"] == ["sp-ada-lovelace-smith"]


def test_a_span_naming_a_missing_speaker_fails_the_vault_check(tmp_path: Path):
    vid = "AAAAAAAAAAA"
    note = video_note(vid, "A made-up talk", "Example Channel", date(2026, 10, 1),
                      [{"start_seconds": 0, "end_seconds": 5, "speaker": "sp-nobody"}])
    (tmp_path / "sources/videos").mkdir(parents=True)
    (tmp_path / f"sources/videos/v-{vid}.md").write_text(note, encoding="utf-8")
    problems = check_vault(load_vault(tmp_path)).problems
    assert any("sp-nobody" in str(p) for p in problems)


# A one-turn talk whose last words are a host's question (made-up captions, one word a second).
TALK_TEXT = "so costs keep falling and our customers use more thank you so what about the next year"
TALK_WORDS = [Word(start_ms=i * 1000, text=w, speaker_change=False) for i, w in enumerate(TALK_TEXT.split())]
TALK = {**BATCH, "turns": [{"n": 1, "start_seconds": 0.0, "end_seconds": 18.0, "text": TALK_TEXT}]}
ADA = [{"key": "A", "name": "Ada Lovelace-Smith"}]


def test_until_words_names_the_speaker_up_to_where_the_second_voice_starts():
    got = check(TALK, {"speakers": ADA, "turns": [{"n": 1, "speaker": "A", "until_words": "so what about the"}]},
                TALK_WORDS)
    assert got.refused == []
    assert got.spans == [{"start_seconds": 0, "end_seconds": 11, "speaker": "sp-ada-lovelace-smith"}]


@pytest.mark.parametrize("until,words,why", [
    ("what about", TALK_WORDS, "fewer than 4 words"),
    ("so what about the", None, "no caption words"),
    ("never said in it", TALK_WORDS, "found 0 times"),
    ("so costs keep falling", TALK_WORDS, "where the turn starts"),
])
def test_until_words_that_cant_pin_one_moment_leave_the_turn_unattributed(until, words, why):
    got = check(TALK, {"speakers": ADA, "turns": [{"n": 1, "speaker": "A", "until_words": until}]}, words)
    assert got.spans == [] and why in got.refused[0]


def test_until_words_said_twice_are_refused():
    twice = TALK_WORDS + [Word(start_ms=18000, text=w, speaker_change=False) for w in "so what about the".split()]
    turn = {**TALK, "turns": [{**TALK["turns"][0], "end_seconds": 22.0}]}
    got = check(turn, {"speakers": ADA, "turns": [{"n": 1, "speaker": "A", "until_words": "so what about the"}]}, twice)
    assert "found 2 times" in got.refused[0]


def test_a_turn_cut_short_does_not_join_the_next():
    assert spans(TURNS, {1: "sp-a", 2: "sp-a"}, {1: 6.0}) == [
        {"start_seconds": 0, "end_seconds": 6, "speaker": "sp-a"},
        {"start_seconds": 10, "end_seconds": 50, "speaker": "sp-a"}]


def test_from_words_names_the_speaker_from_where_their_own_words_start():
    got = check(TALK, {"speakers": ADA, "turns": [{"n": 1, "speaker": "A", "from_words": "and our customers use"}]},
                TALK_WORDS)
    assert got.refused == []
    assert got.spans == [{"start_seconds": 4, "end_seconds": 18, "speaker": "sp-ada-lovelace-smith"}]


def test_from_words_and_until_words_together_name_the_middle():
    got = check(TALK, {"speakers": ADA, "turns": [{"n": 1, "speaker": "A", "from_words": "and our customers use",
                                                   "until_words": "so what about the"}]}, TALK_WORDS)
    assert got.spans == [{"start_seconds": 4, "end_seconds": 11, "speaker": "sp-ada-lovelace-smith"}]


def test_from_words_after_until_words_are_refused():
    got = check(TALK, {"speakers": ADA, "turns": [{"n": 1, "speaker": "A", "from_words": "so what about the",
                                                   "until_words": "and our customers use"}]}, TALK_WORDS)
    assert got.spans == [] and "come after" in got.refused[0]


def test_from_words_that_cant_pin_one_moment_leave_the_turn_unattributed():
    got = check(TALK, {"speakers": ADA, "turns": [{"n": 1, "speaker": "A", "from_words": "never said in it"}]},
                TALK_WORDS)
    assert got.spans == [] and "from_words" in got.refused[0] and "found 0 times" in got.refused[0]


def test_a_turn_starting_partway_does_not_join_the_one_before():
    assert spans(TURNS, {1: "sp-a", 2: "sp-a"}, starts={2: 14.0}) == [
        {"start_seconds": 0, "end_seconds": 10, "speaker": "sp-a"},
        {"start_seconds": 14, "end_seconds": 50, "speaker": "sp-a"}]


def test_a_new_speaker_with_no_named_turn_gets_no_page():
    got = check(BATCH, {"speakers": [{"key": "A", "name": "Ada Lovelace-Smith"}], "turns": []})
    assert got.speakers == {} and "no named turn" in got.refused[0]
