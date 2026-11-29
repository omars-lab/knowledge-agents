#!/bin/sh
# Pre-commit: refuse a commit that adds a home folder path, a personal email or notebook outputs.
# Installed as .git/hooks/pre-commit.local by `make install-hooks` (the gitleaks hook calls it).
repo=$(cd "$(dirname "$0")/../.." && pwd -P)
case "$repo" in */.git) repo=$(dirname "$repo");; esac
# /usr/bin/git exits 69 when the Xcode licence is not accepted; the Command Line Tools copy works.
git=/Library/Developer/CommandLineTools/usr/bin/git
[ -x "$git" ] || git=git
files=$("$git" -C "$repo" diff --cached --name-only --diff-filter=ACMR) || { echo "pre-commit: could not list staged files" >&2; exit 1; }
[ -z "$files" ] && exit 0
# shellcheck disable=SC2086
python3 "$repo/scripts/public_check.py" $files || {
  echo "pre-commit: public-check failed. Fix the lines above (this repo is public)." >&2
  exit 1
}
# The catalog's own rules, when the commit touches the vault or the code that checks it.
# It reads the vault as it is on disk, not only what is staged.
case "$files" in
  *vault/*|*src/knowledge_agents/catalog/*)
    PYTHONPATH="$repo/src" python3 -m knowledge_agents.catalog check --vault "$repo/vault" || {
      echo "pre-commit: vault-check failed. Fix the notes above, or run 'make vault-build' if a generated section is stale." >&2
      exit 1
    }
    ;;
esac
