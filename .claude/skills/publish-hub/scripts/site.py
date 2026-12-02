"""Build the question catalog into a static site with Quartz, from public notes only.

    python .claude/skills/publish-hub/scripts/site.py build [--vault vault] [--out build/site]

Steps, each logged as one `ev=` line on stderr:

1. Refuse unless `vault-check` is clean (a broken vault makes a broken site).
2. Copy only `visibility: public` notes, plus `index.md`, into a fresh `--content` folder
   (outside the repo, since Quartz skips git-ignored files).
   `vault/private/` and every private note stay out by construction.
3. Make sure Quartz is checked out at the pinned tag in `build/quartz`, with its packages.
4. Copy our `quartz.config.yaml` into it and run `npx quartz build` on the clean copy.
5. Search every built file for the id and title of each private note. Any hit fails the build
   and deletes the output, so a leak never stays on disk where a server could serve it.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

REPO = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
sys.path.insert(0, str(REPO / "src"))

from knowledge_agents.catalog.check import check_vault  # noqa: E402
from knowledge_agents.catalog import graph, review_page  # noqa: E402
from knowledge_agents.catalog.cards import PICTURES_DIR, gallery_markdown  # noqa: E402
from knowledge_agents.catalog.flow import flow_page  # noqa: E402
from knowledge_agents.catalog.leaks import private_markers  # noqa: E402
from knowledge_agents.catalog.vault import Vault, load_vault, split_frontmatter  # noqa: E402

SKILL = Path(__file__).resolve().parents[1]
QUARTZ_TAG = "v5.3.1"
QUARTZ_REPO = "https://github.com/jackyzha0/quartz.git"
NODE_MAJOR = 22
# /usr/bin/git stops with exit 69 until the Xcode licence is accepted; this one does not.
CLT_GIT = "/Library/Developer/CommandLineTools/usr/bin/git"
SITE_PAGES = ("index.md",)  # vault-root pages that go on the site
# Quartz always skips git-ignored files (`gitignore: true` in quartz/util/glob.ts), and build/ is
# git-ignored, so the clean copy of public notes must sit outside the repo.
DEFAULT_CONTENT = Path.home() / "Library" / "Caches" / "knowledge-agents" / "site-content"
CARDS_DIR = REPO / "build" / "cards"  # drawn by .claude/skills/make-cards/scripts/cards.py
LOCAL_BASE_URL = "127.0.0.1:7140"  # what quartz.config.yaml says; `publish` swaps it
# GitHub Pages for this public repo. The account's user site has a custom domain, so project
# sites are served under it (`gh api repos/omars-lab/knowledge-agents/pages` shows html_url).
PAGES_BASE_URL = "blog.bytesofpurpose.com/knowledge-agents"
PAGES_BRANCH = "gh-pages"


class SiteError(Exception):
    """A step that cannot go on; the message names the fix."""


def log(ev: str, **kv) -> None:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    parts = [f"{k}={v}" if " " not in str(v) else f'{k}="{v}"' for k, v in kv.items()]
    print(f"{ts} pid={os.getpid()} ev={ev} " + " ".join(parts), file=sys.stderr, flush=True)


def git_bin() -> str:
    return CLT_GIT if Path(CLT_GIT).exists() else "git"


def node_bin_dir() -> Path:
    """The bin folder of a Node 22 install. Bare `node` here is v18 and Quartz needs 22."""
    override = os.environ.get("NODE22_BIN")
    candidates = [Path(override)] if override else []
    candidates += sorted((Path.home() / ".nvm/versions/node").glob(f"v{NODE_MAJOR}.*/bin"), reverse=True)
    for bin_dir in candidates:
        if (bin_dir / "node").exists() and (bin_dir / "npx").exists():
            return bin_dir
    raise SiteError(
        f"no Node {NODE_MAJOR} found under ~/.nvm/versions/node. Fix: `nvm install {NODE_MAJOR}`, "
        f"or set NODE22_BIN to the bin folder of a Node {NODE_MAJOR} install"
    )


def run(cmd: list[str], cwd: Path, env: dict[str, str]) -> None:
    log("run_start", cmd=cmd[0] + "_" + (cmd[1] if len(cmd) > 1 else ""), cwd=cwd.name)
    result = subprocess.run(cmd, cwd=cwd, env=env)
    log("run_end", cmd=cmd[0] + "_" + (cmd[1] if len(cmd) > 1 else ""), exit=result.returncode)
    if result.returncode != 0:
        raise SiteError(f"`{' '.join(cmd)}` exited {result.returncode} in {cwd}; its output is above")


def ensure_quartz(quartz: Path, env: dict[str, str]) -> None:
    if not (quartz / "package.json").exists():
        quartz.parent.mkdir(parents=True, exist_ok=True)
        run([git_bin(), "clone", "--depth", "1", "--branch", QUARTZ_TAG, QUARTZ_REPO, str(quartz)],
            cwd=quartz.parent, env=env)
    tag = subprocess.run([git_bin(), "describe", "--tags", "--exact-match"], cwd=quartz,
                         capture_output=True, text=True).stdout.strip()
    if tag != QUARTZ_TAG:
        raise SiteError(
            f"{quartz} is at {tag or 'an untagged commit'}, not {QUARTZ_TAG}. "
            f"Fix: delete {quartz} and build again, and it is cloned at {QUARTZ_TAG}"
        )
    if not (quartz / "node_modules").exists():
        run(["npm", "ci", "--no-audit", "--no-fund"], cwd=quartz, env=env)
    log("quartz_ready", tag=tag)


BLOCK_START = ("#", "-", "*", ">", "|", "```", "<", "%%")


def unwrap(body: str) -> str:
    """Join hard-wrapped prose lines. Quartz turns every newline inside a paragraph into a line
    break, so a note wrapped at 100 columns breaks mid-sentence on the page. Lists, headings,
    tables, quotes, code and comments are left as they are."""
    out: list[str] = []
    in_code = False
    for line in body.split("\n"):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
        prev = out[-1].strip() if out else ""
        joinable = (not in_code and stripped and prev and not line.startswith((" ", "\t"))
                    and not stripped.startswith(BLOCK_START) and not stripped[:1].isdigit()
                    and not prev.startswith(BLOCK_START) and not prev[:1].isdigit())
        if joinable:
            out[-1] = out[-1].rstrip() + " " + stripped
        else:
            out.append(line)
    return "\n".join(out)


GLANCE = "## At a glance"


def glance_first(body: str) -> str:
    """The generated block sits after the hand-written text, but on the site the "At a glance"
    box is the first thing a reader sees."""
    at = body.find(GLANCE)
    if at < 0:
        return body
    end = body.find("\n## ", at + len(GLANCE))
    end = len(body) if end < 0 else end + 1
    section = body[at:end].rstrip() + "\n\n"
    return section + (body[:at] + body[end:]).lstrip("\n")


def site_text(note) -> str:
    """The note as the site shows it. Quartz titles a page by `title`, else the file name (an id
    like q-benchmarks-trusted), so the question or name becomes the title. `depends_on` reads as
    raw JSON in the properties box, so it becomes an "Answer these first" list of links."""
    meta = dict(note.meta)
    meta.setdefault("title", next((str(meta[k]) for k in ("question", "name", "statement") if meta.get(k)),
                                  note.id))
    body = unwrap(note.body)
    first = body.lstrip("\n").split("\n", 1)
    if first[0].strip() == f"# {meta['title']}".strip():  # Quartz already prints the title
        body = first[1] if len(first) > 1 else ""
    body = glance_first(body)
    meta.pop("search_terms", None)  # shown in "Where it's discussed on the web" instead
    deps = meta.pop("depends_on", None) or []
    if deps:
        lines = ["## Answer these first", ""]
        for dep in deps:
            dep_id, reason = (dep.get("id"), dep.get("reason")) if isinstance(dep, dict) else (dep, None)
            lines.append(f"- [[{dep_id}]]" + (f": {reason}" if reason else ""))
        block = "\n".join(lines) + "\n\n"
        at = body.find("## Answers")
        body = body[:at] + block + body[at:] if at >= 0 else body.rstrip() + "\n\n" + block
    front = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True)
    return f"---\n{front}---\n{body}"


def copy_public(vault: Vault, content: Path) -> int:
    if content.exists():
        shutil.rmtree(content)
    content.mkdir(parents=True)
    count = 0
    for note in vault.notes.values():
        if not note.public or note.in_private_dir:
            continue
        if note.kind == "concept" and note.meta.get("state") != "accepted":
            continue  # a proposed concept is half-reviewed: never on the site
        dest = content / note.path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(site_text(note), encoding="utf-8")
        count += 1
    for page in SITE_PAGES:
        if page in vault.pages:
            text = vault.pages[page]
            if page == "index.md":  # point readers at the connections view
                link = "See [[flow|how the questions connect]]: what each one helps answer, and what to answer first.\n\n"
                if text.startswith("---\n"):
                    meta, body = split_frontmatter(text)
                    text = f"---\n{yaml.safe_dump(meta, sort_keys=False)}---\n{link}{body.lstrip()}"
                else:
                    text = link + text
            (content / page).write_text(text, encoding="utf-8")
    (content / "flow.md").write_text(flow_markdown(vault), encoding="utf-8")
    copy_cards(vault, content)
    return count


def copy_cards(vault: Vault, content: Path, cards_dir: Path = CARDS_DIR) -> int:
    """The cards page and its square PNGs, when `make cards` has drawn them. Only cards for
    claims that are public now are copied, so a claim made private since drops out."""
    manifest = cards_dir / "manifest.json"
    if not manifest.exists():
        log("site_cards", cards=0, msg="no cards drawn yet; run make cards to add the page")
        return 0
    rows = [r for r in json.loads(manifest.read_text(encoding="utf-8"))["cards"]
            if r["id"] in vault.notes and vault.notes[r["id"]].public
            and not vault.notes[r["id"]].in_private_dir]
    for row in rows:
        for name in row["files"].values():
            dest = content / PICTURES_DIR / row["id"] / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(cards_dir / row["id"] / name, dest)
    (content / "cards.md").write_text(gallery_markdown(rows), encoding="utf-8")
    log("site_cards", cards=len(rows))
    return len(rows)


def flow_markdown(vault: Vault) -> str:
    questions = [q for q in vault.of_kind("question", public_only=True) if not q.in_private_dir]
    edges = {q.id: graph.depends_on(q.meta) for q in questions}
    labels = {q.id: str(q.meta.get("question") or q.id) for q in questions}
    front = yaml.safe_dump({"title": "How the questions connect"}, sort_keys=False)
    return f"---\n{front}---\n{flow_page(edges, labels)}"


def scan_output(public: Path, markers: dict[str, str]) -> list[str]:
    hits = []
    for path in public.rglob("*"):
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue  # images and fonts
        for marker, source in markers.items():
            if marker in text:
                hits.append(f"{path.relative_to(public)} holds '{marker}' from {source}")
    return hits


def write_config(quartz: Path, base_url: str | None) -> None:
    """Copy our Quartz settings into the checkout, swapping in the address the site is served at."""
    text = (SKILL / "quartz.config.yaml").read_text()
    if base_url:
        line = f"  baseUrl: {LOCAL_BASE_URL}\n"
        if line not in text:
            raise SiteError(f"quartz.config.yaml has no '{line.strip()}' line to replace. Fix: put "
                            "the local baseUrl back, or change LOCAL_BASE_URL in site.py to match")
        text = text.replace(line, f"  baseUrl: {base_url}\n")
    (quartz / "quartz.config.yaml").write_text(text)


def add_local_pages(vault: Vault, public: Path, base_url: str | None) -> bool:
    """The yes/no page, on the local build only: its buttons post through this Mac's comment
    server, so on the published site they could never work. Returns whether it was added."""
    if base_url is not None:
        return False
    (public / review_page.PAGE).write_text(review_page.page_html(vault), encoding="utf-8")
    log("site_review_page", waiting=len(review_page.items(vault)), page=review_page.PAGE)
    return True


def build(vault_dir: Path, out: Path, content: Path, base_url: str | None = None) -> int:
    if content.is_relative_to(REPO):
        raise SiteError(f"--content {content} is inside the repo, where Quartz skips git-ignored "
                        f"files and may find none. Fix: use a folder outside it (default {DEFAULT_CONTENT})")
    vault = load_vault(vault_dir)
    report = check_vault(vault)
    if report.problems:
        for problem in report.problems:
            print(problem, file=sys.stderr)
        raise SiteError(f"vault-check found {len(report.problems)} problems (listed above). Fix: "
                        "`make vault-check` until clean, then build again")

    public, quartz = out / "public", REPO / "build" / "quartz"
    copied = copy_public(vault, content)
    private = sum(1 for n in vault.notes.values() if not n.public or n.in_private_dir)
    log("site_copy", public_notes=copied, private_left_out=private,
        proposed_concepts_left_out=len(vault.notes) - copied - private, content=content)

    env = dict(os.environ, PATH=f"{node_bin_dir()}{os.pathsep}{os.environ.get('PATH', '')}")
    ensure_quartz(quartz, env)
    write_config(quartz, base_url)
    if public.exists():
        shutil.rmtree(public)
    run(["npx", "quartz", "build", "--directory", str(content), "--output", str(public)], cwd=quartz, env=env)

    sources = sorted(p.relative_to(content).as_posix() for p in content.rglob("*.md"))
    missing = [s for s in sources if not (public / (s[: -len(".md")] + ".html")).exists()]
    if missing:
        raise SiteError(f"Quartz built no page for {len(missing)} of {len(sources)} notes "
                        f"(first: {missing[0]}). Fix: run `npx quartz build --verbose` in build/quartz "
                        "and look for why those files were skipped")

    add_local_pages(vault, public, base_url)
    markers = private_markers(vault)
    hits = scan_output(public, markers)
    if hits:
        shutil.rmtree(public)
        for hit in hits:
            print(hit, file=sys.stderr)
        raise SiteError(f"{len(hits)} private strings reached the built site (listed above); the "
                        "output was deleted. Fix: find how they got into a public note or page")
    pages = sum(1 for _ in public.rglob("*.html"))
    log("site_build", pages=pages, private_markers=len(markers), leaks=0, out=public,
        base_url=base_url or LOCAL_BASE_URL)
    return 0


def git(args: list[str], cwd: Path) -> str:
    result = subprocess.run([git_bin(), *args], cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        raise SiteError(f"`git {' '.join(args)}` exited {result.returncode}: {result.stderr.strip()[:300]}")
    return result.stdout.strip()


def publish(vault_dir: Path, content: Path, scratch: Path, push: bool) -> int:
    """Build for GitHub Pages, then commit the output to the gh-pages branch in a throwaway
    worktree (the shared checkout is never switched) and push it."""
    out = REPO / "build" / "site-publish"
    build(vault_dir, out, content, base_url=PAGES_BASE_URL)
    public = out / "public"

    tree = scratch / "gh-pages"
    if tree.exists():
        git(["worktree", "remove", "--force", str(tree)], REPO)
    if git(["ls-remote", "--heads", "origin", PAGES_BRANCH], REPO):
        git(["fetch", "origin", PAGES_BRANCH], REPO)
        git(["worktree", "add", "--detach", str(tree), "FETCH_HEAD"], REPO)
    else:
        git(["worktree", "add", "--detach", str(tree)], REPO)
        git(["checkout", "--orphan", "pages-build"], tree)
    try:
        for item in tree.iterdir():
            if item.name == ".git":
                continue
            shutil.rmtree(item) if item.is_dir() else item.unlink()
        shutil.copytree(public, tree, dirs_exist_ok=True)
        (tree / ".nojekyll").write_text("")  # Pages would otherwise drop folders starting with _
        git(["add", "--all", "."], tree)  # a throwaway worktree that holds only the built site
        if not git(["status", "--porcelain"], tree):
            log("site_publish", changed=0, msg="the published site already matches this build")
            return 0
        source = git(["rev-parse", "--short", "HEAD"], REPO)
        git(["commit", "-q", "-m", f"Site build from {source}"], tree)
        commit = git(["rev-parse", "HEAD"], tree)
        if push:
            git(["push", "origin", f"HEAD:refs/heads/{PAGES_BRANCH}"], tree)
        log("site_publish", changed=1, commit=commit[:12], pushed=int(push), url=f"https://{PAGES_BASE_URL}/")
    finally:
        git(["worktree", "remove", "--force", str(tree)], REPO)
        if git(["branch", "--list", "pages-build"], REPO):
            git(["branch", "-D", "pages-build"], REPO)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build", help="build the site from public notes only")
    b.add_argument("--vault", type=Path, default=REPO / "vault")
    b.add_argument("--out", type=Path, default=REPO / "build" / "site")
    b.add_argument("--content", type=Path, default=DEFAULT_CONTENT,
                   help="where the clean copy of public notes goes; must be outside the repo")
    p = sub.add_parser("publish", help="build for GitHub Pages and push it to the gh-pages branch")
    p.add_argument("--vault", type=Path, default=REPO / "vault")
    p.add_argument("--content", type=Path, default=DEFAULT_CONTENT)
    p.add_argument("--scratch", type=Path, default=Path.home() / "Library" / "Caches" / "knowledge-agents",
                   help="where the throwaway gh-pages worktree goes; outside the repo")
    p.add_argument("--no-push", action="store_true", help="commit on the throwaway worktree, don't push")
    args = parser.parse_args(argv)
    try:
        if args.command == "publish":
            return publish(args.vault.resolve(), args.content.resolve(), args.scratch.resolve(),
                           push=not args.no_push)
        return build(args.vault.resolve(), args.out.resolve(), args.content.resolve())
    except SiteError as exc:
        log("site_error", msg=str(exc)[:200])
        print(f"site: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
