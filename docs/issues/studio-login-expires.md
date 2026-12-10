# The Studio agent's login runs out between stretches

## What happened

Twice in a row (2026-12-09 and 2026-12-10), the catalog evals failed with HTTP 500 straight after
`make deploy`. Each time `make claude-agent-auth-seed-studio` fixed it. So it looked as if a
deploy reset the login.

## What the evidence says

- The login lives in the named volume `claude_agent_config` (`/home/agent/.claude`). A deploy
  recreates the container but keeps the volume, so a deploy does not wipe it.
- On 2026-12-10 the container started at 14:01:00 UTC, and its first chat 21 s later failed with
  `Failed to authenticate: OAuth session expired and could not be refreshed`.
- The login there is a copy of this Mac's (`auth-seed-studio` copies the Keychain entry). The
  access token lasts about 8 hours. The refresh token is shared with this Mac's own Claude Code,
  which most likely renews it while it is in use, so the Studio's copy can no longer renew itself (the logs show the refresh failing; which side rotated it is inferred).
- Nothing calls the Studio agent between stretches, so the first call after a long gap is the
  eval run, which comes right after a deploy. The deploy is when the failure shows, not its cause.

## What replaces it

The standard way to run Claude Code headless on a subscription is `claude setup-token`. It prints
a login that lasts about a year, read from `CLAUDE_CODE_OAUTH_TOKEN`. `docker-compose.yml` passes
that variable to `claude-agent`, and the CLI runner's `claude -p` inherits it.

1. On a Mac signed in to the subscription, run `claude setup-token` and follow the browser.
2. Put the printed value in the Studio's `.env` as `CLAUDE_CODE_OAUTH_TOKEN=...` (never in git).
3. `make deploy`, then `make claude-agent-eval-catalog URL=...`.

Until that token is set, the loop re-seeds the login (`make claude-agent-auth-seed-studio`)
before each eval run, rather than waiting for a 500.

With `CLAUDE_CODE_OAUTH_TOKEN` passed but empty, `claude -p` still uses the copied login
(checked on the Studio, 2026-12-10: `docker exec -e CLAUDE_CODE_OAUTH_TOKEN= … claude -p "say ok"`
answered `ok`). So merging this before the token is set changes nothing.
