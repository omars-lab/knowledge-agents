#!/usr/bin/env python3
"""Make Jupyter notebooks safe for this public repo.

Clears every cell's saved outputs and execution count (outputs can hold printed note text),
and replaces the home folder with ``~`` in the cell sources.

Usage:
    python scripts/clean_notebooks.py notebooks/*.ipynb          # rewrite in place
    python scripts/clean_notebooks.py --check notebooks/*.ipynb  # exit 1 if any needs cleaning
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HOME_RE = re.compile(r"/Users/[A-Za-z0-9._-]+")


def clean(nb: dict) -> dict:
    for cell in nb.get("cells", []):
        if cell.get("cell_type") == "code":
            cell["outputs"] = []
            cell["execution_count"] = None
        src = cell.get("source", [])
        if isinstance(src, str):
            cell["source"] = HOME_RE.sub("~", src)
        else:
            cell["source"] = [HOME_RE.sub("~", line) for line in src]
    return nb


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--check", action="store_true", help="report only; exit 1 if any file would change")
    args = parser.parse_args()

    dirty = []
    for path in args.paths:
        original = path.read_text(encoding="utf-8")
        cleaned = json.dumps(clean(json.loads(original)), indent=1, ensure_ascii=False) + "\n"
        if cleaned == original:
            continue
        dirty.append(path)
        if not args.check:
            path.write_text(cleaned, encoding="utf-8")
            print(f"ev=notebook_cleaned path={path}")

    if args.check and dirty:
        for path in dirty:
            print(f"ev=notebook_dirty path={path} fix=\"python scripts/clean_notebooks.py {path}\"", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
