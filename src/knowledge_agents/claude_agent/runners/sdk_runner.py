"""The SDK runner: `claude_agent_sdk.query` with the stand-alone tool server over stdio."""

from __future__ import annotations

import logging
import shutil
from typing import Any, AsyncIterator

from claude_agent_sdk import ClaudeAgentOptions, query

from ..config import ClaudeAgentSettings
from ..prompts import get_system_prompt
from .base import RunnerError, allowed_tools, check_init, tool_server_config
from .events import StreamTranslator, sdk_message_to_line

logger = logging.getLogger(__name__)


def use_installed_cli(opts: ClaudeAgentOptions, settings: ClaudeAgentSettings) -> None:
    """Point the SDK at the installed Claude Code instead of its bundled copy.

    The bundled copy lags far behind (2.1.81 against 2.1.332 on 2026-11-29): its rate-limit
    lines lacked the usage figure, the same one-tool question cost ~30x more, and from
    2026-11-29 the API refuses it for the default model ("claude_code_version_too_old").
    Used by both SDK-based runners (`sdk` and `inprocess`).
    """
    cli = shutil.which(settings.claude_cli)
    if cli:
        opts.cli_path = cli
    else:
        logger.warning("ev=sdk_bundled_cli claude_cli=%s msg=\"not on PATH; using the SDK's bundled "
                       "Claude Code, which the API may refuse as too old. Set CLAUDE_AGENT_CLAUDE_CLI "
                       "to fix.\"", settings.claude_cli)


def build_options(settings: ClaudeAgentSettings, session_id: str | None = None) -> ClaudeAgentOptions:
    opts = ClaudeAgentOptions(
        system_prompt=get_system_prompt(),
        mcp_servers={"notes": tool_server_config(settings)},
        tools=[],  # no built-in tools (Bash, Read, ...); only the notes server's
        allowed_tools=allowed_tools(),
        include_partial_messages=True,
        max_turns=settings.max_turns,
        setting_sources=[],  # no user or project settings, so no hooks from this Mac
        stderr=lambda line: logger.debug("claude-cli stderr: %s", line.strip()),
    )
    use_installed_cli(opts, settings)  # the same Claude Code as the CLI runner
    if settings.claude_model:
        opts.model = settings.claude_model
    if session_id:
        opts.resume = session_id
    return opts


async def run(message: str, settings: ClaudeAgentSettings, session_id: str | None = None,
              translator: StreamTranslator | None = None) -> AsyncIterator[dict[str, Any]]:
    tr = translator or StreamTranslator()
    checked = False
    async for msg in query(prompt=message, options=build_options(settings, session_id)):
        line = sdk_message_to_line(msg)
        if line is None:
            continue
        events = list(tr.feed(line))
        if tr.init is not None and not checked:
            check_init(tr.init)
            checked = True
        if line["type"] == "result" and not checked:
            check_init(tr.init)
        for event in events:
            yield event
    if tr.result is None:
        raise RunnerError("the SDK stream ended without a result")
