"""Concept notes (vault/concepts/c-<slug>.md): the glossary of key names and ideas.

Shaped after SKOS: one shown `name`, other names in `aliases`, matched-only names in
`hidden_aliases`, parents in `broader`, sideways links in `related`. The design, and the reason
for each rule here, is in docs/research/concepts-design.md.
"""

from __future__ import annotations

import re
from typing import Any, Iterable

from knowledge_agents.catalog import graph

# The closed list of types, each with its mark colour (light, dark). Adding a type is a code
# change, so a model can never invent one.
TYPES: dict[str, tuple[str, str]] = {
    "model": ("#dbe7ff", "#22355c"),
    "org": ("#ffe3cc", "#5c3a1e"),
    "product": ("#e6dcff", "#3e3166"),
    "method": ("#d6f5e3", "#1e4d34"),
    "task": ("#fff1b8", "#5a4b12"),
    "benchmark": ("#ffd9e0", "#5c2430"),
    "metric": ("#d4f1f4", "#1b4a50"),
    "hardware": ("#e8e8e8", "#3d3d3d"),
    "policy": ("#f5e0c8", "#55402a"),
    "term": ("#eef3d2", "#424a1f"),
}
MATCH_CASE = {"exact", "any"}
CONCEPT_STATE = {"proposed", "accepted"}
WIKIDATA_RE = re.compile(r"^Q[0-9]+$")
LIST_FIELDS = ("aliases", "hidden_aliases", "ambiguous", "broader", "related")
MAX_SHORT = 3  # a name this short, matched ignoring case, catches everyday words

# Everyday words of the field that would mark half of every page. Compared ignoring case.
STOPWORDS = {
    "ai", "agent", "agents", "model", "models", "llm", "llms", "data", "eval", "evals", "test",
    "tests", "task", "tasks", "tool", "tools", "system", "systems", "chat", "chatbot", "code",
    "context", "prompt", "prompts", "reasoning", "training", "work", "cost", "scale", "benchmark",
    "benchmarks", "human", "loop", "retrieval", "search", "memory", "local", "small", "large",
}


def labels(meta: dict[str, Any]) -> list[tuple[str, str]]:
    """Every name a concept (or speaker) goes by, as (text, field)."""
    out: list[tuple[str, str]] = []
    if isinstance(meta.get("name"), str) and meta["name"].strip():
        out.append((meta["name"].strip(), "name"))
    for key in ("aliases", "hidden_aliases"):
        for value in meta.get(key) or []:
            if isinstance(value, str) and value.strip():
                out.append((value.strip(), key))
    return out


def ids(meta: dict[str, Any], key: str) -> list[str]:
    value = meta.get(key) or []
    return [str(v) for v in value] if isinstance(value, list) else []


def mostly_capitals(text: str) -> bool:
    letters = [c for c in text if c.isalpha()]
    return bool(letters) and sum(c.isupper() for c in letters) * 2 > len(letters)


def note_problems(meta: dict[str, Any]) -> list[tuple[str, str, str]]:
    """The rules on one concept's own fields, as (rule, message, fix)."""
    out: list[tuple[str, str, str]] = []
    for key in ("name", "definition"):
        if not isinstance(meta.get(key), str) or not meta[key].strip():
            out.append(("field", f"{key} is missing", f"set {key}"))
    if meta.get("type") not in TYPES:
        out.append(("field", f"type is '{meta.get('type')}'", f"use one of {sorted(TYPES)}"))
    if meta.get("match_case", "exact") not in MATCH_CASE:
        out.append(("field", f"match_case is '{meta.get('match_case')}'", f"use one of {sorted(MATCH_CASE)}"))
    if meta.get("state") not in CONCEPT_STATE:
        out.append(("field", f"state is '{meta.get('state')}'", f"use one of {sorted(CONCEPT_STATE)}"))
    for key in LIST_FIELDS:
        value = meta.get(key)
        if value is not None and (not isinstance(value, list) or not all(isinstance(v, str) and v.strip() for v in value)):
            out.append(("field", f"{key} is {value!r}", f"write {key} as a list of strings, or []"))
    wd = meta.get("wikidata")
    if wd is not None and not WIKIDATA_RE.match(str(wd)):
        out.append(("wikidata", f"wikidata is '{wd}'", "use a Q-number such as Q42, or null"))

    seen: dict[str, str] = {}
    for text, key in labels(meta):
        fold = text.casefold()
        if fold in seen:
            where = f"twice in {key}" if seen[fold] == key else f"in both {seen[fold]} and {key}"
            out.append(("label-clash", f"'{text}' is {where} (names count as one whatever their case)",
                        "keep each name once, in one field only (SKOS S13)"))
        seen.setdefault(fold, key)
        if fold in STOPWORDS:
            out.append(("concept-stopword", f"'{text}' is an everyday word of the field",
                        "use a more specific name, e.g. 'coding agent' instead of 'agent'"))
        if meta.get("match_case") == "any" and (len(text) <= MAX_SHORT or mostly_capitals(text)):
            out.append(("concept-short-name", f"'{text}' is short or mostly capitals, and match_case is any",
                        "set match_case: exact, or move the name to ambiguous"))
    for text in ids(meta, "ambiguous"):
        if text.casefold() not in seen:
            out.append(("field", f"ambiguous name '{text}' is not one of the concept's names",
                        "add it to aliases, or drop it from ambiguous"))
    return out


