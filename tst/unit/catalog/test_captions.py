"""Tests for reading the raw json3 caption track (made-up captions only)."""

import pytest

from knowledge_agents.catalog.captions import CaptionFormatError, summary, turns, words_from_json3


def track():
    return {
        "events": [
            {"tStartMs": 0, "dDurationMs": 1000, "id": 1},  # a window event, no words
            {"tStartMs": 1000, "segs": [{"utf8": "welcome"}, {"utf8": " everyone", "tOffsetMs": 400}]},
            {"tStartMs": 1800, "aAppend": 1, "segs": [{"utf8": "\n"}]},
            {"tStartMs": 5000, "segs": [{"utf8": ">> Thanks", "isSpeakerChange": 1}, {"utf8": " for", "tOffsetMs": 300}]},
            {"tStartMs": 9000, "segs": [{"utf8": ">> Sure."}]},  # a mark with no flag still counts
        ]
    }


@pytest.mark.unit
def test_words_take_their_time_from_event_plus_offset_and_drop_line_breaks():
    words = words_from_json3(track())
    assert [(w.start_ms, w.text) for w in words] == [
        (1000, "welcome"), (1400, "everyone"), (5000, "Thanks"), (5300, "for"), (9000, "Sure."),
    ]
    assert [w.speaker_change for w in words] == [False, False, True, False, True]


@pytest.mark.unit
def test_turns_split_at_each_mark_and_the_last_ends_at_the_video_end():
    got = turns(words_from_json3(track()), end_ms=12000)
    assert [(t.start_seconds, t.end_seconds, t.text, t.marked) for t in got] == [
        (1.0, 5.0, "welcome everyone", False),
        (5.0, 9.0, "Thanks for", True),
        (9.0, 12.0, "Sure.", True),
    ]


@pytest.mark.unit
def test_summary_counts_marks_and_turn_lengths():
    words = words_from_json3(track())
    s = summary(words, turns(words, end_ms=12000))
    assert s["marks"] == 2 and s["turns"] == 3 and s["words"] == 5
    assert s["first_mark_seconds"] == 5.0
    assert s["median_turn_seconds"] == 3.5 and s["longest_turn_seconds"] == 4.0


@pytest.mark.unit
def test_a_track_with_no_marks_gives_one_unmarked_turn():
    words = words_from_json3({"events": [{"tStartMs": 0, "segs": [{"utf8": "solo talk"}]}]})
    got = turns(words)
    assert len(got) == 1 and not got[0].marked
    assert summary(words, got)["marks"] == 0 and summary(words, got)["median_turn_seconds"] is None


@pytest.mark.unit
@pytest.mark.parametrize("bad", [[], {"wireMagic": "pb3"}, {"events": ["x"]}, {"events": [{"segs": [{"utf8": "a"}]}]}])
def test_anything_but_a_json3_track_fails_loudly(bad):
    with pytest.raises(CaptionFormatError):
        words_from_json3(bad)
