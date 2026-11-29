"""The generated sections: written by `make vault-build`, checked by `make vault-check`.

Each note has at most one generated block, between START and END. Everything outside the
markers is hand-written and never touched.
"""

from __future__ import annotations

from pathlib import Path

from knowledge_agents.catalog import graph
from knowledge_agents.catalog.derive import STANCES, Derived, derive
from knowledge_agents.catalog.vault import Note, Vault

START = "<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->"
END = "<!-- catalog:generated:end -->"
STANCE_TITLES = {"agrees": "Agrees", "disagrees": "Disagrees", "nuance": "Adds nuance"}
INDEX_TOP = 25


def question_block(note: Note, d: Derived) -> str:
    lines = ["## Answers", ""]
    answers = d.answers.get(note.id, [])
    if not answers:
        lines.append("_No claims answer this yet._")
    for stance in STANCES:
        group = [a for a in answers if a.stance == stance]
        if not group:
            continue
        lines += [f"### {STANCE_TITLES[stance]}", ""]
        lines += [f"- [[{a.claim_id}]] {a.statement} ({a.speaker})" for a in group]
        lines.append("")
    if lines[-1] != "":
        lines.append("")
    lines += ["## Depended on by", ""]
    deps = d.dependents.get(note.id, [])
    lines += [f"- [[{q}]]" for q in deps] or ["_Nothing depends on this yet._"]
    rank = d.ranks[note.id]
    lines += ["", "## Rank", "", f"Score **{rank.score:g}**: " + "; ".join(rank.reasons) + "."]
    return "\n".join(lines)


def theme_block(note: Note, vault: Vault, d: Derived) -> str:
    members = [q.id for q in vault.of_kind("question", public_only=True) if q.meta.get("theme") == note.id]
    if not members:
        return "## Reading order\n\n_No questions in this theme yet._"
    score = {q: d.ranks[q].score for q in members}
    order = graph.reading_order(members, d.edges, score)
    lines = ["## Reading order", ""]
    for i, qid in enumerate(order, 1):
        lines.append(f"{i}. [[{qid}]] {vault.notes[qid].meta.get('question', '')}")
    lines += ["", "## How they depend on each other", "", "```mermaid", "graph TD"]
    for qid in order:
        lines.append(f"  {qid.replace('-', '_')}[\"{qid}\"]")
    for qid in order:
        for dep in d.edges.get(qid, []):
            if dep in score:
                lines.append(f"  {dep.replace('-', '_')} --> {qid.replace('-', '_')}")
    lines.append("```")
    return "\n".join(lines)


def index_block(vault: Vault, d: Derived) -> str:
    questions = vault.of_kind("question", public_only=True)
    ranked = sorted(questions, key=lambda q: (-d.ranks[q.id].score, q.id))[:INDEX_TOP]
    if not ranked:
        return "_No questions yet._"
    lines = ["| Rank | Question | Score | Why |", "|---|---|---|---|"]
    for i, q in enumerate(ranked, 1):
        r = d.ranks[q.id]
        lines.append(f"| {i} | [[{q.id}]] {q.meta.get('question', '')} | {r.score:g} | {'; '.join(r.reasons)} |")
    return "\n".join(lines)


def with_block(text: str, block: str) -> str:
    """Put block between the markers, replacing any existing block, or append it."""
    wrapped = f"{START}\n{block}\n{END}"
    if START in text and END in text:
        head = text[: text.index(START)]
        tail = text[text.index(END) + len(END) :]
        return head + wrapped + tail
    return text.rstrip("\n") + "\n\n" + wrapped + "\n"


def expected_texts(vault: Vault) -> dict[str, str]:
    """Vault-relative path -> what the file should hold once its block is current.
    Private notes get no generated block: what a reader sees is built from public notes only."""
    d = derive(vault)
    out: dict[str, str] = {}
    for note in vault.notes.values():
        if not note.public:
            continue
        if note.kind == "question":
            out[note.path] = with_block(note.text, question_block(note, d))
        elif note.kind == "theme":
            out[note.path] = with_block(note.text, theme_block(note, vault, d))
    if "index.md" in vault.pages:
        out["index.md"] = with_block(vault.pages["index.md"], index_block(vault, d))
    return out


def stale(vault: Vault) -> list[str]:
    """Paths whose generated block is not current."""
    current = {n.path: n.text for n in vault.notes.values()} | vault.pages
    return sorted(p for p, want in expected_texts(vault).items() if current.get(p) != want)


def write(vault: Vault) -> list[str]:
    """Rewrite stale generated blocks on disk; return the paths changed."""
    changed = stale(vault)
    wanted = expected_texts(vault)
    for rel in changed:
        Path(vault.root, rel).write_text(wanted[rel], encoding="utf-8")
    return changed
