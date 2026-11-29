"""Fetch a YouTube video's raw automatic captions (`en-orig`, json3) and report its speaker-change marks.

    python .claude/skills/ingest-source/scripts/fetch_captions.py <url or id> [<url or id> ...]
    python .claude/skills/ingest-source/scripts/fetch_captions.py <url or id> --turns

The raw track is cached outside git (CACHE below); a cached video is not fetched again unless
--refresh is given. Raw captions never go in the repo.

For each video it prints one `ev=captions` line: words, marks, turns, the first mark's time, the
median and longest turn. With --turns it also prints each turn's start time and its first words,
for checking the marks against the video by hand (open check 2 in docs/research/tool-picks.md).

A video with no `en-orig` track, or a fetch that fails, stops with `ev=error` and the reason; it
is never reported as "0 marks".
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
sys.path.insert(0, str(REPO / "src"))

from knowledge_agents.catalog.captions import CaptionFormatError, passages, summary, turns, words_from_json3  # noqa: E402

CACHE = Path(os.environ.get("CAPTIONS_CACHE", Path.home() / "Library" / "Caches" / "knowledge-agents" / "captions"))
LOG = REPO / "build" / "logs" / "ingest.log"
# The youtube repo's own env keeps yt-dlp current (its `make deps`); same flags as its lib.sh.
YT_DLP = os.environ.get("YT_DLP", "/usr/local/bin/miniconda3/envs/youtube/bin/yt-dlp")
YT_FLAGS = ["--remote-components", "ejs:github", "--no-update", "--no-warnings"]
TIMEOUT = 120  # seconds per yt-dlp call
ID_RE = re.compile(r"(?:v=|youtu\.be/|/shorts/|/live/|/embed/)([A-Za-z0-9_-]{11})|^([A-Za-z0-9_-]{11})$")


class FetchError(Exception):
    """A video that cannot be read; the message names the cause and the fix."""


def log(ev: str, **kv) -> None:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    parts = [f"{k}={v}" if " " not in str(v) else f'{k}="{v}"' for k, v in kv.items()]
    line = f"{ts} pid={os.getpid()} ev={ev} " + " ".join(parts)
    print(line, file=sys.stderr, flush=True)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def video_id(target: str) -> str:
    m = ID_RE.search(target)
    if not m:
        raise FetchError(f"no YouTube video id in '{target}'; pass a watch URL or the 11-character id")
    return m.group(1) or m.group(2)


def fetch(vid: str, refresh: bool) -> tuple[Path, int | None]:
    """The cached json3 path and the video's length in ms (None when yt-dlp did not say)."""
    out = CACHE / f"{vid}.en-orig.json3"
    meta = CACHE / f"{vid}.duration"
    if out.exists() and not refresh:
        log("cache_hit", video=vid, path=out)
        return out, int(meta.read_text()) if meta.exists() else None
    if not Path(YT_DLP).exists():
        raise FetchError(f"yt-dlp not found at {YT_DLP}; set YT_DLP, or run `make deps` in the youtube repo")
    CACHE.mkdir(parents=True, exist_ok=True)
    cmd = [YT_DLP, *YT_FLAGS, "--skip-download", "--write-auto-subs", "--sub-langs", "en-orig",
           "--sub-format", "json3", "--print", "after_move:duration", "--no-simulate",
           "-o", str(CACHE / "%(id)s.%(ext)s"), f"https://www.youtube.com/watch?v={vid}"]
    log("fetch_start", video=vid)
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        log("fetch_timeout", video=vid, seconds=TIMEOUT)
        raise FetchError(f"yt-dlp took over {TIMEOUT}s; try again, or check the network")
    log("fetch_end", video=vid, code=done.returncode)
    if done.returncode != 0:
        tail = (done.stderr.strip().splitlines() or ["no message"])[-1][:200]
        hint = " (YouTube's bot gate: set cookies as the youtube repo's lib.sh says)" if "Sign in" in tail else ""
        raise FetchError(f"yt-dlp failed: {tail}{hint}")
    if not out.exists():
        raise FetchError("the video has no en-orig automatic caption track (no English auto captions); "
                         "a creator's own transcript or Whisper is the fallback")
    duration = next((ln for ln in done.stdout.split() if re.fullmatch(r"\d+(\.\d+)?", ln)), None)
    if duration:
        meta.write_text(str(int(float(duration) * 1000)))
    return out, int(float(duration) * 1000) if duration else None


