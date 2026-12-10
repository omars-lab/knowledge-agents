"""Find the catalog questions closest to a passage, by embedding similarity.

The model that reads a passage gets these as its short list: it says which one the passage
answers, or proposes a new question. The video title is never part of what is matched, so a
passage attaches to a question because of what is said in it (docs/plans/question-catalog.md).

The embedding call is passed in (`Embed`), so this module does no network I/O and is tested on
made-up vectors. The ranking is in memory: `Index` turns the vectors into one numpy matrix once,
so each passage costs one matrix product. Plain-Python cosines took about 20 minutes a video
once the vault held 1,800 claims of 4,096 numbers each (2026-12-09).
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass

import numpy as np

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


class Index:
    """Vectors to rank against, normalised once. `items` maps id -> (text, vector)."""

    def __init__(self, items: dict[str, tuple[str, Sequence[float]]]):
        self.ids = list(items)
        self.texts = [items[i][0] for i in self.ids]
        if not self.ids:  # nothing to rank against: every lookup returns []
            self.unit = np.empty((0, 0))
            return
        mat = np.asarray([items[i][1] for i in self.ids], dtype=np.float64)
        if mat.ndim != 2:
            raise ValueError("vectors differ in length; were they made by one model?")
        norms = np.linalg.norm(mat, axis=1)
        if (norms == 0).any():
            raise ValueError("a zero vector has no direction; the embedding call returned nothing useful")
        self.unit = mat / norms[:, None]

    def __len__(self) -> int:
        return len(self.ids)

    def closest(self, vector: Sequence[float], k: int = TOP_K) -> list[Candidate]:
        """The `k` items most like `vector`, best first (ties by id)."""
        if not self.ids:
            return []
        vec = np.asarray(vector, dtype=np.float64)
        if vec.shape != (self.unit.shape[1],):
            raise ValueError(f"vectors differ in length ({vec.shape[0]} vs {self.unit.shape[1]}); "
                             "were they made by one model?")
        norm = np.linalg.norm(vec)
        if norm == 0:
            raise ValueError("a zero vector has no direction; the embedding call returned nothing useful")
        # macOS's Accelerate BLAS raises false floating-point flags in matmul (numpy 2.x); the
        # scores match plain cosines, so check the result instead of trusting the flags
        with np.errstate(all="ignore"):
            scores = self.unit @ (vec / norm)
        if not np.isfinite(scores).all():
            raise ValueError("a similarity came out as NaN or infinite; check the stored vectors")
        ranked = sorted(range(len(self.ids)), key=lambda n: (-round(float(scores[n]), 4), self.ids[n]))
        return [Candidate(self.ids[n], self.texts[n], round(float(scores[n]), 4)) for n in ranked[:k]]


def closest(vector: Sequence[float], questions: dict[str, tuple[str, Sequence[float]]],
            k: int = TOP_K) -> list[Candidate]:
    """The `k` questions most like `vector`, best first. `questions` maps id -> (text, vector).
    For many passages against the same set, build one `Index` and call its `closest`."""
    return Index(questions).closest(vector, k)
