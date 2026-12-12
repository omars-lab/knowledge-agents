"""The generated sections: written by `make vault-build`, checked by `make vault-check`.

Each note has at most one generated block, between START and END. Everything outside the
markers is hand-written and never touched.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from knowledge_agents.catalog import concepts, graph, suggestions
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
    trend = disc.trend()
    if trend:
        before, pairs, word = trend
        counts = ", ".join(f"{SITES.get(s, s)} {a} → {b}" for s, (a, b) in pairs.items())
        lines.append(f"- **Over time:** {word} since {before.researched_at}, by each site's own match "
                     f"count for the same search terms: {counts}.")
    places = disc.top_where(4)
    if places:
        lines.append("- **Where it comes up most:** " + ", ".join(f"{w} ({n})" for w, n in places) + ".")
    roles = disc.by_role()
    if disc.links:
        lines.append("- **What the links do:** " + ", ".join(
            f"{roles.get(r, 0)} {ROLE_VERBS[r]}" for r in ROLES) + ".")
    missing = [f"{SITES.get(s, s)} ({disc.sites[s].get('reason', 'no reason given')})"
               for s in disc.couldnt_check() if s not in NOT_SEARCHABLE]
    if missing:
        lines.append("- **Couldn't check:** " + "; ".join(missing) + ".")
    skipped = [f"{SITES[s]} ({why})" for s, why in NOT_SEARCHABLE.items()
               if disc.sites.get(s, {}).get("status") != "ok"]
    if skipped:
        lines.append("- **Not searched:** " + "; ".join(skipped) + ".")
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


@dataclass
class Mentions:
    """Concept mentions, from public notes only.
    shown: public accepted concepts only, for anything a site reader sees (Concepts lines, the
    glossary). preview: every public concept, so a proposed one can be judged on its concept note
    and on review.md, neither of which reaches the site."""

    shown: dict[str, dict[str, str]]
    preview: dict[str, dict[str, str]]
    concepts: dict[str, Note]


def find_mentions(vault: Vault) -> Mentions:
    public = vault.of_kind("concept", public_only=True)
    notes = [n for n in vault.notes.values() if n.public and n.kind != "concept"]
    accepted = [c for c in public if c.meta.get("state") == "accepted"]
    return Mentions(shown=concepts.mentions(notes, accepted), preview=concepts.mentions(notes, public),
                    concepts={c.id: c for c in public})


def concepts_line(hits: dict[str, str], m: Mentions) -> list[str]:
    if not hits:
        return []
    parts = [f"[[{cid}|{words}]] ({m.concepts[cid].meta.get('type')})" for cid, words in hits.items()]
    return ["**Concepts:** " + " · ".join(parts), ""]


def mentioned_by(cid: str, hits: dict[str, dict[str, str]]) -> list[str]:
    return sorted(nid for nid, found in hits.items() if cid in found)


def concept_block(note: Note, vault: Vault, m: Mentions) -> str:
    lines = ["## Mentioned in", ""]
    if note.meta.get("state") != "accepted":
        lines += ["_Proposed: these are the notes it would mark once accepted._", ""]
    found = mentioned_by(note.id, m.preview)
    order = {"question": 0, "claim": 1}
    for nid in sorted(found, key=lambda n: (order.get(vault.notes[n].kind, 2), n)):
        lines.append(f"- [[{nid}]] ({vault.notes[nid].kind}, as \"{m.preview[nid][note.id]}\")")
    if not found:
        lines.append("_No public note mentions it yet._")
    narrower = sorted(c.id for c in m.concepts.values() if note.id in concepts.ids(c.meta, "broader"))
    lines += ["", "## Narrower", ""]
    lines += [f"- [[{c}]] {m.concepts[c].meta.get('name', '')}" for c in narrower] or ["_None._"]
    return "\n".join(lines)


def by_type(notes: list[Note]) -> list[tuple[str, list[Note]]]:
    groups = []
    for kind in concepts.TYPES:
        members = sorted((c for c in notes if c.meta.get("type") == kind),
                         key=lambda c: str(c.meta.get("name", "")).casefold())
        if members:
            groups.append((kind, members))
    return groups


def glossary_block(m: Mentions) -> str:
    accepted = [c for c in m.concepts.values() if c.meta.get("state") == "accepted"]
    if not accepted:
        return "_No accepted concepts yet. Proposed ones wait on the review page._"
    lines: list[str] = []
    for kind, members in by_type(accepted):
        lines += [f"## {kind.capitalize()}", ""]
        for c in members:
            aliases = concepts.ids(c.meta, "aliases")
            also = f" (also {', '.join(aliases)})" if aliases else ""
            n = len(mentioned_by(c.id, m.shown))
            lines.append(f"- **[[{c.id}|{c.meta.get('name')}]]**{also}: {c.meta.get('definition', '')} "
                         f"Mentioned in {n} note{'s' if n != 1 else ''}.")
        lines.append("")
    return "\n".join(lines).rstrip()


def review_block(m: Mentions) -> str:
    proposed = [c for c in m.concepts.values() if c.meta.get("state") != "accepted"]
    lines = ["## Concepts waiting for review", ""]
    if not proposed:
        return "\n".join(lines + ["_Nothing waiting._"])
    lines += ["Set `state: accepted` on a concept to mark it on question pages and put it in the "
              "glossary. Merge one into another by moving its names into the other's `aliases`.", ""]
    for kind, members in by_type(proposed):
        lines += [f"### {kind.capitalize()}", ""]
        for c in members:
            n = len(mentioned_by(c.id, m.preview))
            lines.append(f"- [[{c.id}]] **{c.meta.get('name')}**: {c.meta.get('definition', '')} "
                         f"Would mark {n} note{'s' if n != 1 else ''}.")
        lines.append("")
    return "\n".join(lines).rstrip()


def question_block(note: Note, d: Derived, m: Mentions | None = None) -> str:
    lines = glance_block(note, d) + [""]
    if m is not None:
        lines += concepts_line(m.shown.get(note.id, {}), m)
    lines += ["## Answers", ""]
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
    m = find_mentions(vault)
    out: dict[str, str] = {}
    for note in vault.notes.values():
        if not note.public:
            continue
        if note.kind == "question":
            out[note.path] = with_block(note.text, question_block(note, d, m))
        elif note.kind == "theme":
            out[note.path] = with_block(note.text, theme_block(note, vault, d))
        elif note.kind == "concept":
            out[note.path] = with_block(note.text, concept_block(note, vault, m))
        elif note.kind == "claim":
            line = "\n".join(concepts_line(m.shown.get(note.id, {}), m)).rstrip()
            if line or START in note.text:  # no empty block on a claim that never had one
                out[note.path] = with_block(note.text, line)
    if "index.md" in vault.pages:
        out["index.md"] = with_block(vault.pages["index.md"], index_block(vault, d))
    if "glossary.md" in vault.pages:
        out["glossary.md"] = with_block(vault.pages["glossary.md"], glossary_block(m))
    if "review.md" in vault.pages:
        out["review.md"] = with_block(vault.pages["review.md"],
                                      suggestions.review_block(vault) + "\n\n" + review_block(m))
    return out


def concept_counts(vault: Vault) -> dict[str, int]:
    """concept id -> how many public notes its names are found in, whatever its state; for the
    build log, so a concept that matches nothing is seen."""
    m = find_mentions(vault)
    return {cid: len(mentioned_by(cid, m.preview)) for cid in sorted(m.concepts)}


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
