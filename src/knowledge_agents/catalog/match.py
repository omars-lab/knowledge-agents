"""Find the catalog questions closest to a passage, by embedding similarity.

The model that reads a passage gets these as its short list: it says which one the passage
answers, or proposes a new question. The video title is never part of what is matched, so a
passage attaches to a question because of what is said in it (docs/plans/question-catalog.md).

The embedding call is passed in (`Embed`), so this module does no network I/O and is tested on
made-up vectors. With about 20 questions a ranking in memory is enough; a vector store comes in
once the catalog holds hundreds of claims.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass

Embed = Callable[[list[str]], list[list[float]]]

TOP_K = 3


@dataclass(frozen=True)
class Candidate:
    id: str
    question: str
    score: float  # cosine similarity, -1..1


def cosine(a: Sequence[float], b: Sequence[float]) -> float:
    if len(a) != len(b):
        raise ValueError(f"vectors differ in length ({len(a)} vs {len(b)}); were they made by one model?")
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    if na == 0 or nb == 0:
        raise ValueError("a zero vector has no direction; the embedding call returned nothing useful")
    return sum(x * y for x, y in zip(a, b)) / (na * nb)


def closest(vector: Sequence[float], questions: dict[str, tuple[str, Sequence[float]]],
            k: int = TOP_K) -> list[Candidate]:
    """The `k` questions most like `vector`, best first. `questions` maps id -> (text, vector)."""
    ranked = sorted(
        (Candidate(qid, text, round(cosine(vector, vec), 4)) for qid, (text, vec) in questions.items()),
        key=lambda c: (-c.score, c.id),
    )
    return ranked[:k]
