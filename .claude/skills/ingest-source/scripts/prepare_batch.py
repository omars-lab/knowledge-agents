"""Write the batch file the model reads for one video: its passages, each with the closest questions.

    python .claude/skills/ingest-source/scripts/prepare_batch.py <url or id> [<url or id> ...]

For each video it fetches the raw captions (cached, as fetch_captions.py does), cuts them into
passages of about 60 s, embeds every passage and every public catalog question with the local
embedding model, and writes BATCHES/<id>.json. The batch holds no video title: a passage must
attach to a question because of what is said in it. It lives outside git, like the captions.

If LM Studio does not answer, or the embedding model is not loaded, it stops with `ev=error` and
the command that fixes it.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import fetch_captions as fc  # noqa: E402  (same folder; it also puts src/ on the path)

from knowledge_agents.catalog.captions import passages, words_from_json3  # noqa: E402
from knowledge_agents.catalog.match import TOP_K, Index  # noqa: E402
from knowledge_agents.catalog.vault import load_vault  # noqa: E402

CACHE_ROOT = fc.CACHE.parent
BATCHES = CACHE_ROOT / "batches"
VECTORS = CACHE_ROOT / "embeddings" / "questions.json"
LM_STUDIO_URL = os.environ.get("LM_STUDIO_URL", "http://mac-studio.local:1234")
EMBED_MODEL = os.environ.get("EMBED_MODEL", "text-embedding-qwen3-embedding-8b")
EMBED_TIMEOUT = 120  # seconds per embeddings call
BATCH_SIZE = 16  # passages per embeddings call


def embed(texts: list[str]) -> list[list[float]]:
    out: list[list[float]] = []
    for i in range(0, len(texts), BATCH_SIZE):
        chunk = texts[i:i + BATCH_SIZE]
        body = json.dumps({"model": EMBED_MODEL, "input": chunk}).encode()
        req = urllib.request.Request(f"{LM_STUDIO_URL}/v1/embeddings", data=body,
                                     headers={"Content-Type": "application/json"})
        fc.log("embed_start", texts=len(chunk))
        try:
            with urllib.request.urlopen(req, timeout=EMBED_TIMEOUT) as resp:
                data = json.load(resp)
        except (urllib.error.URLError, TimeoutError) as exc:
            raise fc.FetchError(f"LM Studio at {LM_STUDIO_URL} did not answer ({exc}); "
                                "check with `make lm-studio-status`, load the model with "
                                "`make lm-studio-load-embeddings`") from exc
        if data.get("model") and EMBED_MODEL not in data["model"]:
            raise fc.FetchError(f"asked for {EMBED_MODEL}, LM Studio answered with {data['model']}; "
                                "run `make lm-studio-load-embeddings`")
        vecs = [d["embedding"] for d in sorted(data.get("data", []), key=lambda d: d["index"])]
        if len(vecs) != len(chunk):
            raise fc.FetchError(f"sent {len(chunk)} texts, got {len(vecs)} vectors back; "
                                "run `make lm-studio-test-embedding`")
        fc.log("embed_end", texts=len(chunk), dims=len(vecs[0]) if vecs else 0)
        out.extend(vecs)
    return out


Vectors = dict[str, tuple[str, list[float]]]


def cached_vectors(texts: dict[str, str], what: str) -> Vectors:
    """Each id with its text and vector; vectors are cached by model and text."""
    cache = json.loads(VECTORS.read_text()) if VECTORS.exists() else {}
    key = {i: hashlib.sha256(f"{EMBED_MODEL}\n{t}".encode()).hexdigest() for i, t in texts.items()}
    missing = [i for i in texts if key[i] not in cache]
    if missing:
        for i, vec in zip(missing, embed([texts[i] for i in missing])):
            cache[key[i]] = vec
        VECTORS.parent.mkdir(parents=True, exist_ok=True)
        VECTORS.write_text(json.dumps(cache))
    fc.log(what, public=len(texts), embedded_now=len(missing))
    return {i: (t, cache[key[i]]) for i, t in texts.items()}


def question_vectors() -> Vectors:
    vault = load_vault(fc.REPO / "vault")
    return cached_vectors({n.id: str(n.meta["question"]) for n in vault.of_kind("question", public_only=True)},
                          "questions")


def claim_vectors() -> tuple[Vectors, dict[str, str]]:
    """Every public claim that is itself new (a repeat points at its first), and each one's source."""
    vault = load_vault(fc.REPO / "vault")
    claims = [n for n in vault.of_kind("claim", public_only=True) if n.meta.get("new") is True]
    return (cached_vectors({n.id: str(n.meta["statement"]) for n in claims}, "claims"),
            {n.id: str(n.meta.get("source")) for n in claims})


