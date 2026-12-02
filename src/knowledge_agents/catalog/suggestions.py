"""Suggestions for organising the questions, each waiting for Omar's yes or no.

The organiser (`.claude/skills/organize-questions/`) reads every public question and suggests
changes. Each suggestion is one row in `vault/suggestions.yaml`, with a `decision` of open,
accepted or declined. Nothing changes a question until Omar accepts the row: `apply()` then makes
the change in the vault it is given, and the script does that on a copy first and checks it.

Kinds of suggestion:
- new-question: add a question a source raised that the catalog lacks (`text`, `id`, `theme`,
  `blurb`, `why`, `search_terms`, optional `depends_on` and `asked_by`);
- depends-on: question `question` should be answered after `on`, with a `reason`;
- theme: move question `question` to theme `theme`, with a `reason`;
- merge / split: recorded and shown for review, but applied by hand for now (`apply()` refuses).

A declined row stays in the file, so a later run never suggests the same thing again.
"""

from __future__ import annotations

import re
from datetime import date
from pathlib import Path
from typing import Any

import yaml

from knowledge_agents.catalog import graph
from knowledge_agents.catalog.vault import SUGGESTIONS_FILE, Vault, split_frontmatter

FILE = SUGGESTIONS_FILE
KINDS = ("new-question", "depends-on", "theme", "merge", "split")
DECISIONS = ("open", "accepted", "declined")
APPLIED_BY_HAND = {"merge", "split"}
SID_RE = re.compile(r"^s-\d{3,}$")
QID_RE = re.compile(r"^q-[a-z0-9]+(?:-[a-z0-9]+)*$")
HEADER = ("# Suggestions for organising the questions, written by organize.py; each waits for\n"
          "# Omar's yes or no. Decide with organize.py accept|decline, not by hand.\n")


class SuggestionError(Exception):
    """A suggestion that cannot be written or applied; the message says why and what to do."""


