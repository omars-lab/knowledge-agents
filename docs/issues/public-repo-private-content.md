# Private content in a public repo

**Found:** 2026-11-28, while planning the question catalog (`docs/plans/question-catalog.md`).
**Status:** removed from the current files on branch `phase0/public-safety`, and from all git
history on 2026-11-29 (see "Rewriting the history" below). GitHub still keeps copies of the three
merged pull requests until its support removes them (see "Open").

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

## Rewriting the history

Omar chose on 2026-11-29 to scrub the old history, then push. How it was done, so it can be done
again:

1. A full backup first: `git bundle create <scratch>/pre-scrub.bundle --all`.
2. The rewrite ran on a copy (`git clone --mirror --no-local` of the local repo, not of GitHub, so
   unpushed branches were included), never in the shared checkout.
3. One `git filter-repo` run on that copy:
   - `--invert-paths` dropped `.claude/plans/`, `.claude/memory/`, `.claude/settings.local.json`,
     `vault/private/`, and everything in `evals/model_config/results/` except its `.gitkeep`
     (`--path-regex '^evals/model_config/results/(?!\.gitkeep$)'`; a plain `--path` removed the
     placeholder too, so the rewritten branch no longer matched).
   - `--strip-blobs-with-ids` dropped 17 old file versions: every earlier copy of the eval data
     and `chat/demo.js`, and every notebook copy with saved outputs. The list came from a scan of
     every file version reachable from any branch, keeping the copies on the current branch.
   - `--replace-text` swapped home folder paths for `~/` and the personal email in file text for
     the GitHub no-reply address. Commit author names and emails were left as they were (Omar's
     call).
4. Checks before pushing: a rescan of all 1774 file versions found none with a home path, an
   email or notebook outputs; gitleaks found 4 hits, all deliberate (the published
   out-of-the-box password the safety script tests for, and two "bad token" examples in
   `docs/TESTING_GUIDE.md`); the current branches' file trees matched the originals exactly
   (`git rev-parse <branch>^{tree}`), so no current file changed.
5. `main` was force-pushed with `--force-with-lease` on its old id, and `phase1/vault` pushed.
6. Local branches were moved with one `git update-ref --stdin` (each line naming the old id),
   which leaves the working tree and other sessions' files alone.

The three `.claude/worktrees/agent-*` branches were left on the old history, since their folders
are checked out; they are local only and must not be pushed.

## Open

- **GitHub still serves the old commits of the merged pull requests #1–#3** (`refs/pull/N/head`
  and their cached pages), which a force-push cannot reach. Only GitHub Support can remove them:
  a request naming the repo and those pull requests. Omar decided on 2026-12-01 not to send it,
  so that text stays readable to anyone who opens those pull requests.
- Any other clone made before 2026-11-29 (the Mac Studio's) still holds the old history; reset it
  to the new `main` rather than pulling, and never push from it.

## Done later: the old default password

The out-of-the-box password `knowledge123` was the fallback in four scripts, the LiteLLM config,
two integration fixtures, the Makefile's login hints and four docs. Each now reads its password
from `.env` (`NEO4J_PASSWORD`, `DATABASE_URL` built from `POSTGRES_PASSWORD`), through
`secrets_config.require_env`, which stops with `ev=config_missing` and names the fix when it is
not set. The docs name the `.env` variable instead of a password. Only
`scripts/check-ootb-secrets.sh` still holds it, on purpose: it checks running services reject it.
