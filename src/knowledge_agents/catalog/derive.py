"""What a reader sees, worked out from the public notes only: answers, dependents and rank."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from knowledge_agents.catalog import graph
from knowledge_agents.catalog.dates import as_date
from knowledge_agents.catalog.discussion import SITES as SITE_LABELS
from knowledge_agents.catalog.discussion import Discussion, parse
from knowledge_agents.catalog.rank import Answer, Rank, WebDiscussion, rank_question
from knowledge_agents.catalog.vault import Vault

__all__ = ["as_date", "derive", "Derived", "ClaimAnswer", "STANCES"]

STANCES = ("agrees", "disagrees", "nuance")


@dataclass
class ClaimAnswer:
    claim_id: str
    statement: str
    speaker: str
    stance: str
    source_date: date | None


@dataclass
class Derived:
    answers: dict[str, list[ClaimAnswer]]  # question id -> public claims answering it
    edges: dict[str, list[str]]  # question id -> public questions it depends on
    dependents: dict[str, list[str]]
    ranks: dict[str, Rank]
    discussions: dict[str, Discussion] = field(default_factory=dict)  # public question id -> research


def web_summary(d: Discussion) -> WebDiscussion:
    return WebDiscussion(
        by_site={SITE_LABELS.get(s, s): n for s, n in d.by_site().items()},
        newest=d.seen()[1],
        researched_at=d.researched_at,
    )


def claim_answers(meta) -> list[tuple[str, str]]:
    """(question id, stance) pairs from a claim's `answers: [{question, stance}]`."""
    out = []
    for item in meta.get("answers") or []:
        if isinstance(item, dict) and item.get("question"):
            out.append((str(item["question"]), str(item.get("stance", ""))))
    return out


def source_date(vault: Vault, source_id) -> date | None:
    src = vault.notes.get(str(source_id))
    if src is None:
        return None
    return as_date(src.meta.get("published") or src.meta.get("date"))


def derive(vault: Vault) -> Derived:
    questions = {q.id: q for q in vault.of_kind("question", public_only=True)}
    answers: dict[str, list[ClaimAnswer]] = {qid: [] for qid in questions}
    for claim in vault.of_kind("claim", public_only=True):
        when = source_date(vault, claim.meta.get("source"))
        for qid, stance in claim_answers(claim.meta):
            if qid in answers:
                answers[qid].append(
                    ClaimAnswer(
                        claim_id=claim.id,
                        statement=str(claim.meta.get("statement", "")),
                        speaker=str(claim.meta.get("speaker") or "unattributed"),
                        stance=stance,
                        source_date=when,
                    )
                )

    edges = {qid: [d for d in graph.depends_on(q.meta) if d in questions] for qid, q in questions.items()}
    deps = graph.dependents(edges)
    dates = [a.source_date for lst in answers.values() for a in lst if a.source_date]
    newest = max(dates) if dates else None
    # Research files only count for public questions; one for a private question is a checker error.
    discussions = {qid: parse(qid, data) for qid, data in vault.research.items() if qid in questions}
    ranks = {}
    for qid, q in questions.items():
        weight = q.meta.get("weight") or 0
        ranks[qid] = rank_question(
            (Answer(a.speaker, a.stance, a.source_date) for a in answers[qid]),
            dependents=len(deps.get(qid, [])),
            weight=weight if isinstance(weight, int) else 0,
            newest_source=newest,
            web=web_summary(discussions[qid]) if qid in discussions else None,
        )
    return Derived(answers=answers, edges=edges, dependents=deps, ranks=ranks, discussions=discussions)
