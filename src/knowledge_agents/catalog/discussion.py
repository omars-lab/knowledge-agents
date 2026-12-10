"""How much a question is discussed on the open web, read from `vault/research/<question id>.yaml`.

Those files are written by the research-questions skill's merge step. Nothing here fetches.
Every number comes from stored links, so each one can be traced back to a page and a date.

    question: q-example
    researched_at: 2026-11-28
    search_terms: [llm evals, eval benchmark design]
    sites:
      hackernews: {status: ok, searched: 30, found: 1432}
      reddit: {status: couldnt_check, reason: "HTTP 403 without a login"}
    links:
      - {site: hackernews, url: https://..., title: ..., where: Hacker News, date: 2024-12-09,
         role: discusses, engagement: 228}
    runs:   # earlier runs, oldest first, carried over by each merge
      - {researched_at: 2026-11-01, search_terms: [llm evals, eval benchmark design],
         found: {hackernews: 1310, arxiv: 40}, links: 21}

Only the sites' own match counts (`found`) are compared across runs: the kept links are capped
per search term, so their count can't show a rise.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from typing import Any

from knowledge_agents.catalog.dates import as_date

SITES = {"hackernews": "Hacker News", "reddit": "Reddit", "arxiv": "arXiv", "youtube": "YouTube", "x": "X"}
ENGAGEMENT = {"hackernews": "points", "reddit": "upvotes", "youtube": "views"}  # what `engagement` counts
# Sites left out on purpose. Reddit refuses anonymous search and its API needs a registered app;
# Omar chose to leave it out (2026-12-10). A research file may still hold an old Reddit entry.
NOT_SEARCHABLE = {"x": "X has no open search without a paid API key",
                  "reddit": "Reddit's search needs a registered app, so it is left out"}
ROLES = ("asks", "discusses", "answers")
ROLE_TITLES = {"asks": "Asked", "discusses": "Discussed", "answers": "Answered"}
STATUSES = {"ok", "couldnt_check"}
MAX_TITLE = 140
TREND_STEP = 0.10  # a change in total matches under 10% either way reads as steady


@dataclass(frozen=True)
class Link:
    site: str
    url: str
    title: str
    where: str
    date: date | None
    role: str
    engagement: int | None


@dataclass(frozen=True)
class Run:
    """What one earlier research run found: its date, its terms, and each site's match count."""
    researched_at: date | None
    search_terms: list[str]
    found: dict[str, int]
    links: int


@dataclass
class Discussion:
    question: str
    researched_at: date | None
    search_terms: list[str]
    sites: dict[str, dict[str, Any]]
    links: list[Link] = field(default_factory=list)
    runs: list[Run] = field(default_factory=list)

    def found(self) -> dict[str, int]:
        return found_counts(self.sites)

    def trend(self) -> tuple[Run, dict[str, tuple[int, int]], str] | None:
        """Against the latest earlier run with the same search terms: that run, each site's
        (then, now) match counts for sites counted both times, and rising, falling or steady.
        None when there is no such run or no site to compare."""
        same = [r for r in self.runs if sorted(r.search_terms) == sorted(self.search_terms)
                and r.researched_at and self.researched_at and r.researched_at < self.researched_at]
        if not same:
            return None
        before = max(same, key=lambda r: r.researched_at)
        now = self.found()
        pairs = {s: (before.found[s], now[s]) for s in now if s in before.found}
        if not pairs:
            return None
        then_total, now_total = sum(a for a, _ in pairs.values()), sum(b for _, b in pairs.values())
        if now_total > then_total * (1 + TREND_STEP):
            word = "rising"
        elif now_total < then_total * (1 - TREND_STEP):
            word = "falling"
        else:
            word = "steady"
        return before, pairs, word

    def checked(self) -> list[str]:
        return [s for s, v in self.sites.items() if v.get("status") == "ok"]

    def couldnt_check(self) -> list[str]:
        return [s for s, v in self.sites.items() if v.get("status") != "ok"]

    def by_site(self) -> Counter:
        return Counter(link.site for link in self.links)

    def by_role(self) -> Counter:
        return Counter(link.role for link in self.links)

    def seen(self) -> tuple[date | None, date | None]:
        dates = [link.date for link in self.links if link.date]
        return (min(dates), max(dates)) if dates else (None, None)

    def top_where(self, n: int = 5) -> list[tuple[str, int]]:
        return Counter(link.where for link in self.links if link.where).most_common(n)


