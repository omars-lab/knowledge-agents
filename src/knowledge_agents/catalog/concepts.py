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
            out.append(("label-clash", f"'{text}' is in both {seen[fold]} and {key}",
                        "keep each name in one field only (SKOS S13)"))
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
