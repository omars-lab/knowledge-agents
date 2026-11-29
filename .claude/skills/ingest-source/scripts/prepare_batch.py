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
from knowledge_agents.catalog.match import TOP_K, closest  # noqa: E402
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


def question_vectors() -> dict[str, tuple[str, list[float]]]:
    """Every public question with its vector; vectors are cached by model and text."""
    vault = load_vault(fc.REPO / "vault")
    questions = {n.id: str(n.meta["question"]) for n in vault.of_kind("question", public_only=True)}
    cache = json.loads(VECTORS.read_text()) if VECTORS.exists() else {}
    key = {qid: hashlib.sha256(f"{EMBED_MODEL}\n{q}".encode()).hexdigest() for qid, q in questions.items()}
    missing = [qid for qid in questions if key[qid] not in cache]
    if missing:
        for qid, vec in zip(missing, embed([questions[q] for q in missing])):
            cache[key[qid]] = vec
        VECTORS.parent.mkdir(parents=True, exist_ok=True)
        VECTORS.write_text(json.dumps(cache))
    fc.log("questions", public=len(questions), embedded_now=len(missing))
    return {qid: (q, cache[key[qid]]) for qid, q in questions.items()}


def prepare(target: str, qvecs: dict[str, tuple[str, list[float]]], refresh: bool) -> bool:
    try:
        vid = fc.video_id(target)
        path, end_ms = fc.fetch(vid, refresh)
        cut = passages(words_from_json3(json.loads(path.read_text(encoding="utf-8"))), end_ms)
        vecs = embed([p.text for p in cut])
    except (fc.FetchError, fc.CaptionFormatError, json.JSONDecodeError) as exc:
        fc.log("error", target=target, msg=str(exc))
        return False
    rows = []
    for n, (p, vec) in enumerate(zip(cut, vecs), start=1):
        rows.append({
            "n": n,
            "start_seconds": p.start_seconds,
            "end_seconds": p.end_seconds,
            "marks": p.marks,
            "link": f"https://www.youtube.com/watch?v={vid}&t={int(p.start_seconds)}s",
            "text": p.text,
            "candidates": [c.__dict__ for c in closest(vec, qvecs, TOP_K)],
        })
    BATCHES.mkdir(parents=True, exist_ok=True)
    out = BATCHES / f"{vid}.json"
    out.write_text(json.dumps({"video": vid, "embed_model": EMBED_MODEL,
                               "answers_file": str(BATCHES / f"{vid}.answers.json"),
                               "passages": rows}, indent=1))
    best = sorted(r["candidates"][0]["score"] for r in rows) if rows else [0]
    fc.log("batch", video=vid, passages=len(rows), path=out,
           best_score_min=best[0], best_score_max=best[-1])
    return True


def main() -> int:
    args = fc.parse(sys.argv[1:])
    try:
        qvecs = question_vectors()
    except fc.FetchError as exc:
        fc.log("error", target="questions", msg=str(exc))
        return 1
    ok = [prepare(t, qvecs, args.refresh) for t in args.targets]
    fc.log("done", videos=len(ok), failed=ok.count(False))
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