# --- Finding mentions -------------------------------------------------------------------------

GENERATED_RE = re.compile(r"<!-- catalog:generated:start.*?<!-- catalog:generated:end -->", re.S)
# Inline spans never searched: code, wikilinks, markdown links and bare urls.
SKIP_SPAN_RE = re.compile(r"`[^`]*`|\[\[[^\]]*\]\]|\[[^\]]*\]\([^)]*\)|https?://\S+")
TEXT_FIELDS = ("question", "statement", "title", "definition")


def prose(note: Any) -> str:
    """The text of a note a reader reads as prose: its sentence fields and its body, without the
    generated block, headings, tables, code blocks, links and code spans."""
    parts = [str(note.meta[k]) for k in TEXT_FIELDS if isinstance(note.meta.get(k), str)]
    fenced = False
    for line in GENERATED_RE.sub("", note.body).splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced or line.lstrip().startswith(("#", "|")):
            continue
        parts.append(line)
    return SKIP_SPAN_RE.sub(" ", "\n".join(parts))


def name_pattern(text: str, flags: int = 0) -> re.Pattern[str]:
    """Whole words only. `-`, `.` and `@` count as part of a name, so "GPT-4" and "pass@k" stay
    whole, but a full stop ending a sentence does not. A space in a name matches any run of
    spaces or a line break, so a name wrapped across two lines is still found."""
    words = r"\s+".join(re.escape(w) for w in text.split())
    return re.compile(r"(?<![\w.@-])" + words + r"(?![\w@-]|\.\w)", flags)


def matchers(concepts: Iterable[Any]) -> list[tuple[re.Pattern[str], str]]:
    """(pattern, concept id) for every name that may be matched, longest name first. A name
    listed under ambiguous is left out: it is only marked through concepts_add on a note."""
    out: list[tuple[int, str, re.Pattern[str], str]] = []
    for c in concepts:
        skip = {a.casefold() for a in ids(c.meta, "ambiguous")}
        flags = re.IGNORECASE if c.meta.get("match_case") == "any" else 0
        for text, _ in labels(c.meta):
            if text.casefold() in skip:
                continue
            out.append((len(text), text, name_pattern(text, flags), c.id))
    out.sort(key=lambda m: (-m[0], m[1]))
    return [(p, cid) for _, _, p, cid in out]


def find(text: str, found: list[tuple[re.Pattern[str], str]]) -> dict[str, str]:
    """concept id -> the first words that named it. A longer name wins over a shorter one
    inside it ("small language model" over "language model")."""
    taken: list[tuple[int, int]] = []
    hits: dict[str, tuple[int, str]] = {}
    for pattern, cid in found:
        for m in pattern.finditer(text):
            if any(m.start() < e and s < m.end() for s, e in taken):
                continue
            taken.append((m.start(), m.end()))
            if cid not in hits or m.start() < hits[cid][0]:
                hits[cid] = (m.start(), m.group(0))
    return {cid: words for cid, (_, words) in sorted(hits.items(), key=lambda h: h[1][0])}


