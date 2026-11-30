"""Make one NotePlan note's claims public, only after Omar has read them.

    python .claude/skills/ingest-source/scripts/promote_note.py <note id>        # show what would go public
    python .claude/skills/ingest-source/scripts/promote_note.py <note id> --go   # do it

Without --go it prints every file that would leave vault/private/, with its text, and changes
nothing: that print is what Omar reads before saying yes. With --go it first promotes the note in
a copy of the vault, rebuilds the generated sections there and runs every vault rule (private
text, links to private notes, ids). Only when the copy is clean does it do the same in the real
vault. Never run --go without Omar's OK for that note in the chat.

Logs go to stderr and build/logs/ingest.log as ev= lines, with the note's id only.
"""

from __future__ import annotations

import argparse
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import fetch_captions as fc  # noqa: E402  (same folder; it also puts src/ on the path)

from knowledge_agents.catalog import generate, promote  # noqa: E402
from knowledge_agents.catalog.check import check_vault  # noqa: E402
from knowledge_agents.catalog.vault import load_vault  # noqa: E402


def promote_in(root: Path, nid: str) -> list[str]:
    """Promote `nid` in the vault at root, rebuild, and return the vault's problems."""
    promote.apply(root, promote.plan(load_vault(root), nid))
    generate.write(load_vault(root))
    return [str(p) for p in check_vault(load_vault(root)).problems]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("note_id")
    ap.add_argument("--go", action="store_true", help="write it (only with Omar's OK for this note)")
    ap.add_argument("--vault", type=Path, default=fc.REPO / "vault")
    args = ap.parse_args()
    nid = args.note_id
    try:
        moves = promote.plan(load_vault(args.vault), nid)
    except promote.PromoteError as exc:
        fc.log("error", note=nid, msg=str(exc))
        return 1
    if not args.go:
        for m in moves:
            print(f"\n===== {m.public_path} =====\n{m.text}")
        fc.log("promote_preview", note=nid, files=len(moves),
               msg="nothing written; read the text above, then run again with --go once Omar says yes")
        return 0
    with tempfile.TemporaryDirectory() as tmp:
        trial = Path(tmp) / "vault"
        shutil.copytree(args.vault, trial)
        problems = promote_in(trial, nid)
    if problems:
        for p in problems:
            fc.log("vault_problem", note=nid, msg=p)
        fc.log("error", note=nid, problems=len(problems),
               msg="promoting it in a copy of the vault broke a rule; the real vault is unchanged. Fix the private notes and try again")
        return 1
    problems = promote_in(args.vault, nid)
    fc.log("promoted", note=nid, files=len(moves), vault_problems=len(problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
