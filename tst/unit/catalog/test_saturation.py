"""When the organizer stops adding questions: saturation (made-up data only)."""

import json

import pytest

from knowledge_agents.catalog import saturation as sat

pytestmark = pytest.mark.unit

RAISED = [
    {"question": "Made-up one?", "source": "v-aaa", "at": 10},
    {"question": "Made-up two?", "source": "v-aaa", "at": 70},
    {"question": "Made-up three?", "source": "v-bbb", "at": 5},
    {"question": "Made-up four?", "source": "v-bbb", "at": 99},
]


def new_q(*cites):
    return {"kind": "new-question", "asked_by": [{"source": s, "at": a} for s, a in cites]}


def test_measure_counts_only_unseen_and_splits_new_from_covered():
    seen = ["v-aaa@10"]
    suggested = [new_q(("v-aaa", 70), ("v-aaa", 10)), {"kind": "depends-on", "question": "q-x", "on": "q-y"}]
    assert sat.measure(RAISED, seen, suggested) == {"raised_new": 3, "new": 1, "covered": 2}


def test_measure_with_nothing_new_raised():
    assert sat.measure(RAISED, [sat.key(r) for r in RAISED], [new_q(("v-aaa", 10))]) == {
        "raised_new": 0, "new": 0, "covered": 0}


def test_allowed_until_two_measured_rounds_in_a_row_are_saturated():
    low = {"raised_new": 10, "new": 4, "covered": 6}
    high = {"raised_new": 10, "new": 1, "covered": 9}
    empty = {"raised_new": 0, "new": 0, "covered": 0}
    assert sat.new_questions_allowed([])
    assert sat.new_questions_allowed([high])
    assert sat.new_questions_allowed([high, low])
    assert not sat.new_questions_allowed([low, high, high])
    # A round that saw no new raised question is no evidence either way.
    assert not sat.new_questions_allowed([high, empty, high])
    assert sat.new_questions_allowed([high, high, low])


def test_exactly_the_threshold_counts_as_saturated():
    edge = {"raised_new": 5, "new": 1, "covered": 4}
    assert sat.share_covered(edge) == 0.8
    assert not sat.new_questions_allowed([edge, edge])


def test_load_refuses_a_missing_or_malformed_record(tmp_path):
    with pytest.raises(sat.SaturationError, match="baseline"):
        sat.load(tmp_path / "none.json")
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"seen": []}))
    with pytest.raises(sat.SaturationError, match="rounds"):
        sat.load(bad)


def test_baseline_and_save_round_trip(tmp_path):
    path = tmp_path / "saturation.json"
    sat.save(path, sat.baseline(RAISED + RAISED[:1]))
    data = sat.load(path)
    assert data["seen"] == sorted(sat.key(r) for r in RAISED)
    assert data["rounds"] == []
