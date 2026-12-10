"""Count how much each public question is asked, discussed and answered on the open web.

    python .claude/skills/research-questions/scripts/research.py fetch --q <question id> | --all
    python .claude/skills/research-questions/scripts/research.py merge --q <question id> | --all

Three steps; this script does the first and the last:

1. `fetch` searches Hacker News, arXiv, YouTube and Reddit with the question's `search_terms`,
   keeps the raw answers in the cache (outside git) and writes one batch file of candidate links.
   Only public questions are sent; a private id is refused.
2. The discussion-judge agent reads the batch and labels each candidate: asks, discusses, answers
   or unrelated. It labels; it never adds links or numbers.
3. `merge` keeps the labelled links, refuses any link that is not in the batch, and writes
   `vault/research/<question id>.yaml`. Then `make vault-build` puts the numbers on the pages.

A site that fails is stored as `couldnt_check` with the reason, never as zero. Every network call
has a timeout and is bracketed by `ev=` log lines on stderr and in build/logs/research.log.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timezone
from pathlib import Path

import yaml

REPO = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
sys.path.insert(0, str(REPO / "src"))

from knowledge_agents.catalog.discussion import MAX_TITLE, ROLES, problems  # noqa: E402
from knowledge_agents.catalog.vault import RESEARCH_DIR, Note, Vault, load_vault  # noqa: E402

CACHE = Path.home() / "Library" / "Caches" / "knowledge-agents" / "research"
LOG = REPO / "build" / "logs" / "research.log"
# Generic on purpose: no name, email or repo goes to outside sites.
USER_AGENT = "question-catalog-research/0.1"
TIMEOUT = 20  # seconds per HTTP call
YT_TIMEOUT = 90  # seconds per yt-dlp search
YT_DLP = os.environ.get("YT_DLP", "/usr/local/bin/miniconda3/envs/py3/bin/yt-dlp")
PER_TERM = {"hackernews": 15, "arxiv": 10, "youtube": 8, "reddit": 10}
LABELS = set(ROLES) | {"unrelated"}
# arXiv's API terms ask for one request every 3 seconds; faster gets HTTP 429.
MIN_GAP = {"arxiv": 3.5}
_last_call: dict[str, float] = {}


class ResearchError(Exception):
    """A step that cannot go on; the message names the fix."""


def log(ev: str, **kv) -> None:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    parts = [f"{k}={v}" if " " not in str(v) else f'{k}="{v}"' for k, v in kv.items()]
    line = f"{ts} pid={os.getpid()} ev={ev} " + " ".join(parts)
    print(line, file=sys.stderr, flush=True)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def get(url: str, site: str, headers: dict[str, str] | None = None, data: bytes | None = None) -> bytes:
    wait = MIN_GAP.get(site, 0) - (time.monotonic() - _last_call.get(site, -1e9))
    if wait > 0:
        log("http_pace", site=site, seconds=round(wait, 1))
        time.sleep(wait)
    _last_call[site] = time.monotonic()
    log("http_start", site=site, url=url)
    req = urllib.request.Request(url, data=data, headers={"User-Agent": USER_AGENT, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read()
    except urllib.error.HTTPError as exc:
        log("http_failed", site=site, status=exc.code)
        raise ResearchError(f"HTTP {exc.code} from {site}") from exc
    except (urllib.error.URLError, TimeoutError) as exc:
        log("http_timeout", site=site, msg=str(exc))
        raise ResearchError(f"{site} did not answer: {exc}") from exc
    log("http_done", site=site, bytes=len(body))
    return body


def short(title: str) -> str:
    title = " ".join(str(title).split())
    return title if len(title) <= MAX_TITLE else title[: MAX_TITLE - 1].rstrip() + "…"


# --- one function per site: terms in, (candidates, total matches) out --------------------------

def hackernews(term: str) -> tuple[list[dict], int]:
    q = urllib.parse.urlencode({"query": term, "tags": "story", "hitsPerPage": PER_TERM["hackernews"]})
    data = json.loads(get(f"https://hn.algolia.com/api/v1/search?{q}", "hackernews"))
    out = []
    for hit in data.get("hits", []):
        out.append({
            "site": "hackernews", "url": f"https://news.ycombinator.com/item?id={hit['objectID']}",
            "title": short(hit.get("title") or ""), "where": "Hacker News",
            "date": (hit.get("created_at") or "")[:10] or None, "engagement": hit.get("points"),
            "comments": hit.get("num_comments"), "links_to": hit.get("url"),
        })
    return out, int(data.get("nbHits") or 0)


ATOM = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/",
        "x": "http://arxiv.org/schemas/atom"}


def arxiv(term: str) -> tuple[list[dict], int]:
    q = urllib.parse.urlencode({"search_query": f'all:"{term}"', "max_results": PER_TERM["arxiv"],
                                "sortBy": "relevance"})
    root = ET.fromstring(get(f"https://export.arxiv.org/api/query?{q}", "arxiv"))
    total = int(root.findtext("o:totalResults", "0", ATOM) or 0)
    out = []
    for entry in root.findall("a:entry", ATOM):
        abs_url = (entry.findtext("a:id", "", ATOM) or "").replace("http://", "https://")
        cat = entry.find("x:primary_category", ATOM)
        out.append({
            "site": "arxiv", "url": abs_url, "title": short(entry.findtext("a:title", "", ATOM)),
            "where": f"arXiv {cat.get('term')}" if cat is not None else "arXiv",
            "date": (entry.findtext("a:published", "", ATOM) or "")[:10] or None, "engagement": None,
        })
    return out, total


def youtube(term: str) -> tuple[list[dict], int]:
    cmd = [YT_DLP, "--flat-playlist", "-J", "--socket-timeout", "20", "--no-warnings",
           f"ytsearch{PER_TERM['youtube']}:{term}"]
    log("ytdlp_start", term=term)
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=YT_TIMEOUT)
    except FileNotFoundError as exc:
        raise ResearchError(f"yt-dlp not found at {YT_DLP}; set YT_DLP=<path>") from exc
    except subprocess.TimeoutExpired as exc:
        log("ytdlp_timeout", term=term, seconds=YT_TIMEOUT)
        raise ResearchError(f"yt-dlp took over {YT_TIMEOUT}s") from exc
    if proc.returncode != 0:
        log("ytdlp_failed", term=term, code=proc.returncode, msg=proc.stderr.strip()[-200:])
        raise ResearchError(f"yt-dlp exited {proc.returncode}")
    entries = json.loads(proc.stdout).get("entries") or []
    log("ytdlp_done", term=term, entries=len(entries))
    out = []
    for e in entries:
        out.append({
            "site": "youtube", "url": f"https://www.youtube.com/watch?v={e['id']}", "title": short(e.get("title") or ""),
            "where": e.get("channel") or e.get("uploader") or "YouTube", "date": None,
            "engagement": e.get("view_count"),
        })
    return out, len(entries)  # YouTube search gives no total count


# Reddit refuses its anonymous search.json (HTTP 403, checked 2026-12-10). Its API with an app
# (client credentials, read-only, no user login) is the way its terms allow. The app is Omar's to
# register; until REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET are set, Reddit says "couldn't check".
REDDIT_KEYS = ("REDDIT_CLIENT_ID", "REDDIT_CLIENT_SECRET")
_reddit_token: dict[str, object] = {}  # the app's token and when to fetch a new one (monotonic time)


def reddit_credentials() -> tuple[str, str] | None:
    """The app's id and secret from the environment, else from the repo's git-ignored .env."""
    found = {k: os.environ.get(k, "") for k in REDDIT_KEYS}
    env_file = REPO / ".env"
    if not all(found.values()) and env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            key, _, value = line.strip().removeprefix("export ").partition("=")
            key, value = key.strip(), value.split(" #", 1)[0].strip().strip("'\"")
            if key in REDDIT_KEYS and not found[key]:
                found[key] = value
    return (found[REDDIT_KEYS[0]], found[REDDIT_KEYS[1]]) if all(found.values()) else None


def reddit_token() -> str:
    if "token" in _reddit_token and time.monotonic() < _reddit_token["renew_at"]:
        return str(_reddit_token["token"])
    creds = reddit_credentials()
    if creds is None:
        raise ResearchError("Reddit refuses searches without an API app; register one (type 'script') and "
                            "set REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET in .env")
    basic = base64.b64encode(f"{creds[0]}:{creds[1]}".encode()).decode()
    body = get("https://www.reddit.com/api/v1/access_token", "reddit",
               headers={"Authorization": f"Basic {basic}"},
               data=urllib.parse.urlencode({"grant_type": "client_credentials"}).encode())
    answer = json.loads(body)
    token = answer.get("access_token")
    if not token:
        raise ResearchError("Reddit gave no access token; check REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET")
    # app tokens last about an hour; renew a minute early so a long --all run never sends a stale one
    _reddit_token.update(token=token, renew_at=time.monotonic() + max(int(answer.get("expires_in", 3600)) - 60, 0))
    log("reddit_token_ok")
    return token


def reddit(term: str) -> tuple[list[dict], int]:
    q = urllib.parse.urlencode({"q": term, "limit": PER_TERM["reddit"], "sort": "relevance", "type": "link"})
    data = json.loads(get(f"https://oauth.reddit.com/search?{q}", "reddit",
                          headers={"Authorization": f"Bearer {reddit_token()}"}))
    out = []
    for child in data.get("data", {}).get("children", []):
        p = child.get("data", {})
        out.append({
            "site": "reddit", "url": f"https://www.reddit.com{p.get('permalink', '')}", "title": short(p.get("title") or ""),
            "where": p.get("subreddit_name_prefixed") or "Reddit",
            "date": datetime.fromtimestamp(p["created_utc"], timezone.utc).date().isoformat() if p.get("created_utc") else None,
            "engagement": p.get("score"), "comments": p.get("num_comments"),
        })
    return out, len(out)


SEARCHERS = {"hackernews": hackernews, "arxiv": arxiv, "youtube": youtube, "reddit": reddit}


# --- picking questions -------------------------------------------------------------------------

def public_question(vault: Vault, qid: str) -> Note:
    note = vault.notes.get(qid)
    if note is None or note.kind != "question":
        raise ResearchError(f"no question has id '{qid}'; list them with ls vault/questions")
    if not note.public or note.in_private_dir:
        log("refused_private", q=qid)
        raise ResearchError(f"'{qid}' is private; private questions are never sent to outside sites")
    return note


def pick(vault: Vault, qid: str | None, everything: bool) -> list[Note]:
    if everything:
        return [q for q in vault.of_kind("question", public_only=True) if not q.in_private_dir]
    if not qid:
        raise ResearchError("say which question: --q <question id>, or --all")
    return [public_question(vault, qid)]


def run_dir(qid: str) -> Path:
    return CACHE / qid


# --- fetch -------------------------------------------------------------------------------------

def fetch_one(note: Note, today: date) -> Path:
    terms = note.meta.get("search_terms")
    if not terms:
        raise ResearchError(f"{note.path} has no search_terms; add search_terms: [<2 to 4 short phrases>] first")
    out_dir = run_dir(note.id)
    raw_dir = out_dir / "raw" / today.isoformat()
    raw_dir.mkdir(parents=True, exist_ok=True)
    sites: dict[str, dict] = {}
    seen: dict[str, dict] = {}
    for site, search in SEARCHERS.items():
        totals, errors = [], []
        for term in terms:
            try:
                found, total = search(term)
            except ResearchError as exc:
                log("search_failed", q=note.id, site=site, term=term, msg=str(exc))
                errors.append(str(exc))
                continue
            (raw_dir / f"{site}-{len(totals) + len(errors)}.json").write_text(
                json.dumps({"term": term, "total": total, "results": found}, indent=1), encoding="utf-8")
            totals.append(total)
            for item in found:
                if item["url"] and item["title"]:
                    seen.setdefault(item["url"], {**item, "terms": []})["terms"].append(term)
        if totals:
            sites[site] = {"status": "ok", "searched": len(totals),
                           "found": max(totals) if site != "youtube" else None}
            if errors:
                sites[site]["partly_failed"] = "; ".join(sorted(set(errors)))
        else:
            sites[site] = {"status": "couldnt_check", "reason": "; ".join(sorted(set(errors))) or "no answer"}
        log("site_done", q=note.id, site=site, status=sites[site]["status"], candidates=sum(
            1 for c in seen.values() if c["site"] == site))
    candidates = [{"id": f"c{i}", **c} for i, c in enumerate(seen.values(), 1)]
    batch = {
        "question": note.id, "text": note.meta.get("question"), "about": note.body.split("<!--")[0].strip()[:600],
        "researched_at": today.isoformat(), "search_terms": list(terms), "sites": sites,
        "candidates": candidates,
        "answers_file": str(out_dir / "answers.json"),
    }
    path = out_dir / "batch.json"
    path.write_text(json.dumps(batch, indent=1, ensure_ascii=False), encoding="utf-8")
    log("batch_written", q=note.id, candidates=len(candidates), path=str(path))
    return path


# --- merge -------------------------------------------------------------------------------------

def merge_one(vault: Vault, note: Note) -> Path:
    out_dir = run_dir(note.id)
    batch_path, answers_path = out_dir / "batch.json", out_dir / "answers.json"
    if not batch_path.exists():
        raise ResearchError(f"no batch for {note.id}; run fetch --q {note.id} first")
    if not answers_path.exists():
        raise ResearchError(f"no answers for {note.id}; run the discussion-judge agent on {batch_path}")
    batch = json.loads(batch_path.read_text(encoding="utf-8"))
    answers = json.loads(answers_path.read_text(encoding="utf-8"))
    labels = answers.get("labels") if isinstance(answers, dict) else None
    if not isinstance(labels, dict):
        raise ResearchError(f"{answers_path} must be {{\"labels\": {{\"c1\": \"discusses\", ...}}}}")
    by_id = {c["id"]: c for c in batch["candidates"]}
    unknown = sorted(set(labels) - set(by_id))
    if unknown:
        raise ResearchError(f"answers name candidates not in the batch: {unknown[:5]}; links can't be added by the judge")
    missing = sorted(set(by_id) - set(labels), key=lambda s: int(s[1:]))
    if missing:
        raise ResearchError(f"{len(missing)} candidates have no label (first: {missing[:5]}); label every one")
    bad = {k: v for k, v in labels.items() if v not in LABELS}
    if bad:
        raise ResearchError(f"labels must be one of {sorted(LABELS)}; got {dict(list(bad.items())[:5])}")
    links = []
    for cid, role in sorted(labels.items(), key=lambda kv: int(kv[0][1:])):
        if role == "unrelated":
            continue
        c = by_id[cid]
        link = {"site": c["site"], "url": c["url"], "title": c["title"], "where": c["where"],
                "date": c["date"], "role": role, "engagement": c.get("engagement")}
        if c.get("comments") is not None:
            link["comments"] = c["comments"]
        links.append(link)
    links, repeats = drop_repeats(links)
    data = {"question": note.id, "researched_at": batch["researched_at"], "search_terms": batch["search_terms"],
            "sites": batch["sites"], "links": links}
    found = problems(note.id, data)
    if found:
        raise ResearchError("the research file would not pass the checker: " + "; ".join(m for m, _ in found[:5]))
    path = vault.root / RESEARCH_DIR / f"{note.id}.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    head = (f"# Written by research.py merge on {batch['researched_at']} from the batch in the cache.\n"
            f"# Edit search_terms on the question and re-run; hand edits here are overwritten.\n")
    path.write_text(head + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
    kept = len(links)
    log("merged", q=note.id, candidates=len(by_id), kept=kept, repeats=repeats,
        unrelated=len(by_id) - kept - repeats, path=str(path))
    return path


def drop_repeats(links: list[dict]) -> tuple[list[dict], int]:
    """The same post submitted again (same site, same title) counts once: keep the copy with the
    most points, in the place of the first copy."""
    best: dict[tuple[str, str], int] = {}
    for i, link in enumerate(links):
        key = (link["site"], " ".join(link["title"].lower().split()))
        j = best.get(key)
        if j is None:
            best[key] = i
        elif (link.get("engagement") or 0) > (links[j].get("engagement") or 0):
            links[j], best[key] = link, j
    keep = sorted(set(best.values()))
    return [links[i] for i in keep], len(links) - len(keep)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("step", choices=["fetch", "merge"])
    ap.add_argument("--q", help="question id")
    ap.add_argument("--all", action="store_true", help="every public question")
    ap.add_argument("--vault", default=str(REPO / "vault"))
    args = ap.parse_args(argv)
    vault = load_vault(Path(args.vault))
    failed = 0
    try:
        notes = pick(vault, args.q, args.all)
    except ResearchError as exc:
        log("error", step=args.step, msg=str(exc))
        return 2
    for note in notes:
        try:
            path = fetch_one(note, date.today()) if args.step == "fetch" else merge_one(vault, note)
            print(path)
        except ResearchError as exc:
            failed += 1
            log("error", step=args.step, q=note.id, msg=str(exc))
    log("done", step=args.step, questions=len(notes), failed=failed)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
