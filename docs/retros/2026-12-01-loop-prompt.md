---
date: 2026-12-01
repo: knowledge-agents
session: catalog stretch, merge #14/#15, deploy, loop prompt
branch: chore/loop-prompt
folded: no
---

## Snags
- `.claude/skills/refresh-auth/SKILL.md`: `make claude-agent-auth-seed` reads the keychain of the Mac it runs on and talks to the local docker, so from the laptop it can't fix the Studio. Added `make claude-agent-auth-seed-studio`; the skill should name it.
- `make claude-agent-eval-catalog`: from the laptop, `URL=http://studio:8004` fails because `studio` is only an SSH alias; the HTTP name is the one `ssh -G studio` prints.
- After a deploy, the Studio agent's login had expired, so all 7 evals came back as HTTP 500 with "no stderr". Running `claude -p` directly in the container showed the real error in one call.

## Worth copying
- Asking the loop's blocking decisions once, up front (merge rule, claims public, republish, login refresh), and writing the answers into the loop file, so rounds don't stop to ask.