def prepare(target: str, qindex: Index, cvecs: tuple[Vectors, dict[str, str]], refresh: bool,
            offer: tuple[str, ...] = ()) -> bool:
    try:
        vid = fc.video_id(target)
        # a video's own earlier claims are not repeats of it; a rerun replaces them
        others = {i: v for i, v in cvecs[0].items() if cvecs[1][i] != f"v-{vid}"}
        path, end_ms = fc.fetch(vid, refresh)
        cut = passages(words_from_json3(json.loads(path.read_text(encoding="utf-8"))), end_ms)
        vecs = embed([p.text for p in cut])
        cindex = Index(others) if others else None
    except (fc.FetchError, fc.CaptionFormatError, json.JSONDecodeError) as exc:
        fc.log("error", target=target, msg=str(exc))
        return False
    fc.log("rank_start", video=vid, passages=len(cut), questions=len(qindex), claims=len(others))
    rows = []
    for n, (p, vec) in enumerate(zip(cut, vecs), start=1):
        rows.append({
            "n": n,
            "start_seconds": p.start_seconds,
            "end_seconds": p.end_seconds,
            "marks": p.marks,
            "link": f"https://www.youtube.com/watch?v={vid}&t={int(p.start_seconds)}s",
            "text": p.text,
            "candidates": candidates(qindex, vec, offer),
            "similar_claims": [{"id": c.id, "statement": c.question, "score": c.score}
                               for c in cindex.closest(vec, TOP_K)] if cindex else [],
        })
    fc.log("rank_end", video=vid, passages=len(rows))
    BATCHES.mkdir(parents=True, exist_ok=True)
    out = BATCHES / f"{vid}.json"
    stale = BATCHES / f"{vid}.answers.json"
    if stale.exists():  # the claim reader may not read it, so its Write can't overwrite it; a re-read starts clean
        stale.unlink()
        fc.log("answers_removed", video=vid, path=stale, msg="earlier answers removed for a fresh read")
    out.write_text(json.dumps({"video": vid, "embed_model": EMBED_MODEL,
                               "answers_file": str(BATCHES / f"{vid}.answers.json"),
                               "passages": rows}, indent=1))
    best = sorted(r["candidates"][0]["score"] for r in rows) if rows else [0]
    fc.log("batch", video=vid, passages=len(rows), path=out,
           best_score_min=best[0], best_score_max=best[-1])
    return True


def candidates(qindex: Index, vec: list[float], offer: tuple[str, ...]) -> list[dict]:
    """The closest questions, plus each offered question not already among them (its real score).
    A talk picked for a question can still miss its top 3 when other questions are worded closer;
    offering it lets the reader judge from what is said (round 21: Sam Bowman on debate)."""
    top = qindex.closest(vec, TOP_K)
    if not offer:
        return [c.__dict__ for c in top]
    have = {c.id for c in top}
    extra = [c for c in qindex.closest(vec, len(qindex)) if c.id in offer and c.id not in have]
    return [c.__dict__ for c in top + extra]


def split_offers(argv: list[str]) -> tuple[list[str], tuple[str, ...]]:
    """Take `--offer <question id>` pairs out before the shared parser sees them: a question id
    can be 11 characters long, which the parser would read as a video id."""
    rest, offer = [], []
    it = iter(argv)
    for a in it:
        if a == "--offer":
            qid = next(it, None)
            if qid is None:
                raise SystemExit("--offer needs a question id")
            offer.append(qid)
        else:
            rest.append(a)
    return rest, tuple(offer)


def main() -> int:
    argv, offer = split_offers(sys.argv[1:])
    args = fc.parse(argv)
    try:
        qvecs, cvecs = question_vectors(), claim_vectors()
    except fc.FetchError as exc:
        fc.log("error", target="vectors", msg=str(exc))
        return 1
    unknown = [q for q in offer if q not in qvecs]
    if unknown:
        fc.log("error", target="offer", msg=f"not a public question: {', '.join(unknown)}")
        return 1
    if offer:
        fc.log("offer", questions=",".join(offer))
    qindex = Index(qvecs)
    ok = [prepare(t, qindex, cvecs, args.refresh, offer) for t in args.targets]
    fc.log("done", videos=len(ok), failed=ok.count(False))
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