def _text(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""


def norm(text: str) -> str:
    """A question's words, lower case, without punctuation: for spotting repeats."""
    return " ".join(re.sub(r"[^a-z0-9 ]", " ", text.lower()).split())


def key(s: dict[str, Any]) -> tuple[str, ...]:
    """What makes two suggestions the same suggestion, whatever their ids."""
    kind = s.get("kind")
    if kind == "new-question":
        return (kind, norm(_text(s.get("text"))))
    if kind == "depends-on":
        return (kind, str(s.get("question")), str(s.get("on")))
    if kind == "theme":
        return (kind, str(s.get("question")), str(s.get("theme")))
    if kind == "merge":
        return (kind, *sorted(str(q) for q in s.get("questions") or []))
    return (str(kind), str(s.get("question")))


def _public_ids(vault: Vault, kind: str) -> set[str]:
    return {n.id for n in vault.of_kind(kind, public_only=True)}


def problems(s: dict[str, Any], vault: Vault) -> list[str]:
    """What is wrong with one suggestion, judged against the vault as it stands."""
    out: list[str] = []
    kind = s.get("kind")
    questions, themes = _public_ids(vault, "question"), _public_ids(vault, "theme")
    if kind not in KINDS:
        return [f"kind is '{kind}'; use one of {list(KINDS)}"]
    if s.get("decision", "open") not in DECISIONS:
        out.append(f"decision is '{s.get('decision')}'; use one of {list(DECISIONS)}")

    def need_q(field: str) -> None:
        if s.get(field) not in questions:
            out.append(f"{field} '{s.get(field)}' is not a public question")

    if kind == "new-question":
        text = _text(s.get("text"))
        if not text.endswith("?"):
            out.append("text must be the question, ending in '?'")
        qid = str(s.get("id_new", ""))
        if not QID_RE.match(qid):
            out.append(f"id_new '{qid}' must look like q-some-words")
        elif qid in vault.notes and s.get("decision", "open") == "open":
            out.append(f"id_new '{qid}' is already used by a note")
        if s.get("theme") not in themes:
            out.append(f"theme '{s.get('theme')}' is not a public theme")
        for f in ("blurb", "why"):
            if not _text(s.get(f)):
                out.append(f"{f} is missing")
        terms = s.get("search_terms")
        if not isinstance(terms, list) or not terms or not all(_text(t) for t in terms):
            out.append("search_terms must be a list of short phrases")
        for d in s.get("depends_on") or []:
            if not isinstance(d, dict) or d.get("id") not in questions or not _text(d.get("reason")):
                out.append(f"depends_on entry {d!r} needs a public question id and a reason")
        for a in s.get("asked_by") or []:
            if not isinstance(a, dict) or a.get("source") not in vault.notes or not isinstance(a.get("at"), int):
                out.append(f"asked_by entry {a!r} needs a source id in the vault and whole seconds")
        if s.get("decision", "open") == "open":
            same = [q.id for q in vault.of_kind("question") if norm(str(q.meta.get("question", ""))) == norm(text)]
            if same:
                out.append(f"the catalog already asks this as {same[0]}")
    elif kind == "depends-on":
        need_q("question")
        need_q("on")
        if s.get("question") == s.get("on"):
            out.append("a question cannot depend on itself")
        if not _text(s.get("reason")):
            out.append("reason is missing")
        q = vault.notes.get(str(s.get("question")))
        if q is not None and s.get("decision", "open") == "open" and str(s.get("on")) in graph.depends_on(q.meta):
            out.append(f"{q.id} already depends on {s.get('on')}")
    elif kind == "theme":
        need_q("question")
        if s.get("theme") not in themes:
            out.append(f"theme '{s.get('theme')}' is not a public theme")
        if not _text(s.get("reason")):
            out.append("reason is missing")
        q = vault.notes.get(str(s.get("question")))
        if q is not None and s.get("decision", "open") == "open" and q.meta.get("theme") == s.get("theme"):
            out.append(f"{q.id} is already in {s.get('theme')}")
    elif kind == "merge":
        qs = s.get("questions") or []
        if len(qs) < 2 or any(q not in questions for q in qs):
            out.append("questions must list two or more public questions")
        if s.get("into") not in qs:
            out.append("into must be one of the questions being merged")
        if not _text(s.get("reason")):
            out.append("reason is missing")
    elif kind == "split":
        need_q("question")
        parts = s.get("into") or []
        if len(parts) < 2 or not all(_text(p).endswith("?") for p in parts):
            out.append("into must list two or more questions, each ending in '?'")
        if not _text(s.get("reason")):
            out.append("reason is missing")
    return out


def file_problems(vault: Vault) -> list[tuple[str, str]]:
    """(message, fix) for the suggestions file as a whole: ids, repeats, and each row's rules.
    Rows already decided are checked only for shape, since the vault has moved on since."""
    out: list[tuple[str, str]] = []
    data = vault.suggestions
    if data is None:
        return out
    rows = data.get("suggestions")
    if not isinstance(rows, list):
        return [("suggestions must be a list", "write suggestions: [] or re-run organize.py merge")]
    seen_ids: set[str] = set()
    seen_keys: dict[tuple[str, ...], str] = {}
    for s in rows:
        if not isinstance(s, dict):
            out.append((f"row {s!r} is not a mapping", "re-run organize.py merge"))
            continue
        sid = str(s.get("id"))
        if not SID_RE.match(sid) or sid in seen_ids:
            out.append((f"id '{sid}' is missing, malformed or used twice", "ids are s-001, s-002, ... in order"))
        seen_ids.add(sid)
        k = key(s)
        if k in seen_keys:
            out.append((f"{sid} repeats {seen_keys[k]}", f"delete {sid}"))
        seen_keys.setdefault(k, sid)
        if s.get("decision", "open") == "open":
            for p in problems(s, vault):
                out.append((f"{sid}: {p}", "fix the row, or decline it with organize.py decline"))
        elif s.get("decision") not in DECISIONS:
            out.append((f"{sid}: decision is '{s.get('decision')}'", f"use one of {list(DECISIONS)}"))
    return out


def rows(vault: Vault) -> list[dict[str, Any]]:
    data = vault.suggestions or {}
    return [s for s in data.get("suggestions") or [] if isinstance(s, dict)]


def next_id(existing: list[dict[str, Any]]) -> int:
    nums = [int(str(s["id"])[2:]) for s in existing if SID_RE.match(str(s.get("id", "")))]
    return max(nums, default=0) + 1


def merge(vault: Vault, new: list[dict[str, Any]], today: date) -> tuple[list[dict[str, Any]], list[str]]:
    """Check the organiser's suggestions and give them ids. Returns (rows to add, refusals).
    A suggestion that repeats any row already in the file, open, accepted or declined, is refused."""
    have = rows(vault)
    known = {key(s): str(s.get("id")) for s in have}
    added: list[dict[str, Any]] = []
    refused: list[str] = []
    n = next_id(have)
    for s in new:
        if not isinstance(s, dict):
            refused.append(f"{s!r}: not a mapping")
            continue
        s = {k: v for k, v in s.items() if k not in ("id", "decision", "suggested_at", "decided_at")}
        k = key(s)
        label = f"{s.get('kind')} {s.get('question') or s.get('text') or s.get('questions')}"
        if k in known:
            refused.append(f"{label}: repeats {known[k]}")
            continue
        found = problems(s, vault)
        if found:
            refused.append(f"{label}: " + "; ".join(found))
            continue
        if s["kind"] == "new-question" and s["id_new"] in {r.get("id_new") for r in have + added}:
            refused.append(f"{label}: id_new {s['id_new']} is already taken by another suggestion")
            continue
        row = {"id": f"s-{n:03d}", "kind": s["kind"], "decision": "open", "suggested_at": today.isoformat()}
        row.update({k: v for k, v in s.items() if k != "kind"})
        added.append(row)
        known[k] = row["id"]
        n += 1
    return added, refused


def dump(all_rows: list[dict[str, Any]]) -> str:
    body = yaml.safe_dump({"suggestions": all_rows}, sort_keys=False, allow_unicode=True, width=100)
    return HEADER + body


def write_rows(root: Path, all_rows: list[dict[str, Any]]) -> None:
    Path(root, FILE).write_text(dump(all_rows), encoding="utf-8")


# --- applying one accepted suggestion -----------------------------------------------------------


def _front(text: str) -> tuple[list[str], str]:
    end = text.find("\n---\n", 4)
    return text[4:end].split("\n"), text[end:]


def _flow(item: dict[str, Any]) -> str:
    return yaml.safe_dump(item, default_flow_style=True, width=10_000, sort_keys=False).strip()


def add_dependency(text: str, on: str, reason: str) -> str:
    """The question file with `{id: on, reason}` added to its depends_on list. Only that list's
    lines change; the result is parsed back to prove nothing else moved."""
    before, _ = split_frontmatter(text)
    lines, rest = _front(text)
    entry = "  - " + _flow({"id": on, "reason": reason})
    at = next((i for i, line in enumerate(lines) if line.startswith("depends_on:")), None)
    if at is None:
        lines.append("depends_on:")
        lines.append(entry)
    elif lines[at].strip() in ("depends_on:", "depends_on: []"):
        lines[at] = "depends_on:"
        end = at + 1
        while end < len(lines) and lines[end].startswith("  - "):
            end += 1
        lines.insert(end, entry)
    else:
        raise SuggestionError("depends_on is not a block list; add the entry by hand")
    out = "---\n" + "\n".join(lines) + rest
    after, _ = split_frontmatter(out)
    want = dict(before, depends_on=list(before.get("depends_on") or []) + [{"id": on, "reason": reason}])
    if after != want:
        raise SuggestionError("adding the depends_on line changed more than that list; add it by hand")
    return out


def set_theme(text: str, theme: str) -> str:
    before, _ = split_frontmatter(text)
    lines, rest = _front(text)
    hits = [i for i, line in enumerate(lines) if line.startswith("theme:")]
    if len(hits) != 1:
        raise SuggestionError(f"found {len(hits)} theme lines; move it by hand")
    lines[hits[0]] = f"theme: {theme}"
    out = "---\n" + "\n".join(lines) + rest
    if split_frontmatter(out)[0] != dict(before, theme=theme):
        raise SuggestionError("changing the theme line changed more than the theme; move it by hand")
    return out


def question_note(s: dict[str, Any]) -> str:
    meta = {
        "id": s["id_new"], "question": _text(s["text"]), "theme": s["theme"], "status": "open",
        "state": "proposed", "weight": 0, "depends_on": s.get("depends_on") or [],
        "asked_by": s.get("asked_by") or [], "search_terms": s["search_terms"], "visibility": "public",
    }
    lines = ["---"]
    for k, v in meta.items():
        if isinstance(v, list) and v and isinstance(v[0], dict):
            lines.append(f"{k}:")
            lines += ["  - " + _flow(item) for item in v]
        elif isinstance(v, list):
            lines.append(f"{k}: " + (_flow(v) if v else "[]"))
        else:
            lines.append(yaml.safe_dump({k: v}, width=10_000, allow_unicode=True).strip())
    lines += ["---", "", f"# {_text(s['text'])}", "", _text(s["blurb"]), ""]
    return "\n".join(lines)


def apply(root: Path, vault: Vault, sid: str, today: date) -> list[str]:
    """Make accepted suggestion `sid` in the vault at root and mark it accepted. Returns the
    files written (relative to root). Refuses a suggestion that is not open, that breaks a rule
    now, or that would make a dependency loop with the questions as they now stand."""
    all_rows = rows(vault)
    s = next((r for r in all_rows if r.get("id") == sid), None)
    if s is None:
        raise SuggestionError(f"no suggestion has id '{sid}'; see vault/review.md for the open ones")
    if s.get("decision", "open") != "open":
        raise SuggestionError(f"{sid} is already {s.get('decision')}")
    if s["kind"] in APPLIED_BY_HAND:
        raise SuggestionError(f"a {s['kind']} is not applied by the script yet; make it by hand, "
                              f"then run organize.py decide {sid} --accepted")
    found = problems(s, vault)
    if found:
        raise SuggestionError(f"{sid} no longer fits the vault: " + "; ".join(found))
    written: list[str] = []
    if s["kind"] == "depends-on":
        q = vault.notes[s["question"]]
        edges = {n.id: graph.depends_on(n.meta) for n in vault.of_kind("question")}
        edges[q.id] = edges.get(q.id, []) + [s["on"]]
        loop = graph.find_cycle(edges)
        if loop:
            raise SuggestionError(f"{sid} would make a loop: " + " -> ".join(loop) + "; decline it")
        Path(root, q.path).write_text(add_dependency(q.text, s["on"], _text(s["reason"])), encoding="utf-8")
        written.append(q.path)
    elif s["kind"] == "theme":
        q = vault.notes[s["question"]]
        Path(root, q.path).write_text(set_theme(q.text, s["theme"]), encoding="utf-8")
        written.append(q.path)
    elif s["kind"] == "new-question":
        rel = f"questions/{s['id_new']}.md"
        path = Path(root, rel)
        if path.exists():
            raise SuggestionError(f"{rel} already exists")
        path.write_text(question_note(s), encoding="utf-8")
        written.append(rel)
    s["decision"] = "accepted"
    s["decided_at"] = today.isoformat()
    write_rows(root, all_rows)
    written.append(FILE)
    return written


def decide(root: Path, vault: Vault, sid: str, decision: str, today: date, note: str = "") -> None:
    """Record a decision without changing any question (a decline, or a merge made by hand)."""
    if decision not in ("accepted", "declined"):
        raise SuggestionError(f"decision '{decision}'; use accepted or declined")
    all_rows = rows(vault)
    s = next((r for r in all_rows if r.get("id") == sid), None)
    if s is None:
        raise SuggestionError(f"no suggestion has id '{sid}'")
    if s.get("decision", "open") != "open":
        raise SuggestionError(f"{sid} is already {s.get('decision')}")
    s["decision"] = decision
    s["decided_at"] = today.isoformat()
    if note:
        s["note"] = note
    write_rows(root, all_rows)


def describe(s: dict[str, Any]) -> str:
    """One line for the review page."""
    kind = s["kind"]
    if kind == "new-question":
        return f"**Add a question** to [[{s['theme']}]]: {_text(s['text'])} ({_text(s['why'])})"
    if kind == "depends-on":
        return f"**Answer [[{s['on']}]] before [[{s['question']}]]**: {_text(s['reason'])}"
    if kind == "theme":
        return f"**Move [[{s['question']}]] to [[{s['theme']}]]**: {_text(s['reason'])}"
    if kind == "merge":
        others = ", ".join(f"[[{q}]]" for q in s["questions"] if q != s["into"])
        return f"**Merge {others} into [[{s['into']}]]**: {_text(s['reason'])}"
    parts = "; ".join(_text(p) for p in s.get("into") or [])
    return f"**Split [[{s['question']}]]** into: {parts} ({_text(s['reason'])})"


def review_block(vault: Vault) -> str:
    open_rows = [s for s in rows(vault) if s.get("decision", "open") == "open" and s.get("kind") in KINDS]
    lines = ["## Suggestions for the questions", ""]
    if not open_rows:
        return "\n".join(lines + ["_Nothing waiting._"])
    lines += ["Say yes or no to each with the buttons on http://127.0.0.1:7140/decide (after "
              "`make site-serve`), or in the chat; Claude then runs `make organize-accept S=<id>` or "
              "`make organize-decline S=<id>`. A no is kept, so it is never suggested again.", ""]
    lines += [f"- `{s['id']}` {describe(s)}" for s in open_rows]
    return "\n".join(lines)