def _count(value: Any) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def found_counts(sites: dict[str, Any]) -> dict[str, int]:
    """Each searched site's own match count, for the sites that gave one."""
    out = {}
    for name, info in sites.items():
        if isinstance(info, dict) and info.get("status") == "ok" and _count(info.get("found")) is not None:
            out[str(name)] = info["found"]
    return out


def run_summary(data: dict[str, Any]) -> dict[str, Any]:
    """The facts of one stored run that a later run is compared with, as saved under `runs`."""
    return {"researched_at": data.get("researched_at"), "search_terms": list(data.get("search_terms") or []),
            "found": found_counts(data.get("sites") or {}), "links": len(data.get("links") or [])}


def parse(qid: str, data: dict[str, Any]) -> Discussion:
    links = []
    for item in data.get("links") or []:
        if not isinstance(item, dict):
            continue
        eng = item.get("engagement")
        links.append(Link(
            site=str(item.get("site", "")), url=str(item.get("url", "")), title=str(item.get("title", "")),
            where=str(item.get("where") or ""), date=as_date(item.get("date")), role=str(item.get("role", "")),
            engagement=eng if isinstance(eng, int) and not isinstance(eng, bool) else None,
        ))
    sites = {str(k): (v if isinstance(v, dict) else {}) for k, v in (data.get("sites") or {}).items()}
    terms = [str(t) for t in data.get("search_terms") or []]
    runs = [Run(as_date(r.get("researched_at")), [str(t) for t in r.get("search_terms") or []],
                {str(k): v for k, v in (r.get("found") or {}).items() if _count(v) is not None},
                _count(r.get("links")) or 0)
            for r in data.get("runs") or [] if isinstance(r, dict)]
    return Discussion(qid, as_date(data.get("researched_at")), terms, sites, links, runs)


def problems(qid: str, data: dict[str, Any]) -> list[tuple[str, str]]:
    """(message, fix) pairs for one research file. Which question it belongs to is checked by
    the caller, which knows the vault."""
    out = []
    if str(data.get("question", "")) != qid:
        out.append((f"question is '{data.get('question')}', the file is {qid}.yaml", f"set question: {qid}"))
    if as_date(data.get("researched_at")) is None:
        out.append(("researched_at is missing or not a date", "re-run the research merge step, which writes it"))
    sites = data.get("sites")
    if not isinstance(sites, dict) or not sites:
        out.append(("sites is missing", "re-run the research merge step"))
        sites = {}
    for name, info in sites.items():
        if name not in SITES:
            out.append((f"unknown site '{name}'", f"use one of {sorted(SITES)}"))
        status = info.get("status") if isinstance(info, dict) else None
        if status not in STATUSES:
            out.append((f"site '{name}' has status '{status}'", f"use one of {sorted(STATUSES)}"))
        elif status == "couldnt_check" and not str(info.get("reason", "")).strip():
            out.append((f"site '{name}' couldn't be checked but gives no reason", "add reason: <what went wrong>"))
    for i, item in enumerate(data.get("links") or []):
        where = f"links[{i}]"
        if not isinstance(item, dict):
            out.append((f"{where} is not a mapping", "write {site, url, title, where, date, role, engagement}"))
            continue
        if item.get("site") not in sites or sites.get(item.get("site"), {}).get("status") != "ok":
            out.append((f"{where} is from '{item.get('site')}', which was not searched", "drop it, or re-run the merge"))
        if not str(item.get("url", "")).startswith("https://"):
            out.append((f"{where} url is '{item.get('url')}'", "use an https:// link"))
        if item.get("role") not in ROLES:
            out.append((f"{where} role is '{item.get('role')}'", f"use one of {list(ROLES)}"))
        if not str(item.get("title", "")).strip() or len(str(item.get("title"))) > MAX_TITLE:
            out.append((f"{where} title is empty or over {MAX_TITLE} characters", "keep the page's own title, shortened"))
    runs = data.get("runs")
    if runs is not None and not isinstance(runs, list):
        out.append(("runs is not a list", "let the research merge step write it"))
        runs = []
    for i, run in enumerate(runs or []):
        if not isinstance(run, dict) or as_date(run.get("researched_at")) is None:
            out.append((f"runs[{i}] has no researched_at date", "let the research merge step write it"))
        elif not isinstance(run.get("found"), dict):
            out.append((f"runs[{i}] has no found counts", "let the research merge step write it"))
    return out
