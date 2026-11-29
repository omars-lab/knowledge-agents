"""The generated sections: written by `make vault-build`, checked by `make vault-check`.

Each note has at most one generated block, between START and END. Everything outside the
markers is hand-written and never touched.
"""

from __future__ import annotations

from pathlib import Path

from knowledge_agents.catalog import graph
from knowledge_agents.catalog.derive import STANCES, Derived, derive
from knowledge_agents.catalog.discussion import ENGAGEMENT, NOT_SEARCHABLE, ROLE_TITLES, ROLES, SITES
from knowledge_agents.catalog.vault import Note, Vault

START = "<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->"
END = "<!-- catalog:generated:end -->"
STANCE_TITLES = {"agrees": "Agrees", "disagrees": "Disagrees", "nuance": "Adds nuance"}
INDEX_TOP = 25


def ordinal(n: int) -> str:
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def research_command(qid: str) -> str:
    return f"`/research-questions {qid}`"


def glance_block(note: Note, d: Derived) -> list[str]:
    """How much the question matters, in a few lines: rank and why, who answers it here, and how
    much it comes up on the web. Unknowns say so; a site that couldn't be searched is never 0."""
    order = sorted(d.ranks, key=lambda q: (-d.ranks[q].score, q))
    rank = d.ranks[note.id]
    lines = ["## At a glance", "",
             f"- **Rank {ordinal(order.index(note.id) + 1)} of {len(order)}** (score {rank.score:g}): "
             + "; ".join(rank.reasons) + "."]
    speakers = sorted({a.speaker for a in d.answers.get(note.id, []) if a.speaker != "unattributed"})
    if speakers:
        lines.append(f"- **Answered here by** {len(speakers)} speaker{'s' if len(speakers) != 1 else ''}: "
                     + ", ".join(f"[[{s}]]" for s in speakers) + ".")
    else:
        lines.append("- **Answered here by** nobody yet: no claim in our sources answers it.")
    disc = d.discussions.get(note.id)
    if disc is None:
        lines.append(f"- **On the web:** not researched yet. Run {research_command(note.id)}.")
        return lines
    by_site = disc.by_site()
    found = ", ".join(f"{SITES.get(s, s)} {by_site.get(s, 0)}" for s in disc.checked())
    first, last = disc.seen()
    when = f" First seen {first:%b %Y}, last seen {last:%b %Y}." if first else ""
    lines.append(f"- **On the web** (checked {disc.researched_at}): {len(disc.links)} relevant "
                 f"link{'s' if len(disc.links) != 1 else ''}: {found}.{when}")
    places = disc.top_where(4)
    if places:
        lines.append("- **Where it comes up most:** " + ", ".join(f"{w} ({n})" for w, n in places) + ".")
    roles = disc.by_role()
    if disc.links:
        lines.append("- **What the links do:** " + ", ".join(
            f"{roles.get(r, 0)} {ROLE_VERBS[r]}" for r in ROLES) + ".")
    missing = [f"{SITES.get(s, s)} ({disc.sites[s].get('reason', 'no reason given')})" for s in disc.couldnt_check()]
    missing += [f"{SITES[s]} ({why})" for s, why in NOT_SEARCHABLE.items() if s not in disc.sites]
    if missing:
        lines.append("- **Couldn't check:** " + "; ".join(missing) + ".")
    return lines


ROLE_VERBS = {"asks": "ask it", "discusses": "discuss it", "answers": "answer it"}
LINKS_PER_ROLE = 8


def web_block(note: Note, d: Derived) -> list[str]:
    disc = d.discussions.get(note.id)
    if disc is None or not disc.links:
        return []
    lines = ["", "## Where it's discussed on the web", "",
             f"Searched {disc.researched_at} for: " + ", ".join(f'"{t}"' for t in disc.search_terms) + "."]
    for role in ROLES:
        group = sorted((link for link in disc.links if link.role == role),
                       key=lambda link: (-(link.engagement or 0), link.url))
        if not group:
            continue
        lines += ["", f"### {ROLE_TITLES[role]}", ""]
        for link in group[:LINKS_PER_ROLE]:
            bits = [SITES.get(link.site, link.site)]
            if link.where and link.where != bits[0]:
                bits.append(link.where)
            if link.date:
                bits.append(f"{link.date:%b %Y}")
            if link.engagement is not None and link.site in ENGAGEMENT:
                bits.append(f"{link.engagement:,} {ENGAGEMENT[link.site]}")
            title = link.title.replace("[", "(").replace("]", ")")
            lines.append(f"- [{title}]({link.url}) ({', '.join(bits)})")
        if len(group) > LINKS_PER_ROLE:
            lines.append(f"- and {len(group) - LINKS_PER_ROLE} more in `vault/research/{note.id}.yaml`")
    return lines


def question_block(note: Note, d: Derived) -> str:
    lines = glance_block(note, d) + ["", "## Answers", ""]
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
    lines += web_block(note, d)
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
