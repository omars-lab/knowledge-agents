"""What both runners share: the tool server's config, the tool list, and the start-up check."""

from __future__ import annotations

import sys
from typing import Any

from ..config import ClaudeAgentSettings
from ..tool_server import SERVER_NAME
from ..tools import TOOL_NAMES

RUNNERS = ("inprocess", "sdk", "cli")


class RunnerError(RuntimeError):
    """The runner could not answer: the tool server did not connect, or the CLI failed."""


def tool_server_config(settings: ClaudeAgentSettings) -> dict[str, Any]:
    """The stdio entry for the tool server. It holds no secrets: the server reads its
    CLAUDE_AGENT_* settings from the environment it inherits."""
    return {
        "type": "stdio",
        "command": settings.tool_server_python or sys.executable,
        "args": ["-m", "knowledge_agents.claude_agent.tool_server"],
    }


def allowed_tools() -> list[str]:
    return list(TOOL_NAMES)


def check_init(init: dict[str, Any] | None) -> None:
    """Fail loudly unless the init line shows the notes server connected with its tools."""
    if init is None:
        raise RunnerError("the run ended before its init line; no tools were checked")
    servers = {s.get("name"): s.get("status") for s in init.get("mcp_servers", [])}
    status = servers.get(SERVER_NAME)
    if status == "pending":
        raise RunnerError(
            f"the {SERVER_NAME!r} tool server was still connecting when the run started "
            f"(claude_code_version={init.get('claude_code_version', 'unknown')}); this Claude Code "
            "did not wait for it. Use the version pinned in the Dockerfile (CLAUDE_CODE_VERSION)"
        )
    if status != "connected":
        raise RunnerError(
            f"the {SERVER_NAME!r} tool server is {status or 'missing'} (servers: {servers}); "
            "run `python -m knowledge_agents.claude_agent.tool_server` by hand to see why"
        )
    missing = sorted(set(TOOL_NAMES) - set(init.get("tools", [])))
    if missing:
        raise RunnerError(f"the tool server is connected but these tools are missing: {missing}")
