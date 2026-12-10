"""Tests for the loop's score line (made-up questions and claims only)."""

import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[3] / "scripts" / "loop_score.py"
_spec = importlib.util.spec_from_file_location("loop_score", SCRIPT)
loop_score = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(loop_score)


def claim(cid, speaker=None):
    return {"id": cid, "speaker": {"id": speaker, "name": speaker} if speaker else None}


@pytest.mark.unit
def test_named_two_counts_only_two_different_named_speakers():
    claims = [claim("c1", "sp-a"), claim("c2", "sp-b"), claim("c3", "sp-a"), claim("c4"), claim("c5")]
    questions = [
        {"id": "q-two", "state": "accepted", "answers": {"agrees": ["c1"], "disagrees": ["c2"]}},
        {"id": "q-same-twice", "state": "accepted", "answers": {"agrees": ["c1", "c3"]}},
        {"id": "q-one-and-unnamed", "state": "accepted", "answers": {"nuance": ["c1", "c4", "c5"]}},
        {"id": "q-proposed", "state": "proposed", "answers": {"agrees": ["c1", "c2"]}},
        {"id": "q-none", "state": "accepted", "answers": {}},
    ]
    assert loop_score.count_named_two(questions, claims) == 1


@pytest.mark.unit
def test_thin_lists_top_ranked_questions_short_of_three_named_speakers():
    claims = [claim("c1", "sp-a"), claim("c2", "sp-b"), claim("c3", "sp-c"), claim("c4")]
    questions = [
        {"id": "q-first", "state": "accepted", "answers": {"agrees": ["c1", "c2", "c3"]}},
        {"id": "q-proposed", "state": "proposed", "answers": {"agrees": ["c1"]}},
        {"id": "q-second", "state": "accepted", "answers": {"agrees": ["c1", "c4"]}},
        {"id": "q-third", "state": "accepted", "answers": {"agrees": ["c1", "c2"]}},
    ]
    # Places count accepted questions only, in the export's (rank) order; top=2 stops at q-second.
    assert loop_score.thin(questions, claims, top=2) == [(2, "q-second", 1)]
    assert loop_score.thin(questions, claims, top=3) == [(2, "q-second", 1), (3, "q-third", 2)]
