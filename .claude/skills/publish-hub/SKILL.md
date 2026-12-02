---
name: publish-hub
description: Build the question catalog (vault/) into a browsable site with Quartz, from public notes only, and serve it locally with page comments so draft questions can be reviewed. Use when asked to see, build, serve, check or publish the catalog site.
user_invocable: true
---

# Publish the question catalog site

The catalog in `vault/` becomes a static site: one page per question, theme and source, with
backlinks, a graph, search, and an "Answer these first" list on each question.
Only notes marked `visibility: public` go in. `vault/private/` never does.

Locally the site is served by the page-comments server on http://127.0.0.1:7140, so Omar can
press C on any page and leave a comment. The launcher lists it as the hub "AI questions catalog".

## Scripts — when to use each

| Script | What it does | When to reach for it | Command |
|---|---|---|---|
| `scripts/site.py build` | Checks the vault, copies public notes to a clean folder outside the repo, shapes them for the site (title from the question, wrapped lines joined, `depends_on` as a list of links), runs Quartz v5.3.1, then fails and deletes the output if any private note's id or title is in it | After editing the vault, before viewing or publishing | `make site-build` |
| `catalog/review_page.py` (called by `site.py`, local build only) | Writes `/decide`, the "Waiting for your yes or no" page: a card with Yes and No buttons per open suggestion and proposed question or concept. Each button leaves a page comment; it is never in the published site, which has no comment server | Change that page's wording or cards | edit `src/knowledge_agents/catalog/review_page.py`, then `make site-build` |
| `catalog/flow.py` (called by `site.py`) | Writes the "How the questions connect" page (`/flow`): one row per public question, with the questions it helps answer on the left and the ones to answer first on the right, sorted by how many depend on it | Change that page's layout or sort order | edit `src/knowledge_agents/catalog/flow.py`, then `make site-build` |
| `make site-serve` | Builds, then serves `build/site/public` with page comments on port 7140 | To look at the site or collect comments | `make site-serve` |
| `scripts/site.py publish` | The same build (and the same leak check) with the Pages address as `baseUrl`, into `build/site-publish/public`; then commits it to the `gh-pages` branch in a throwaway worktree under `~/Library/Caches/knowledge-agents/` (the shared checkout is never switched) and pushes. Prints `changed=0` and pushes nothing when the site already matches | To put the current public catalog online at https://blog.bytesofpurpose.com/knowledge-agents/ | `make site-publish` (`NO_PUSH=1` to commit without pushing) |
| `quartz.config.yaml` | Our Quartz settings, copied into `build/quartz` on every build | Change the look, plugins or which fields show in the properties box | edit this file, then `make site-build` |

## Steps

1. `make vault-check` until clean (the build refuses a broken vault).
2. `make site-serve`, then open http://127.0.0.1:7140/.
3. Check one question page and one theme page at 1280 and 390 px with Chrome DevTools: the
   title is the question, the theme's dependency diagram draws, the console has no errors.
4. Publishing beyond this Mac waits for Omar's OK; `make site-build` and `make site-serve` never
   push. Once he has said yes, `make site-publish` puts the site online (first publish:
   2026-11-29). GitHub builds the page in about a minute:
   `gh api repos/omars-lab/knowledge-agents/pages/builds/latest --jq .status` reads `built`.

## Gotchas

- Quartz always skips git-ignored files, and `build/` is git-ignored, so the clean copy of public
  notes lives in `~/Library/Caches/knowledge-agents/site-content`. The script refuses a content
  folder inside the repo.
- Quartz writes links without `.html` (`/questions/q-x`). The page-comments server serves those
  only from development-manager 1.36.2 on (branch `page-comments/clean-urls`); older versions
  answer `not found`.
- Quartz turns every newline in a paragraph into a line break, so the build joins hard-wrapped
  prose lines. Lists, headings, tables, quotes and code are left alone.
- The content folder is outside git, so pages have no git dates; Quartz shows the file date.
- The account's user site has a custom domain, so GitHub serves this repo's Pages under
  `blog.bytesofpurpose.com/knowledge-agents/`, not `omars-lab.github.io/...`. GitHub also turned
  Pages on by itself when `gh-pages` was first pushed. The published site has no page comments;
  those are added by the local server only.
