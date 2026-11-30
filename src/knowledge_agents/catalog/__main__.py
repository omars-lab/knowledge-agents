"""Command line for the catalog.

    python -m knowledge_agents.catalog check [--vault vault]   # make vault-check
    python -m knowledge_agents.catalog build [--vault vault]   # make vault-build
    python -m knowledge_agents.catalog export [--out build/catalog/export.json]   # make catalog-export

Logs go to stderr in the ev=key=value shape; problems go to stdout, one per line.
"""

from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from knowledge_agents.catalog import generate
from knowledge_agents.catalog.check import check_vault
from knowledge_agents.catalog.export import ExportError, load_manifest, write_export
from knowledge_agents.catalog.vault import load_vault


def log(ev: str, **kv) -> None:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    fields = " ".join(f"{k}={v}" for k, v in kv.items())
    print(f"{ts} pid={os.getpid()} ev={ev} {fields}".rstrip(), file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m knowledge_agents.catalog")
    parser.add_argument("command", choices=["check", "build", "export"])
    parser.add_argument("--vault", default="vault", help="vault folder (default: vault)")
    parser.add_argument("--out", default="build/catalog/export.json", help="export: where to write it")
    parser.add_argument("--cards", default="build/cards", help="export: the folder make cards wrote")
    args = parser.parse_args(argv)

    root = Path(args.vault)
    if not root.is_dir():
        log("vault_missing", path=root)
        print(f"vault-check: no vault folder at {root}. Run from the repo root or pass --vault.")
        return 2
    vault = load_vault(root)

    if args.command == "build":
        report = check_vault(vault)
        if any(p.rule == "cycle" for p in report.problems):
            for p in report.problems:
                print(f"vault-build: {p}")
            log("vault_build", result="refused", why="dependency_loop")
            return 1
        changed = generate.write(vault)
        for rel in changed:
            print(f"vault-build: updated {rel}")
        counts = generate.concept_counts(vault)
        for cid, n in counts.items():
            if n == 0:
                print(f"vault-build: concept {cid} is found in no public note; add the words notes use "
                      "to its aliases or hidden_aliases, or drop it")
        log("concept_hits", concepts=len(counts), unmatched=sum(1 for n in counts.values() if n == 0),
            **{cid.removeprefix("c-"): n for cid, n in counts.items()})
        log("vault_build", notes=len(vault.notes), changed=len(changed))
        return 0

    if args.command == "export":
        report = check_vault(vault)
        if report.problems:
            for p in report.problems:
                print(f"catalog-export: {p}")
            print("catalog-export: refused, fix what make vault-check reports first")
            log("catalog_export", result="refused", why="vault_check", problems=len(report.problems))
            return 1
        manifest = load_manifest(Path(args.cards) / "manifest.json")
        if manifest is None:
            print(f"catalog-export: no {args.cards}/manifest.json, so the export has no card paths; "
                  "run make cards first to include them")
            log("cards_missing", path=Path(args.cards) / "manifest.json")
        try:
            data = write_export(vault, Path(args.out), manifest, args.cards)
        except ExportError as exc:
            print(f"catalog-export: {exc}")
            log("catalog_export", result="refused", why="private_text")
            return 1
        with_cards = sum(1 for c in data["claims"] if c["cards"])
        log("catalog_export", out=args.out, questions=len(data["questions"]), claims=len(data["claims"]),
            claims_with_cards=with_cards, format=data["format"])
        return 0

    report = check_vault(vault)
    for p in report.problems:
        print(f"vault-check: {p}")
    for rule, why in report.skipped:
        print(f"vault-check: skipped rule {rule}: {why}")
        log("rule_skipped", rule=rule)
    log("vault_check", notes=report.notes, problems=len(report.problems), skipped=len(report.skipped))
    return 1 if report.problems else 0


if __name__ == "__main__":
    sys.exit(main())
