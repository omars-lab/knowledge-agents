"""The "answer this one first" links between questions: cycles and reading order."""

from __future__ import annotations

from typing import Iterable, Mapping


def depends_on(meta: Mapping) -> list[str]:
    """Question ids a question depends on, from `depends_on: [{id, reason}]`."""
    out = []
    for item in meta.get("depends_on") or []:
        if isinstance(item, dict) and item.get("id"):
            out.append(str(item["id"]))
    return out


def find_cycle(edges: Mapping[str, Iterable[str]]) -> list[str] | None:
    """Return one cycle as [a, b, ..., a], or None. Edges point from a question to what it
    depends on. Targets missing from `edges` are ignored (the checker reports them separately)."""
    WHITE, GREY, BLACK = 0, 1, 2
    colour = {n: WHITE for n in edges}
    stack: list[str] = []

    def visit(node: str) -> list[str] | None:
        colour[node] = GREY
        stack.append(node)
        for nxt in sorted(edges.get(node, ())):
            if nxt not in colour:
                continue
            if colour[nxt] == GREY:
                return stack[stack.index(nxt) :] + [nxt]
            if colour[nxt] == WHITE:
                found = visit(nxt)
                if found:
                    return found
        stack.pop()
        colour[node] = BLACK
        return None

    for node in sorted(edges):
        if colour[node] == WHITE:
            found = visit(node)
            if found:
                return found
    return None


def reading_order(nodes: Iterable[str], edges: Mapping[str, Iterable[str]], score: Mapping[str, float]) -> list[str]:
    """Order nodes so each comes after what it depends on (within the set); among those ready,
    the higher score first, then by id. Assumes no cycle (check with find_cycle first)."""
    members = set(nodes)
    deps = {n: {d for d in edges.get(n, ()) if d in members} for n in members}
    order: list[str] = []
    done: set[str] = set()
    while len(order) < len(members):
        ready = [n for n in members if n not in done and deps[n] <= done]
        if not ready:
            raise ValueError("cycle among questions; run find_cycle to name it")
        ready.sort(key=lambda n: (-score.get(n, 0.0), n))
        order.append(ready[0])
        done.add(ready[0])
    return order


def dependents(edges: Mapping[str, Iterable[str]]) -> dict[str, list[str]]:
    """Reverse the edges: for each question, the questions that depend on it."""
    rev: dict[str, list[str]] = {n: [] for n in edges}
    for src, targets in edges.items():
        for t in targets:
            rev.setdefault(t, []).append(src)
    return {k: sorted(v) for k, v in rev.items()}
