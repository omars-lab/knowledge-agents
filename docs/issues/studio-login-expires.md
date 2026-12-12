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

## What we do: the copied subscription login, refreshed before each use (default)

Omar, 2026-12-12: stay on the copied login from our subscription; keep a long-lived token as an
option, not the default.

- `make deploy` copies this Mac's login into the agent (`make claude-agent-auth-seed-studio`)
  right after the stack starts, and stops if the copy's `claude -p "say ok"` check fails. So the
  real chat in `make verify` (PR #50) runs on a fresh login.
- Before the catalog evals, run `make claude-agent-auth-seed-studio` again: the login may have
  gone stale since the deploy.
- When the agent answers HTTP 500 with "OAuth session expired" in its log, the same command fixes it.

The cost: the Studio agent can lose its login while nobody is using it, until the next copy.
Nothing calls it between stretches today, so that has not mattered.

## The option: a long-lived token from `claude setup-token`

If the Studio agent ever has to answer on its own between stretches, give it its own login. It is
still the subscription, billed the same way; it just doesn't share a refresh token with this Mac.
`claude setup-token` prints a login that lasts about a year; `claude -p` reads it from
`CLAUDE_CODE_OAUTH_TOKEN`, and `docker-compose.yml` passes that variable to `claude-agent`.

1. On a Mac signed in to the subscription, run `claude setup-token` and follow the browser.
2. Put the printed value in the Studio's `.env` as `CLAUDE_CODE_OAUTH_TOKEN=...` (never in git).
3. `make deploy SEED=0` from then on, then `make verify`.

With the variable passed but empty, `claude -p` still uses the copied login (checked on the
Studio, 2026-12-10: `docker exec -e CLAUDE_CODE_OAUTH_TOKEN= … claude -p "say ok"` answered `ok`).
So passing it changes nothing until a value is set. A real token has not been tried yet.
