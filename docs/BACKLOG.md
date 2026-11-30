# Backlog

Open work for this repo, highest value for the effort first. Each line says who it waits on and
why it matters. Remove a line when it is done; the PR or commit is the record.

## Waiting on Omar

- **Ask GitHub Support to purge the old commits of PRs #1–#3.** This repo is public. Before
  2026-11-29 its history held private note text (work meeting notes, customer names) and home
  paths. The history was rewritten and force-pushed, but GitHub keeps each merged pull request's
  commits (`refs/pull/N/head`) and its cached pages, and a force-push cannot reach them. Until
  Support removes them, anyone who opens PRs #1–#3 can still read that text. The request names the
  repo and the three PRs. Details: `docs/issues/public-repo-private-content.md`, "Open".
- **Fix the bytesofpurpose MCP sign-in.** The browser says it worked, but the server refuses the
  token request with `invalid_client`: Claude Code sends the right client id with no matching
  secret (the private site's `mcp/oauth.py` checks both against `MCP_OAUTH_CLIENT_ID` and
  `MCP_OAUTH_CLIENT_SECRET`). Re-add the server with the secret from the private site's `.env`,
  then sign in again with `/mcp`.
- **Say yes or no to each open suggestion on `vault/review.md`.** Then `make organize-accept` /
  `make organize-decline` record them.

## Next

- **Check the Studio address picker at home.** `.claude/skills/deploy/scripts/studio_host.sh`
  should print `via=lan` there; only the Tailscale path has been tried (2026-11-30).
