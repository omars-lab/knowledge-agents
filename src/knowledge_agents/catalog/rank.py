"""How a question ranks. Computed, shown with its reasons, never hand-edited.

The formula is one function so it can be read, tested and tuned in one place:

    score = 2 x separate speakers who answer it
          + 1.5 x questions that depend on it
          + 2 x min(agreeing claims, disagreeing claims)    (how contested it is)
          + 1 if a source answering it is within RECENT_DAYS of the newest source in the catalog
          + 2 x Omar's weight (0-3)
          + log2(1 + relevant web links), capped at WEB_CAP           (how much it is discussed)
          + 1 if one of those links is within WEB_RECENT_DAYS of the day it was researched

The web factor counts only links a research run stored, and "recent" is measured from that run's
date, never today's, so the same files always give the same rank.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import date
from typing import Iterable, Mapping

RECENT_DAYS = 90
UNATTRIBUTED = "unattributed"
WEB_CAP = 4.0  # 15 relevant links reach the cap; more links can't outweigh the catalog's own signals
WEB_RECENT_DAYS = 365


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


@dataclass(frozen=True)
class WebDiscussion:
    """What a research run found, reduced to what the rank needs."""

    by_site: Mapping[str, int]  # site label -> relevant links
    newest: date | None  # newest relevant link
    researched_at: date | None

    @property
    def links(self) -> int:
        return sum(self.by_site.values())


def web_points(web: WebDiscussion | None) -> tuple[float, list[str]]:
    if web is None or not web.links:
        return 0.0, []
    points = round(min(WEB_CAP, math.log2(1 + web.links)), 1)
    sites = ", ".join(f"{site} {n}" for site, n in sorted(web.by_site.items(), key=lambda kv: (-kv[1], kv[0])))
    reasons = [f"discussed in {web.links} web link{'s' if web.links != 1 else ''} ({sites})"]
    if web.newest and web.researched_at and (web.researched_at - web.newest).days <= WEB_RECENT_DAYS:
        points += 1
        reasons.append("discussed on the web in the year before it was researched")
    return points, reasons


def rank_question(
    answers: Iterable[Answer], dependents: int, weight: int, newest_source: date | None,
    web: WebDiscussion | None = None,
) -> Rank:
    answers = list(answers)
    reasons: list[str] = []
    score = 0.0

    speakers = {a.speaker for a in answers if a.speaker and a.speaker != UNATTRIBUTED}
    if speakers:
        score += 2 * len(speakers)
        n = len(speakers)
        reasons.append(f"{n} separate speaker{'s answer' if n != 1 else ' answers'} it")
    elif answers:
        # Claims count for nothing until a speaker is named, but the reader should see they exist.
        n = len(answers)
        reasons.append(f"{n} claim{'s' if n != 1 else ''}, none from a named speaker yet")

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

    points, web_reasons = web_points(web)
    score += points
    reasons.extend(web_reasons)

    if not reasons:
        reasons.append("no answers, dependents or weight yet")
    return Rank(score=score, reasons=reasons)
