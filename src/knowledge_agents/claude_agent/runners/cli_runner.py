"""The CLI runner: `claude -p` in stream-json mode with the stand-alone tool server.

The prompt goes in on stdin, and the system prompt and tool server config go in through files
in a temporary folder, so nothing long or secret sits on the command line. It does not use
`--bare`, so the subscription login on this machine keeps working, and it passes
`--setting-sources ""` so this Mac's own hooks and settings stay out of the run.
"""

from __future__ import annotations

import asyncio
import json
import logging
import tempfile
import time
from pathlib import Path
from typing import Any, AsyncIterator

from ..config import ClaudeAgentSettings
from ..prompts import get_system_prompt
from ..tool_server import SERVER_NAME
from .base import RunnerError, allowed_tools, check_init, tool_server_config
from .events import StreamTranslator

logger = logging.getLogger(__name__)

LINE_LIMIT = 16 * 1024 * 1024  # a tool result can be one long line


def build_command(settings: ClaudeAgentSettings, folder: Path, session_id: str | None = None) -> list[str]:
    mcp_file = folder / "mcp.json"
    mcp_file.write_text(json.dumps({"mcpServers": {SERVER_NAME: tool_server_config(settings)}}))
    prompt_file = folder / "system-prompt.txt"
    prompt_file.write_text(get_system_prompt(), encoding="utf-8")
    cmd = [
        settings.claude_cli, "-p",
        "--output-format", "stream-json", "--verbose", "--include-partial-messages",
        "--system-prompt-file", str(prompt_file),
        "--mcp-config", str(mcp_file), "--strict-mcp-config",
        "--tools", "",
        "--allowedTools", ",".join(allowed_tools()),
        "--setting-sources", "",
        "--max-turns", str(settings.max_turns),
    ]
    if settings.claude_model:
        cmd += ["--model", settings.claude_model]
    if session_id:
        cmd += ["--resume", session_id]
    return cmd


# Seen from `claude -p` 2.1.332 with no login (2026-12-02): api_error "no_credential",
# result "Not logged in · Please run /login", nothing on stderr.
AUTH_ERRORS = {"no_credential", "authentication_failed"}
AUTH_FIX = (
    "the agent's Claude login is missing or expired: run "
    "`make claude-agent-auth-seed` (for the Studio, "
    "`make claude-agent-auth-seed-studio` from the laptop)"
)


def exit_error(code: int, stderr_tail: list[str], result: dict[str, Any] | None) -> str:
    """Why `claude -p` failed: its stderr, and the error in its result line.

    A missing or expired login prints nothing on stderr; the reason is only in the
    result line (`api_error` and `result`).
    """
    parts = [f"claude -p exited {code}"]
    if stderr_tail:
        parts.append(" | ".join(stderr_tail[-5:]))
    api_error = ""
    if result and result.get("is_error"):
        raw = result.get("api_error")
        api_error = raw if isinstance(raw, str) else json.dumps(raw) if raw else ""
        text = str(result.get("result") or "").strip() or "error result, no text"
        parts.append(f"api_error={api_error}: {text}" if api_error else text)
        if api_error in AUTH_ERRORS or (not api_error and "Please run /login" in text):
            parts.append(AUTH_FIX)
    if len(parts) == 1:
        parts.append("no stderr and no result line")
    logger.error('ev=cli_failed code=%s api_error="%s"', code, api_error or "none")
    return ": ".join(parts[:2]) + "".join(f"; {p}" for p in parts[2:])


async def _drain_stderr(stream: asyncio.StreamReader, tail: list[str]) -> None:
    async for raw in stream:
        line = raw.decode("utf-8", "replace").rstrip()
        if line:
            logger.debug("claude-cli stderr: %s", line)
            tail.append(line)
            del tail[:-20]


async def run(message: str, settings: ClaudeAgentSettings, session_id: str | None = None,
              translator: StreamTranslator | None = None) -> AsyncIterator[dict[str, Any]]:
    tr = translator or StreamTranslator()
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="claude-agent-cli-") as tmp:
        cmd = build_command(settings, Path(tmp), session_id)
        logger.info("ev=cli_start model=%s session=%s", settings.claude_model or "default", session_id or "new")
        proc = await asyncio.create_subprocess_exec(
            *cmd, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE, limit=LINE_LIMIT)
        assert proc.stdin and proc.stdout and proc.stderr
        proc.stdin.write(message.encode("utf-8"))
        await proc.stdin.drain()
        proc.stdin.close()
        tail: list[str] = []
        stderr_task = asyncio.create_task(_drain_stderr(proc.stderr, tail))
        try:
            async for raw in proc.stdout:
                text = raw.decode("utf-8", "replace").strip()
                if not text:
                    continue
                try:
                    line = json.loads(text)
                except json.JSONDecodeError:
                    logger.warning('ev=cli_bad_line msg="%s"', text[:200])
                    continue
                events = list(tr.feed(line))
                if line.get("type") == "system" and line.get("subtype") == "init":
                    check_init(tr.init)
                failed = line.get("type") == "result" and line.get("is_error")
                for event in events:
                    if failed and event.get("type") == "result":
                        continue  # raised below, not sent as a finish
                    yield event
            code = await proc.wait()
        finally:
            if proc.returncode is None:
                proc.kill()
                await proc.wait()
            await stderr_task
        logger.info("ev=cli_end code=%s secs=%.1f", code, time.monotonic() - started)
        if code != 0 or (tr.result and tr.result.get("is_error")):
            raise RunnerError(exit_error(code, tail, tr.result))
        if tr.init is None:
            check_init(None)
        if tr.result is None:
            raise RunnerError("claude -p ended without a result line")
