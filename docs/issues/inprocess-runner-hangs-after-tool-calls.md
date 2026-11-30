# The inprocess runner hangs after some tool calls

## What happened

The full eval on the Mac Studio (2026-11-30) ran the agent through the `inprocess` runner, the
one that hosts the tools inside the agent's own process (`create_sdk_mcp_server`). Cases timed
out at the eval's 5-minute limit. It was 8 of 17 cases on the first run, and the rerun hit one on
the second case, which had passed the first time.

What the agent's log showed:

- In each hung case the tools ran and returned within seconds, then nothing more came back.
- One request ended after exactly 1,800,284 ms. That is the 30-minute stream-close limit
  (`CLAUDE_CODE_STREAM_CLOSE_TIMEOUT`, CLAUDE.md gotcha 3), so its answer only arrived when the
  SDK closed the stream.
- The same log held a dozen `RuntimeError: Attempted to exit cancel scope in a different task`
  lines from the SDK's in-process tool server.

## What it is not

- **Not the Claude Code version.** It happened on 2.1.197 and again after pinning 2.1.332.
- **Not slow tools.** The tool log lines are seconds apart; the stall comes after the last one.
- **Not the stand-alone tool server.** Started by hand in the container it answers `initialize`
  and lists its 10 tools in 0.8 s.

## What changes

- Stopped the inprocess pass of the eval once the first case hung, rather than let every case
  time out for an hour.
- The `sdk` and `cli` runners start the stand-alone tool server (`tool_server.py`) instead. On the
  same eval, the same day, on the Studio:

  | Runner | Passed | Cost | Time |
  |---|---|---|---|
  | `cli` | 17 of 17 | $0.80 | 5.1 min |
  | `sdk` | 17 of 17 | $1.87 | 5.6 min |
  | `inprocess` | stopped: its 2nd case hung 5 min | ($2.86 for 4 search cases on the first run) | — |

- So `cli` is now the default runner (`runner` in `claude_agent/config.py`, overridden by
  `CLAUDE_AGENT_RUNNER` or a request's `runner` field). `inprocess` stays available, so the hang
  can still be reproduced and fixed; it is no longer what the chat page uses.
- The eval for all three is one command now: `.claude/skills/run-eval/scripts/eval_runners.sh`,
  started under `nohup` on the Studio. The first rerun died with the ssh session when the Studio
  rebooted at about 18:09Z.

## Still open

Why the in-process tool server stalls. The leads are the cancel-scope errors, which point at the
SDK's in-process MCP transport closing a task group from another task. The next step is a
one-question repro with `python -m knowledge_agents.claude_agent.runners --runner inprocess` and
the SDK's debug log on.
