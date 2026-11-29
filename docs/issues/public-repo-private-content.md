# Private content in a public repo

**Found:** 2026-11-28, while planning the question catalog (`docs/plans/question-catalog.md`).
**Status:** removed from the current files on branch `phase0/public-safety`. Still in old git
history (see "Open" below).

## What happened

`omars-lab/knowledge-agents` is public on GitHub. The repo started as a private experiment over
NotePlan notes and kept that habit after it went public. A scan found:

| Where | What it held |
|---|---|
| `evals/model_config/datasets/summarization.json` | real note text used as eval cases (meeting notes, names) |
| `evals/model_config/results/*` | model outputs over those notes, plus home paths |
| `notebooks/*.ipynb` | saved cell outputs (printed notes, paths) |
| `chat/demo.js` | real NotePlan file and folder names, a home path, an email |
| `docker-compose.yml`, `Makefile`, `DEVELOPMENT.md` | the NotePlan folder as a full home path |
| `pyproject.toml`, `src/__init__.py` | a personal email address |
| `.claude/plans/*.md` | session plans with private context |
| `claude_agent/graphiti_client.py`, `claude_agent/config.py` | a default Neo4j password in code |

Nothing caught it because no check looked for it: the only commit hook was a gitleaks secret
scan, which looks for keys and tokens, not for note text, paths or email addresses.

## What changed

- The summarization eval now uses 10 made-up cases in the same shape (the "synthetic only" rule
  for test data now applies to eval data too).
- `evals/model_config/results/`, `.claude/plans/`, `.claude/memory/`, `.claude/settings.local.json`
  and `vault/private/` are git-ignored; the tracked copies were removed from the index (the files
  stay on disk).
- `scripts/clean_notebooks.py` cleared every notebook's outputs and replaced home paths with `~`.
- The NotePlan folder comes from `NOTEPLAN_DIR`, defaulting to `$HOME/...` in the Makefile and
  `${HOME}/...` in compose.
- The email is now the GitHub no-reply address.
- The Neo4j password has no default. `init_tool_clients` and the Graphiti client both stop with
  `ev=config_missing key=...NEO4J_PASSWORD` and the fix, rather than trying a known password.
  A unit test checks the refusal.

## The guard that keeps it out

`scripts/public_check.py` fails on a home folder path, an email address that isn't a placeholder
or no-reply address, or a notebook with saved outputs, in any tracked file. It runs:

- before each commit, through `make install-hooks` (it links
  `scripts/hooks/pre-commit-public-check.sh` as `.git/hooks/pre-commit.local`, which the gitleaks
  hook already calls), on the staged files;
- in CI (`.github/workflows/public-check.yml`), via `make public-check`, on every tracked file.

`make vault-check` (Phase 1) adds the catalog's own rules on top: no raw transcripts, one short
quote at most, no public note pointing at `vault/private/`, generated sections current. It runs in
the same hook when a commit touches `vault/` or the catalog code, and in the same CI job. The
rules are listed in [`docs/CATALOG.md`](../CATALOG.md).

## Found on the way

`make unit-tests` had not run on `main` for some time: `tst/unit/test_exception_handlers.py`
imported `WorkflowStepAnalysisResponse`, a type that never existed in this package, so pytest
stopped at collection. The test now defines a small made-up model of that name, which exercises
the handler's fallback for non-note response types; every assertion is unchanged.

With collection fixed, 9 older failures show up. They fail the same way on a clean `main`
(checked 2026-11-28), so this branch did not cause them. All 9 were fixed in the code on
2026-11-29, with no test changed:

- `test_text_splitters.py::TestChunking` (3): the splitter imported its token counter inside
  each function, against the repo's no-nested-imports rule, so the tests had nothing to patch.
  The import is now at the top of the module.
- `test_file_logging.py` (5): the log handlers and the print redirect each opened the same file
  with `'w'`, so one emptied what the other wrote, and the root logger's WARNING level dropped
  INFO lines before they reached the file. The files are now emptied once and appended to, the
  root level is lowered while the context is open, and the handlers go on every existing logger
  with a filter that writes each record once.
- `test_cache_utils.py::test_checks_sections_embeddings_cache` (1): asking only for the sections
  cache still required the nodes file, because `check_nodes_edges` defaulted to True. It now
  defaults to checking the nodes file unless only the sections cache was asked for.

## Open

- **Old git history still holds the private text.** Removing it means rewriting public history
  (force-push, every clone breaks), which cannot be undone. Waiting on Omar's call.

## Done later: the old default password

The out-of-the-box password `knowledge123` was the fallback in four scripts, the LiteLLM config,
two integration fixtures, the Makefile's login hints and four docs. Each now reads its password
from `.env` (`NEO4J_PASSWORD`, `DATABASE_URL` built from `POSTGRES_PASSWORD`), through
`secrets_config.require_env`, which stops with `ev=config_missing` and names the fix when it is
not set. The docs name the `.env` variable instead of a password. Only
`scripts/check-ootb-secrets.sh` still holds it, on purpose: it checks running services reject it.
