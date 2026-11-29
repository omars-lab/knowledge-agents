"""How a question ranks. Computed, shown with its reasons, never hand-edited.

The formula is one function so it can be read, tested and tuned in one place:

    score = 2 x separate speakers who answer it
          + 1.5 x questions that depend on it
          + 2 x min(agreeing claims, disagreeing claims)    (how contested it is)
          + 1 if a source answering it is within RECENT_DAYS of the newest source in the catalog
          + 2 x Omar's weight (0-3)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Iterable

RECENT_DAYS = 90
UNATTRIBUTED = "unattributed"


@dataclass(frozen=True)
class Answer:
    """One claim's answer to a question, reduced to what the rank needs."""

    speaker: str
    stance: str  # agrees | disagrees | nuance
    source_date: date | None


@dataclass
class Rank:
    score: float
    reasons: list[str] = field(default_factory=list)


def rank_question(
    answers: Iterable[Answer], dependents: int, weight: int, newest_source: date | None
) -> Rank:
    answers = list(answers)
    reasons: list[str] = []
    score = 0.0

    speakers = {a.speaker for a in answers if a.speaker and a.speaker != UNATTRIBUTED}
    if speakers:
        score += 2 * len(speakers)
        n = len(speakers)
        reasons.append(f"{n} separate speaker{'s answer' if n != 1 else ' answers'} it")

    if dependents:
        score += 1.5 * dependents
        reasons.append(f"{dependents} question{'s depend' if dependents != 1 else ' depends'} on it")

    agree = sum(1 for a in answers if a.stance == "agrees")
    disagree = sum(1 for a in answers if a.stance == "disagrees")
    if min(agree, disagree):
        score += 2 * min(agree, disagree)
        reasons.append(f"contested: {agree} agree, {disagree} disagree")

    dates = [a.source_date for a in answers if a.source_date]
    if dates and newest_source and (newest_source - max(dates)).days <= RECENT_DAYS:
        score += 1
        reasons.append(f"answered by a source from the last {RECENT_DAYS} days of the catalog")

    if weight:
        score += 2 * weight
        reasons.append(f"Omar's weight {weight}")

    if not reasons:
        reasons.append("no answers, dependents or weight yet")
    return Rank(score=score, reasons=reasons)