INFO_FIELDS = ("title", "channel", "upload_date", "description", "chapters")


def info(vid: str) -> dict:
    """Title, channel, upload date (YYYYMMDD), description and chapters, cached next to the captions."""
    cache = CACHE / f"{vid}.info.json"
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    if not Path(YT_DLP).exists():
        raise FetchError(f"yt-dlp not found at {YT_DLP}; set YT_DLP")
    cmd = [YT_DLP, *YT_FLAGS, "--skip-download", "--print", "%(.{" + ",".join(INFO_FIELDS) + "})j",
           f"https://www.youtube.com/watch?v={vid}"]
    log("info_start", video=vid)
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        log("info_timeout", video=vid, seconds=TIMEOUT)
        raise FetchError(f"yt-dlp took over {TIMEOUT}s reading the video's details; try again")
    log("info_end", video=vid, code=done.returncode)
    try:
        got = json.loads(done.stdout.strip().splitlines()[-1])
    except (IndexError, json.JSONDecodeError):
        got = {}
    if done.returncode != 0 or not got.get("title") or not got.get("upload_date"):
        raise FetchError(f"yt-dlp did not give the video's details: {done.stderr.strip()[-200:] or 'no message'}")
    got = {k: got.get(k) for k in INFO_FIELDS}
    CACHE.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(got), encoding="utf-8")
    return got


def report(target: str, refresh: bool, show_turns: bool, show_info: bool = False) -> bool:
    try:
        vid = video_id(target)
        path, end_ms = fetch(vid, refresh)
        words = words_from_json3(json.loads(path.read_text(encoding="utf-8")))
    except (FetchError, CaptionFormatError, json.JSONDecodeError) as exc:
        log("error", target=target, msg=str(exc))
        return False
    track_turns = turns(words, end_ms)
    log("captions", video=vid, **{k: v for k, v in summary(words, track_turns).items() if v is not None})
    cut = passages(words, end_ms)
    if cut:
        lengths = sorted(p.end_seconds - p.start_seconds for p in cut)
        log("passages", video=vid, passages=len(cut), shortest_seconds=round(lengths[0], 1),
            longest_seconds=round(lengths[-1], 1))
    else:
        log("passages", video=vid, passages=0)
    if show_info:
        try:
            got = info(vid)
        except FetchError as exc:
            log("error", target=target, msg=str(exc))
            return False
        log("info", video=vid, channel=got["channel"], chapters=len(got.get("chapters") or []),
            description_lines=len((got.get("description") or "").splitlines()))
        print(json.dumps(got, indent=1))
    if show_turns:
        for t in track_turns:
            first = " ".join(t.text.split()[:8])
            print(f"{int(t.start_seconds // 60):02d}:{int(t.start_seconds % 60):02d}"
                  f"  {'>>' if t.marked else '  '}  {first}")
    return True


def parse(argv: list[str]) -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("targets", nargs="+", help="YouTube watch URLs or 11-character ids")
    ap.add_argument("--turns", action="store_true", help="print each turn's start and first words")
    ap.add_argument("--info", action="store_true", help="print the title, channel, date, description and chapters (cached)")
    ap.add_argument("--refresh", action="store_true", help="fetch again even when cached")
    # A video id can start with "-" (-pqzyvRp3Tc), which argparse would read as an option, so
    # bare ids go after "--". No option of this script is 11 characters long.
    ids = [a for a in argv if re.fullmatch(r"[A-Za-z0-9_-]{11}", a)]
    return ap.parse_args([a for a in argv if a not in ids] + ["--", *ids])


def main() -> int:
    args = parse(sys.argv[1:])
    ok = [report(t, args.refresh, args.turns, args.info) for t in args.targets]
    log("done", videos=len(ok), failed=ok.count(False))
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
