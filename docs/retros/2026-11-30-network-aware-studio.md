---
date: 2026-11-30
repo: knowledge-agents
session: b384ddce
branch: fix/network-aware-studio-host, PR #7
folded: no
---

## Snags
- `Makefile` (`STUDIO_HOST ?= mac-studio`, then `mac-studio.local`): away from home the mDNS name
  hangs about 5 s per connection instead of failing, so every Studio step crawled. Now
  `.claude/skills/deploy/scripts/studio_host.sh` probes the LAN name once under 1 s and falls back
  to `tailscale_ip` in the git-ignored `hosts.yml`.
- `Makefile` `langfuse-check`, `chat-check`, `claude-agent-check`: they ran `wget` inside Kong,
  whose image no longer ships it, and still exited 0, so a broken check read as "not reachable"
  while the services answered 200. Now they fetch through the private site's `mcp` container with
  python3 and fail loudly.
- The Studio's checkout was on another session's branch (`studio-kept-models`, PR #6), not main.
  `/deploy` assumes main; check `git -C <studio repo> branch --show-current` before redeploying.

## Worth copying
- A Makefile variable that is worked out lazily and only once
  (`X = $(eval X := $(shell …))$(X)` inside `ifeq ($(origin X),undefined)`) keeps a slow probe off
  every target that does not need it.
