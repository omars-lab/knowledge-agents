#!/usr/bin/env python3
"""Fail if a tracked file holds something that must not be in this public repo.

Checks every file git tracks (or the paths given) for:
  - a home folder path (/Users/<name>/...);
  - an email address that is not a placeholder or no-reply address;
  - a notebook with saved outputs (they can hold printed note text).

The catalog's own rules (raw transcripts, quote length, private notes) are added by
`make vault-check` on top of this one.

Usage:
    python scripts/public_check.py            # all tracked files
    python scripts/public_check.py FILE...    # just these (pre-commit passes the staged files)
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

# A real user name: not "Shared", and not a "..." placeholder.
HOME_RE = re.compile(r"/Users/(?!Shared\b)[A-Za-z0-9_-][A-Za-z0-9._-]*/")
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")

# Addresses that are safe to publish: placeholders and no-reply addresses.
EMAIL_OK = re.compile(
    r"@(example\.(com|org|net)|localhost(\.dev)?|local|[A-Za-z0-9.-]+\.test|company\.com|email\.com"
    r"|users\.noreply\.github\.com)$"
    r"|^noreply@anthropic\.com$"
    r"|^git@github\.com$",
    re.IGNORECASE,
)

# Files whose job is to hold the patterns this check looks for.
SKIP = {"scripts/public_check.py"}


def log(ev: str, **kv: str) -> None:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    fields = " ".join(f"{k}={v}" for k, v in kv.items())
    print(f"{ts} ev={ev} {fields}", file=sys.stderr)


def tracked_files() -> list[str]:
    git = "/Library/Developer/CommandLineTools/usr/bin/git"
    if not Path(git).exists():
        git = "git"
    out = subprocess.run([git, "-C", str(REPO), "ls-files", "-z"], check=True, capture_output=True)
    return [p for p in out.stdout.decode().split("\0") if p]


def notebook_has_outputs(text: str) -> bool:
    nb = json.loads(text)
    return any(c.get("outputs") or c.get("execution_count") for c in nb.get("cells", []) if c.get("cell_type") == "code")


def check(rel: str) -> list[str]:
    path = REPO / rel
    if rel in SKIP or not path.is_file():
        return []
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return []  # binary file

    problems = []
    for n, line in enumerate(text.splitlines(), 1):
        if HOME_RE.search(line):
            problems.append(f"{rel}:{n} home folder path; use $HOME, ~ or an env var")
        for m in EMAIL_RE.finditer(line):
            if not EMAIL_OK.search(m.group(0)):
                problems.append(f"{rel}:{n} email address; use a no-reply or example.com address")
    if rel.endswith(".ipynb") and notebook_has_outputs(text):
        problems.append(f"{rel} saved notebook outputs; run: python scripts/clean_notebooks.py {rel}")
    return problems


def main() -> int:
    paths = sys.argv[1:] or tracked_files()
    problems = [p for rel in paths for p in check(rel)]
    for p in problems:
        print(f"public-check: {p}")
    log("public_check", files=str(len(paths)), problems=str(len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
