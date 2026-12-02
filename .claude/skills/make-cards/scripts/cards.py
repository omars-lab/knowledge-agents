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

A card that fails is deleted; cards already drawn stay for the next run. Folders of cards no
longer in the set are deleted. Each step logs one `ev=` line on stderr.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import struct
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

REPO = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
sys.path.insert(0, str(REPO / "src"))

from knowledge_agents.catalog.cards import SIZES, Card, card_html, cards  # noqa: E402
from knowledge_agents.catalog.leaks import private_markers, scan_text  # noqa: E402
from knowledge_agents.catalog.vault import load_vault  # noqa: E402

CHROME = os.environ.get("CHROME_BIN", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
TIMEOUT = 60
WORKERS = int(os.environ.get("CARD_WORKERS", "4"))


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
    cmd = [CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
           f"--window-size={width},{height}", f"--screenshot={png}", "--dump-dom", html_path.as_uri()]
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        log("draw_timeout", card=html_path.parent.name, size=f"{width}x{height}", seconds=TIMEOUT)
        raise CardsError(f"Chrome took over {TIMEOUT}s on {html_path}. Fix: quit stuck Chrome "
                         "processes (`pkill -f -- --headless`) and run again")


def draw(html_path: Path, png: Path, width: int, height: int) -> str:
    """Screenshot the page at exactly width x height and return the fit mark the page set."""
    if not Path(CHROME).exists():
        raise CardsError(f"no Chrome at {CHROME}. Fix: install Google Chrome, or set CHROME_BIN")
    log("draw_start", card=html_path.parent.name, size=f"{width}x{height}")
    result = _run_chrome(html_path, png, width, height)
    if result.returncode != 0 or not png.exists():
        log("draw_retry", card=html_path.parent.name, size=f"{width}x{height}", exit=result.returncode,
            msg=result.stderr[-120:].replace("\n", " "))
        png.unlink(missing_ok=True)
        result = _run_chrome(html_path, png, width, height)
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
    for page in pages.values():  # check every size before anything of this card is written
        hits = scan_text(page + card.alt, markers)
        if hits:
            raise CardsError(f"card {card.id} holds private text: {'; '.join(hits)}. Fix: the claim, "
                             "question, speaker or video note it comes from")
    folder = out / card.id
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
    except CardsError:
        shutil.rmtree(folder, ignore_errors=True)  # never keep part of a card that failed
        raise
    return {"id": card.id, "question_id": card.question_id, "question": card.question,
            "alt": card.alt, "link": card.link, "files": files}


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
    markers = private_markers(vault)
    out.mkdir(parents=True, exist_ok=True)
    (out / "manifest.json").unlink(missing_ok=True)  # a half run must never read as a full set
    keep = {c.id for c in made}
    for old in [] if only else out.iterdir():  # with --only, other cards are not stale
        if old.is_dir() and old.name not in keep:
            shutil.rmtree(old)
            log("card_removed", card=old.name)
    with ThreadPoolExecutor(max_workers=max(1, WORKERS)) as pool:
        rows = list(pool.map(lambda card: draw_card(card, out, markers), made))
    (out / "manifest.json").write_text(json.dumps({"cards": rows}, indent=2, ensure_ascii=False) + "\n",
                                       encoding="utf-8")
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
