"""Look things up in the public catalog, for the agent's catalog tools.

Everything here reads the export dict (`export.build_export`), so it sees public notes only, the
same as the site and the social hub. Search is by shared words, not embeddings: it needs no model
loaded, and the catalog is small enough that word overlap finds the right question.
"""

from __future__ import annotations

import re
from typing import Any

from knowledge_agents.catalog import concepts

WORD_RE = re.compile(r"[a-z0-9]+")
# Words too common to tell two questions apart.
STOPWORDS = {
    "a", "an", "the", "and", "or", "of", "to", "in", "on", "for", "with", "is", "are", "was", "be",
    "do", "does", "did", "can", "could", "should", "would", "will", "what", "which", "who", "how",
    "why", "when", "where", "it", "its", "this", "that", "these", "those", "we", "you", "i", "my",
    "our", "your", "they", "them", "at", "by", "from", "as", "about", "into", "than", "then", "so",
    "if", "not", "no", "yes", "any", "all", "more", "most", "much", "many", "there", "their",
}


def words(text: str) -> set[str]:
    """Lower-case words without stopwords, with a plural 's' dropped so 'agents' meets 'agent'."""
    out = set()
    for w in WORD_RE.findall(text.lower()):
        if w in STOPWORDS:
            continue
        out.add(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w)
    return out


def _themes(data: dict) -> dict[str, str]:
    return {t["id"]: t["title"] for t in data.get("themes", [])}


def _questions(data: dict) -> dict[str, dict]:
    return {q["id"]: q for q in data.get("questions", [])}


def _claims(data: dict) -> dict[str, dict]:
    return {c["id"]: c for c in data.get("claims", [])}


def _brief(q: dict, themes: dict[str, str]) -> dict[str, Any]:
    return {"id": q["id"], "question": q["question"], "theme": themes.get(q["theme"], ""),
            "status": q["status"], "rank_score": q["rank"]["score"]}


# A glossary term named in the query counts as this many shared words, so a question the term
# marks ranks above one that only shares an everyday word with the query.
TERM_WEIGHT = 2


def _concepts(data: dict) -> dict[str, dict]:
    return {c["id"]: c for c in data.get("concepts", [])}


def narrower(data: dict, cid: str) -> list[str]:
    """Every glossary term below this one through `broader`, all the way down."""
    below: list[str] = []
    queue = [cid]
    while queue:
        cur = queue.pop(0)
        for c in data.get("concepts", []):
            if cur in c["broader"] and c["id"] not in below and c["id"] != cid:
                below.append(c["id"])
                queue.append(c["id"])
    return below


def terms_in(data: dict, text: str) -> dict[str, str]:
    """concept id -> the words in the text that named it, by any of its names (its aliases and
    matched-only names too), ignoring case. A longer name wins over a shorter one inside it."""
    found = []
    for c in data.get("concepts", []):
        for name in c["names"]:
            found.append((len(name), name, concepts.name_pattern(name, re.IGNORECASE), c["id"]))
    found.sort(key=lambda f: (-f[0], f[1]))
    return concepts.find(text, [(p, cid) for _, _, p, cid in found])


def term_questions(data: dict, cid: str) -> set[str]:
    """The questions a term reaches: those it marks, those answered by claims it marks, and the
    same for every narrower term (a search for "language model" finds "small language model")."""
    by_id = _concepts(data)
    claims = _claims(data)
    out: set[str] = set()
    for c in [cid, *narrower(data, cid)]:
        row = by_id[c]
        out.update(row["questions"])
        for claim in row["claims"]:
            out.update(a["question"] for a in claims.get(claim, {}).get("answers", []))
    return out


def search_questions(data: dict, query: str, limit: int = 10) -> list[dict[str, Any]]:
    """Public questions for the query, best first; ties go to the higher rank.

    A question scores one per word it shares with the query, plus TERM_WEIGHT per glossary term
    the query names that reaches it (by any of the term's names, see term_questions). So "RAG"
    finds the question about long context windows versus retrieval, which never says "RAG".
    An empty query lists the top questions by rank.
    """
    themes = _themes(data)
    want = words(query)
    by_id = _concepts(data)
    named = terms_in(data, query)
    reach = {cid: term_questions(data, cid) for cid in named}
    scored = []
    for order, q in enumerate(data.get("questions", [])):  # already in rank order
        have = words(q["question"]) | words(themes.get(q["theme"], ""))
        terms = sorted(by_id[cid]["name"] for cid, qids in reach.items() if q["id"] in qids)
        hits = len(want & have) + TERM_WEIGHT * len(terms)
        if (want or named) and not hits:
            continue
        scored.append((-hits, order, q, sorted(want & have), terms))
    scored.sort(key=lambda s: (s[0], s[1]))
    return [{**_brief(q, themes), "matched_words": matched, "matched_terms": terms}
            for _, _, q, matched, terms in scored[:limit]]


