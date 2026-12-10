"""Tests for ranking catalog questions against a passage (made-up vectors only)."""

import pytest

from knowledge_agents.catalog.match import Index, closest, cosine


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


@pytest.mark.unit
def test_index_matches_plain_cosine_and_refuses_bad_vectors():
    items = {"c-1": ("one", [3.0, 4.0, 0.0]), "c-2": ("two", [0.0, 1.0, 1.0]), "c-3": ("three", [1.0, 0.0, 0.0])}
    index = Index(items)
    got = index.closest([1.0, 1.0, 0.0], k=3)
    want = sorted(items, key=lambda i: -cosine([1.0, 1.0, 0.0], items[i][1]))
    assert [c.id for c in got] == want
    assert got[0].score == pytest.approx(cosine([1.0, 1.0, 0.0], items[want[0]][1]), abs=1e-4)
    with pytest.raises(ValueError):
        index.closest([1.0, 0.0])
    with pytest.raises(ValueError):
        index.closest([0.0, 0.0, 0.0])
    with pytest.raises(ValueError):
        Index({"z": ("zero", [0.0, 0.0])})


@pytest.mark.unit
def test_empty_set_ranks_to_nothing():
    assert Index({}).closest([1.0, 0.0]) == []
    assert closest([1.0, 0.0], {}) == []
