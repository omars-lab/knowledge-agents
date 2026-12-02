"""Draw one card per public claim as PNGs at the three sharing sizes, with headless Chrome.

    python .claude/skills/make-cards/scripts/cards.py build [--only <claim id> ...] [--out build/cards]

For each card and size it writes `<out>/<claim>/<W>x<H>.html` and `.png`, then
`<out>/manifest.json` (id, question, alt text, link, files) for the site's cards page.

A size whose page is unchanged since the last run, and whose PNG is there at the right size, is
not drawn again (`ev=card_reused`), so after the first full run only new or changed cards cost
Chrome time. Cards are drawn `CARD_WORKERS` at a time (default 4). The manifest is removed at the
start and written only when every card is drawn, so a half run never reads as a full set.

Chrome sometimes crashes while closing; a failed draw is tried once more (`ev=draw_retry`). It
stops when:

- a card's text holds anything private (a private note's id or title, a home path, an email,
  a NotePlan path); nothing of that card is written;
- the text does not fit the card even at the smallest type size;
- a PNG is not exactly the size asked for, or Chrome fails twice or does not answer in time.

The first card that fails stops the run (`ev=card_failed`; cards not started are cancelled). A
card that fails is deleted, including one an earlier run drew before its text turned private;
cards already drawn stay for the next run. Folders of cards no longer in the set are deleted.
With `--only`, the other cards' manifest rows are kept, so the site still shows the whole set.
Each Chrome runs on its own throwaway profile. Each step logs one `ev=` line on stderr.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

REPO = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
sys.path.insert(0, str(REPO / "src"))

from knowledge_agents.catalog.cards import SIZES, Card, card_html, cards  # noqa: E402
from knowledge_agents.catalog.leaks import private_markers, scan_text  # noqa: E402
from knowledge_agents.catalog.vault import load_vault  # noqa: E402

CHROME = os.environ.get("CHROME_BIN", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
TIMEOUT = 60
DEFAULT_WORKERS = 4
# A fresh profile otherwise runs first-run setup, component updates and sync on every draw; with
# those on, drawing side by side kept exiting 2 while closing (docs/issues/card-drawing-crash.md).
QUIET_FLAGS = ["--no-first-run", "--no-default-browser-check", "--disable-extensions",
               "--disable-component-update", "--disable-background-networking", "--disable-sync",
               "--disable-features=Translate,OptimizationHints,MediaRouter"]


class CardsError(Exception):
    """A card that cannot be drawn; the message names the fix."""


def log(ev: str, **kv) -> None:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    parts = [f"{k}={v}" if " " not in str(v) else f'{k}="{v}"' for k, v in kv.items()]
    print(f"{ts} pid={os.getpid()} ev={ev} " + " ".join(parts), file=sys.stderr, flush=True)


def png_size(path: Path) -> tuple[int, int]:
    head = path.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise CardsError(f"{path} is not a PNG")
    return struct.unpack(">II", head[16:24])


def _run_chrome(html_path: Path, png: Path, width: int, height: int) -> subprocess.CompletedProcess:
    # Each Chrome gets its own throwaway profile, so the ones drawing side by side never share
    # a profile lock or its start-up work (the crash in docs/issues/card-drawing-crash.md).
    profile = tempfile.mkdtemp(prefix="cards-chrome-")
    cmd = [CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
           f"--user-data-dir={profile}", *QUIET_FLAGS, f"--window-size={width},{height}", f"--screenshot={png}",
           "--dump-dom", html_path.as_uri()]
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        log("draw_timeout", card=html_path.parent.name, size=f"{width}x{height}", seconds=TIMEOUT)
        raise CardsError(f"Chrome took over {TIMEOUT}s on {html_path}. Fix: quit stuck Chrome "
                         "processes (`pkill -f -- --headless`) and run again")
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def _drawn_despite_exit(result: subprocess.CompletedProcess, png: Path, width: int, height: int) -> bool:
    """Chrome wrote the whole PNG and the page's fit mark, then crashed while closing.

    Headless Chrome 158 often exits 2 after "Teardown watchdog expired", once the screenshot is
    already on disk. The picture is good, so the draw counts; the crash is logged and counted."""
    if result.returncode == 0 or "bytes written to file" not in result.stdout + result.stderr:
        return False
    if "data-fit=" not in result.stdout or not png.exists():
        return False
    try:
        return png_size(png) == (width, height)
    except (OSError, CardsError):
        return False


def draw(html_path: Path, png: Path, width: int, height: int) -> str:
    """Screenshot the page at exactly width x height and return the fit mark the page set."""
    if not Path(CHROME).exists():
        raise CardsError(f"no Chrome at {CHROME}. Fix: install Google Chrome, or set CHROME_BIN")
    log("draw_start", card=html_path.parent.name, size=f"{width}x{height}")
    result = _run_chrome(html_path, png, width, height)
    if _drawn_despite_exit(result, png, width, height):
        log("draw_teardown_crash", card=html_path.parent.name, size=f"{width}x{height}", exit=result.returncode)
        result = subprocess.CompletedProcess(result.args, 0, result.stdout, result.stderr)
    if result.returncode != 0 or not png.exists():
        log("draw_retry", card=html_path.parent.name, size=f"{width}x{height}", exit=result.returncode,
            msg=result.stderr[-120:].replace("\n", " "))
        png.unlink(missing_ok=True)
        result = _run_chrome(html_path, png, width, height)
        if _drawn_despite_exit(result, png, width, height):
            log("draw_teardown_crash", card=html_path.parent.name, size=f"{width}x{height}", exit=result.returncode)
            result = subprocess.CompletedProcess(result.args, 0, result.stdout, result.stderr)
    if result.returncode != 0 or not png.exists():
        raise CardsError(f"Chrome exited {result.returncode} twice on {html_path}: {result.stderr[-300:]}. "
                         "Fix: quit stuck Chrome processes (`pkill -f -- --headless`) and run again; "
                         "cards already drawn are kept")
    fit = "ok" if 'data-fit="ok"' in result.stdout else "overflow" if 'data-fit="overflow"' in result.stdout else "unknown"
    log("draw_end", card=html_path.parent.name, size=f"{width}x{height}", fit=fit)
    return fit


def _already_drawn(html_path: Path, png: Path, page: str, size: tuple[int, int]) -> bool:
    """The same page was drawn before and its PNG is there at the right size."""
    if not (html_path.exists() and png.exists()):
        return False
    try:
        return html_path.read_text(encoding="utf-8") == page and png_size(png) == size
    except (OSError, CardsError):
        return False


def draw_card(card: Card, out: Path, markers: dict[str, str]) -> dict:
    pages = {(w, h): card_html(card, w, h) for w, h in SIZES}
    folder = out / card.id
    for page in pages.values():  # check every size before anything of this card is written
        hits = scan_text(page + card.alt, markers)
        if hits:
            shutil.rmtree(folder, ignore_errors=True)  # an earlier run may have drawn it while public
            raise CardsError(f"card {card.id} holds private text: {'; '.join(hits)}. Fix: the claim, "
                             "question, speaker or video note it comes from")
    folder.mkdir(parents=True, exist_ok=True)
    files = {}
    try:
        for (width, height), page in pages.items():
            name = f"{width}x{height}"
            html_path, png = folder / f"{name}.html", folder / f"{name}.png"
            if _already_drawn(html_path, png, page, (width, height)):
                log("card_reused", card=card.id, size=name)
                files[name] = png.name
                continue
            html_path.unlink(missing_ok=True)  # written back only once its PNG is drawn and checked
            png.unlink(missing_ok=True)  # so an old picture can never pass for the new one
            tmp_html = folder / f"{name}.next.html"
            tmp_html.write_text(page, encoding="utf-8")
            fit = draw(tmp_html, png, width, height)
            if fit != "ok":
                raise CardsError(f"card {card.id} at {name}: the text does not fit (fit={fit}). Fix: "
                                 f"shorten the claim's statement or the question, or open {tmp_html} to see it")
            got = png_size(png)
            if got != (width, height):
                raise CardsError(f"{png} is {got[0]}x{got[1]}, not {name}. Fix: check that Chrome honours "
                                 "--force-device-scale-factor=1 on this display")
            tmp_html.replace(html_path)
            log("rendered", card=card.id, png=png.relative_to(REPO) if png.is_relative_to(REPO) else png,
                size=name, kb=png.stat().st_size // 1024)
            files[name] = png.name
    except BaseException:  # a failed check, an OS error or Ctrl-C alike
        shutil.rmtree(folder, ignore_errors=True)  # never keep part of a card that failed
        raise
    return {"id": card.id, "question_id": card.question_id, "question": card.question,
            "alt": card.alt, "link": card.link, "files": files}


def _workers() -> int:
    raw = os.environ.get("CARD_WORKERS", str(DEFAULT_WORKERS))
    if not raw.isdigit() or int(raw) < 1:
        raise CardsError(f"CARD_WORKERS is {raw!r}, not a whole number of 1 or more. Fix: unset it "
                         f"(default {DEFAULT_WORKERS}) or set e.g. CARD_WORKERS=2")
    return int(raw)


def _manifest_rows(manifest: Path) -> list[dict]:
    if not manifest.exists():
        return []
    try:
        return list(json.loads(manifest.read_text(encoding="utf-8")).get("cards", []))
    except (OSError, ValueError, AttributeError) as exc:
        raise CardsError(f"{manifest} could not be read ({exc}). Fix: run `make cards` without ONLY "
                         "to draw the whole set again")


def build(vault_dir: Path, out: Path, only: list[str]) -> int:
    vault = load_vault(vault_dir)
    made, skipped = cards(vault)
    for reason in skipped:
        log("card_skipped", msg=reason)
    if only:
        unknown = sorted(set(only) - {c.id for c in made})
        if unknown:
            raise CardsError(f"no card for {', '.join(unknown)}: not a public claim that answers a "
                             "public question (see the ev=card_skipped lines)")
        made = [c for c in made if c.id in only]
    workers = _workers()
    markers = private_markers(vault)
    out.mkdir(parents=True, exist_ok=True)
    manifest = out / "manifest.json"
    # With --only, the other cards' rows are carried over, so the site keeps the whole set.
    earlier = _manifest_rows(manifest) if only else []
    manifest.unlink(missing_ok=True)  # a half run must never read as a full set
    keep = {c.id for c in made}
    for old in [] if only else out.iterdir():  # with --only, other cards are not stale
        if old.is_dir() and old.name not in keep:
            shutil.rmtree(old)
            log("card_removed", card=old.name)
    drawn: dict[str, dict] = {}
    failures: list[str] = []
    pool = ThreadPoolExecutor(max_workers=workers)
    try:
        futures = {pool.submit(draw_card, card, out, markers): card for card in made}
        for future in as_completed(futures):
            card = futures[future]
            try:
                drawn[card.id] = future.result()
            except CardsError as exc:
                failures.append(str(exc))
                log("card_failed", card=card.id, msg=str(exc)[:200])
                # Stop at the first failure by leaving the loop. Cancelling inside it hangs:
                # as_completed is never told about futures dropped from the queue, so it waits forever
                # (2026-12-02, docs/issues/card-drawing-crash.md).
                break
    finally:
        pool.shutdown(wait=True, cancel_futures=True)  # cards already drawing finish; the rest never start
    if failures:
        raise CardsError(f"{len(failures)} card(s) failed; the first: {failures[0]}")
    rows = [drawn[c.id] for c in made]
    if only:
        rows += [r for r in earlier if r.get("id") not in drawn and (out / str(r.get("id"))).is_dir()]
    manifest.write_text(json.dumps({"cards": rows}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    log("cards_built", cards=len(rows), pngs=len(rows) * len(SIZES), skipped=len(skipped), out=out)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build", help="draw the cards")
    b.add_argument("--vault", type=Path, default=REPO / "vault")
    b.add_argument("--out", type=Path, default=REPO / "build" / "cards")
    b.add_argument("--only", nargs="*", default=[], help="claim ids to draw; default every card")
    args = parser.parse_args(argv)
    try:
        return build(args.vault.resolve(), args.out.resolve(), args.only)
    except CardsError as exc:
        log("cards_error", msg=str(exc)[:200])
        print(f"cards: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