def overrides(meta: dict[str, Any]) -> tuple[list[dict[str, Any]], list[str]]:
    add = meta.get("concepts_add") or []
    return (add if isinstance(add, list) else []), ids(meta, "concepts_skip")


def mentions(notes: Iterable[Any], concepts: Iterable[Any]) -> dict[str, dict[str, str]]:
    """note id -> {concept id: words that named it}, for every note but the concepts themselves.
    Only the concepts passed in can appear, so a caller that passes public accepted concepts can
    never get a private or proposed one back, even through concepts_add."""
    concepts = list(concepts)
    known = {c.id for c in concepts}
    found = matchers(concepts)
    out: dict[str, dict[str, str]] = {}
    for note in notes:
        if note.kind == "concept":
            continue
        hits = find(prose(note), found)
        add, skip = overrides(note.meta)
        for entry in add:
            if isinstance(entry, dict) and str(entry.get("id")) in known and entry.get("text"):
                hits.setdefault(str(entry["id"]), str(entry["text"]))
        for cid in skip:
            hits.pop(cid, None)
        if hits:
            out[note.id] = hits
    return out


def override_problems(note: Any) -> list[tuple[str, str, str]]:
    """concepts_add must be a list of {id, text} whose text is really in the note."""
    out: list[tuple[str, str, str]] = []
    add = note.meta.get("concepts_add")
    if add is not None and not isinstance(add, list):
        return [("field", f"concepts_add is {add!r}", "write concepts_add as a list of {id, text}")]
    text = prose(note)
    for entry in add or []:
        if not isinstance(entry, dict) or not entry.get("id") or not entry.get("text"):
            out.append(("field", f"concepts_add entry {entry!r} needs id and text", "write it as {id: c-..., text: ...}"))
        elif not name_pattern(str(entry["text"])).search(text):
            out.append(("concept-text", f"concepts_add text '{entry['text']}' is not in the note's prose",
                        "copy the words exactly as they appear in the note"))
    skip = note.meta.get("concepts_skip")
    if skip is not None and not isinstance(skip, list):
        out.append(("field", f"concepts_skip is {skip!r}", "write concepts_skip as a list of concept ids"))
    return out


def _ancestors(start: str, broader: dict[str, list[str]]) -> set[str]:
    out: set[str] = set()
    todo = list(broader.get(start, []))
    while todo:
        cur = todo.pop()
        if cur in out:
            continue
        out.add(cur)
        todo.extend(broader.get(cur, []))
    return out


def vault_problems(concepts: Iterable[Any], speakers: Iterable[Any]) -> list[tuple[str, str, str, str]]:
    """Rules across all concepts, as (path, rule, message, fix). Takes vault Notes."""
    concepts = list(concepts)
    out: list[tuple[str, str, str, str]] = []

    owners: dict[str, list[tuple[Any, str]]] = {}
    for note in [*concepts, *speakers]:
        for text, _ in labels(note.meta):
            owners.setdefault(text.casefold(), [])
            if all(o.id != note.id for o, _ in owners[text.casefold()]):
                owners[text.casefold()].append((note, text))
    for fold, holders in sorted(owners.items()):
        if len(holders) < 2:
            continue
        if any(fold in {a.casefold() for a in ids(n.meta, "ambiguous")} for n, _ in holders):
            continue
        first, text = holders[0]
        others = ", ".join(n.id for n, _ in holders[1:])
        out.append((first.path, "label-clash", f"'{text}' is a name of {first.id} and of {others}",
                    "rename one, or list the name under ambiguous in one of them"))

    broader = {c.id: ids(c.meta, "broader") for c in concepts}
    cycle = graph.find_cycle(broader)
    if cycle:
        first = next(c for c in concepts if c.id == cycle[0])
        out.append((first.path, "cycle", "concepts are broader than each other in a loop: " + " -> ".join(cycle),
                    "remove one broader link in that loop"))
        return out
    for c in concepts:
        up = _ancestors(c.id, broader)
        for other in ids(c.meta, "related"):
            if other in up or c.id in _ancestors(other, broader):
                out.append((c.path, "concept-related", f"related '{other}' is already above or below it through broader",
                            "drop the related link; broader already connects them (SKOS S27)"))
    return out
