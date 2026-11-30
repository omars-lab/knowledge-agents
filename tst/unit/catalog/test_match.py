"""Tests for ranking catalog questions against a passage (made-up vectors only)."""

import pytest

from knowledge_agents.catalog.match import closest, cosine


@pytest.mark.unit
def test_cosine_of_same_and_opposite_directions():
    assert cosine([1, 0], [2, 0]) == pytest.approx(1.0)
    assert cosine([1, 0], [-1, 0]) == pytest.approx(-1.0)
    assert cosine([1, 0], [0, 3]) == pytest.approx(0.0)


@pytest.mark.unit
@pytest.mark.parametrize("a,b", [([1, 0], [1, 0, 0]), ([0, 0], [1, 0])])
def test_cosine_refuses_mismatched_or_empty_vectors(a, b):
    with pytest.raises(ValueError):
        cosine(a, b)


@pytest.mark.unit
def test_closest_ranks_best_first_and_keeps_k():
    questions = {
        "q-a": ("Is A true?", [1.0, 0.0]),
        "q-b": ("Is B true?", [0.0, 1.0]),
        "q-c": ("Is C true?", [0.7, 0.7]),
    }
    got = closest([1.0, 0.1], questions, k=2)
    assert [c.id for c in got] == ["q-a", "q-c"]
    assert got[0].question == "Is A true?" and got[0].score > got[1].score