def find_term(data: dict, name: str) -> dict[str, Any] | None:
    """One glossary term by any of its names (or its id), with its definition, the terms above
    and below it, and the questions it reaches. None when no accepted term goes by that name."""
    by_id = _concepts(data)
    key = name.strip().casefold()
    cid = next((c["id"] for c in by_id.values()
                if key == c["id"].casefold() or key in {n.casefold() for n in c["names"]}), None)
    if cid is None:
        named = terms_in(data, name)
        cid = next(iter(named), None)
    if cid is None:
        return None
    row = by_id[cid]
    questions = _questions(data)
    return {
        "id": cid, "name": row["name"], "type": row["type"], "definition": row["definition"],
        "other_names": [n for n in row["names"] if n != row["name"]],
        "broader": [{"id": b, "name": by_id[b]["name"]} for b in row["broader"] if b in by_id],
        "narrower": [{"id": n, "name": by_id[n]["name"]} for n in narrower(data, cid)],
        "questions": [{"id": q["id"], "question": q["question"]} for q in data.get("questions", [])
                      if q["id"] in term_questions(data, cid) and q["id"] in questions],
    }


def _claim_row(c: dict, stance: str | None = None) -> dict[str, Any]:
    row = {"id": c["id"], "statement": c["statement"],
           "speaker": (c.get("speaker") or {}).get("name", "") or "unattributed",
           "source": (c.get("source") or {}).get("title", ""), "link": c.get("link", "")}
    if stance:
        row["stance"] = stance
    if c.get("same_as"):
        row["same_as"] = c["same_as"]
    return row


def read_question(data: dict, qid: str) -> dict[str, Any] | None:
    """One public question with its claims grouped by stance, what it depends on and what depends on it.

    None when there is no public question with that id.
    """
    questions = _questions(data)
    q = questions.get(qid)
    if q is None:
        return None
    themes = _themes(data)
    claims = _claims(data)
    answers = {stance: [_claim_row(claims[cid]) for cid in ids if cid in claims]
               for stance, ids in q["answers"].items()}
    return {
        **_brief(q, themes),
        "state": q["state"],
        "rank_reasons": q["rank"]["reasons"],
        "answers": answers,
        "depends_on": [{**d, "question": questions[d["id"]]["question"]} for d in q["depends_on"]
                       if d["id"] in questions],
        "dependents": [{"id": d, "question": questions[d]["question"]} for d in q["dependents"] if d in questions],
    }


def question_dependencies(data: dict, qid: str) -> dict[str, Any] | None:
    """What to answer before a question (all the way down, in reading order) and every question
    that leans on it (directly or not). None when there is no public question with that id."""
    questions = _questions(data)
    if qid not in questions:
        return None

    before: list[str] = []
    seen: set[str] = {qid}

    def visit(cur: str) -> None:  # depth first, so a question comes after what it needs
        for d in questions[cur]["depends_on"]:
            nxt = d["id"]
            if nxt in questions and nxt not in seen:
                seen.add(nxt)
                visit(nxt)
                before.append(nxt)

    visit(qid)

    after: list[str] = []
    queue = list(questions[qid]["dependents"])
    found: set[str] = {qid}
    while queue:
        cur = queue.pop(0)
        if cur in found or cur not in questions:
            continue
        found.add(cur)
        after.append(cur)
        queue.extend(questions[cur]["dependents"])

    def row(i: str) -> dict[str, str]:
        return {"id": i, "question": questions[i]["question"]}

    return {"id": qid, "question": questions[qid]["question"],
            "read_first": [row(i) for i in before], "leaned_on_by": [row(i) for i in after]}


def similar_claims(data: dict, text: str, limit: int = 5) -> list[dict[str, Any]]:
    """Public claims sharing the most words with the text, best first, with the questions they answer."""
    want = words(text)
    if not want:
        return []
    questions = _questions(data)
    scored = []
    for c in data.get("claims", []):
        have = words(c["statement"])
        hits = want & have
        if not hits:
            continue
        # Share of the text's words the claim covers, so a long claim does not win on length alone.
        scored.append((-len(hits) / len(want), -len(hits), c["id"], c, sorted(hits)))
    scored.sort(key=lambda s: s[:3])
    out = []
    for _, _, _, c, matched in scored[:limit]:
        out.append({**_claim_row(c), "matched_words": matched,
                    "answers": [{"question_id": a["question"], "question": questions[a["question"]]["question"],
                                 "stance": a["stance"]} for a in c["answers"] if a["question"] in questions]})
    return out
