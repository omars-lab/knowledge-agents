---
date: 2026-11-29
repo: knowledge-agents
session: b384ddce (question catalog, first site publish)
branch: phase1/vault, PR #4
folded: no
---

## Snags
- `.claude/skills/publish-hub/scripts/site.py publish`: the first push used `omars-lab.github.io/...`
  as the site address, but the account's user site has a custom domain, so GitHub serves project
  pages under it. Read `html_url` from `gh api repos/<owner>/<repo>/pages` before the first build,
  not after; the site had to be built and pushed twice.
- GitHub turned Pages on by itself when `gh-pages` was first pushed, so the planned
  `gh api .../pages -X POST` answered 409. Check with a GET first.
- `.claude/skills/publish-hub/SKILL.md` step 4: an edit that said "a republish needs no new OK"
  was refused by the auto-mode check. Changing when Omar's OK is needed is his call, not a doc edit.

## Worth copying
- `site.py publish` commits the build to `gh-pages` in a throwaway worktree under the cache
  folder, so the shared checkout (20+ sessions) is never switched. `NO_PUSH=1` gives a dry run
  whose output can be scanned for home paths and emails before anything leaves the Mac.
- Checking the live page with chrome-devtools for links to `127.0.0.1`/`localhost` and for
  sideways scrolling at 390 px catches a wrong site address in one call.
