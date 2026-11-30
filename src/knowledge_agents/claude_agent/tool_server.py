"""The agent's tools as a stand-alone MCP server over stdio.

Both runners start this same process: the SDK runner through `mcp_servers={"notes": {...}}`, and
`claude -p` through `--mcp-config`. The in-process server in tools.py (`create_notes_mcp_server`)
can only be reached from inside the SDK's own Python process, so `claude -p` cannot use it.

Run it with `python -m knowledge_agents.claude_agent.tool_server`. Settings come from the
CLAUDE_AGENT_* environment variables, as for the API server; secrets are never passed as
arguments.

In stdio mode stdout carries the protocol, so this module keeps the real stdout for the protocol
and points `sys.stdout` at stderr: a stray `print()` anywhere in the tools then lands in the log
instead of corrupting a message. Logs go to stderr in the `ev=` shape.
"""

from __future__ import annotations

import io
import logging
import sys
import time
from typing import Any, Sequence

import anyio
from claude_agent_sdk import SdkMcpTool
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

from .config import ClaudeAgentSettings
from .tools import ALL_TOOLS, init_tool_clients

SERVER_NAME = "notes"  # TOOL_NAMES are mcp__notes__<tool>; keep the two in step
SERVER_VERSION = "1.0.0"

logger = logging.getLogger("knowledge_agents.claude_agent.tool_server")


class ToolFailed(Exception):
    """A tool returned is_error; the low-level server turns this into a result with isError set."""


def _content(result: dict[str, Any]) -> list[types.TextContent | types.ImageContent]:
    out: list[types.TextContent | types.ImageContent] = []
    for item in result.get("content", []):
        if item.get("type") == "text":
            out.append(types.TextContent(type="text", text=item["text"]))
        elif item.get("type") == "image":
            out.append(types.ImageContent(type="image", data=item["data"], mimeType=item["mimeType"]))
    return out


def build_server(tools: Sequence[SdkMcpTool] = ALL_TOOLS) -> Server:
    """A low-level MCP server that lists `tools` and runs each call through its handler.

    Unlike the SDK's in-process server, a result with `is_error` comes back with isError set, so
    the model sees that the tool failed.
    """
    by_name = {t.name: t for t in tools}
    server: Server = Server(SERVER_NAME, version=SERVER_VERSION)

    @server.list_tools()
    async def list_tools() -> list[types.Tool]:
        return [types.Tool(name=t.name, description=t.description, inputSchema=t.input_schema,
                           annotations=t.annotations) for t in tools]

    @server.call_tool()
    async def call_tool(name: str, arguments: dict[str, Any]) -> list[types.TextContent | types.ImageContent]:
        tool = by_name.get(name)
        if tool is None:
            raise ToolFailed(f"no tool named {name!r}; this server has {sorted(by_name)}")
        started = time.monotonic()
        logger.info("ev=tool_start tool=%s", name)
        try:
            result = await tool.handler(arguments)
        except Exception:
            logger.error("ev=tool_crash tool=%s secs=%.2f", name, time.monotonic() - started, exc_info=True)
            raise
        content = _content(result)
        failed = bool(result.get("is_error"))
        logger.info("ev=tool_end tool=%s ok=%s secs=%.2f", name, not failed, time.monotonic() - started)
        if failed:
            raise ToolFailed("\n".join(c.text for c in content if isinstance(c, types.TextContent)) or "tool failed")
        return content

    return server


def _setup_logging() -> None:
    logging.basicConfig(
        stream=sys.stderr,
        level=logging.INFO,
        format="%(asctime)s pid=%(process)d %(levelname)s %(name)s %(message)s",
    )


async def _serve(server: Server, protocol_out: io.TextIOWrapper) -> None:
    async with stdio_server(stdout=anyio.wrap_file(protocol_out)) as (read, write):
        await server.run(read, write, server.create_initialization_options())


def protect_stdout() -> io.TextIOWrapper:
    """Keep the real stdout for the protocol and send every other write to stderr (see the docstring)."""
    protocol_out = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    sys.stdout = sys.stderr
    return protocol_out


def main() -> None:
    protocol_out = protect_stdout()
    _setup_logging()
    started = time.monotonic()
    settings = ClaudeAgentSettings()
    try:
        init_tool_clients(settings, setup_schema=False)
    except Exception as e:
        logger.error('ev=tool_server_start_failed msg="%s"', e)
        sys.exit(1)
    logger.info("ev=tool_server_ready tools=%d secs=%.2f", len(ALL_TOOLS), time.monotonic() - started)
    anyio.run(_serve, build_server(), protocol_out)


if __name__ == "__main__":
    main()
