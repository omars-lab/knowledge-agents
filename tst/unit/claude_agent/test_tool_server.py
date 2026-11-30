"""The stand-alone tool server: lists the tools, runs calls, and keeps a tool's failure visible (made-up tools)."""

import sys

import pytest
from claude_agent_sdk import tool
from mcp import StdioServerParameters
from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client
from mcp.shared.memory import create_connected_server_and_client_session

from knowledge_agents.claude_agent.tool_server import SERVER_NAME, build_server
from knowledge_agents.claude_agent.tools import ALL_TOOLS, TOOL_NAMES

pytestmark = pytest.mark.unit


@tool("echo_widget", "Echo a made-up widget name.", {"type": "object", "properties": {"name": {"type": "string"}},
                                                      "required": ["name"]})
async def echo_widget(args):
    return {"content": [{"type": "text", "text": f"widget {args['name']}"}]}


@tool("broken_widget", "Always fails.", {"type": "object", "properties": {}})
async def broken_widget(args):
    return {"content": [{"type": "text", "text": "the widget store is down"}], "is_error": True}


@pytest.mark.asyncio
async def test_lists_and_runs_tools():
    async with create_connected_server_and_client_session(build_server([echo_widget, broken_widget])) as client:
        names = [t.name for t in (await client.list_tools()).tools]
        assert names == ["echo_widget", "broken_widget"]
        result = await client.call_tool("echo_widget", {"name": "sprocket"})
        assert not result.isError and result.content[0].text == "widget sprocket"


@pytest.mark.asyncio
async def test_a_failed_tool_comes_back_as_an_error():
    async with create_connected_server_and_client_session(build_server([echo_widget, broken_widget])) as client:
        result = await client.call_tool("broken_widget", {})
        assert result.isError and "the widget store is down" in result.content[0].text
        bad_input = await client.call_tool("echo_widget", {})
        assert bad_input.isError and "name" in bad_input.content[0].text
        unknown = await client.call_tool("no_such_widget", {})
        assert unknown.isError


@pytest.mark.asyncio
async def test_serves_every_agent_tool_under_the_names_the_agent_allows():
    async with create_connected_server_and_client_session(build_server()) as client:
        names = [t.name for t in (await client.list_tools()).tools]
    assert [f"mcp__{SERVER_NAME}__{n}" for n in names] == TOOL_NAMES
    assert len(names) == len(ALL_TOOLS)


STDIO_SERVER = """
import anyio
from claude_agent_sdk import tool
from knowledge_agents.claude_agent import tool_server

@tool("noisy_widget", "Prints to stdout, then answers.", {"type": "object", "properties": {}})
async def noisy_widget(args):
    print("a stray print that must not reach the protocol")
    return {"content": [{"type": "text", "text": "still fine"}]}

out = tool_server.protect_stdout()
anyio.run(tool_server._serve, tool_server.build_server([noisy_widget]), out)
"""


@pytest.mark.asyncio
async def test_a_stray_print_does_not_break_stdio():
    params = StdioServerParameters(command=sys.executable, args=["-c", STDIO_SERVER])
    async with stdio_client(params) as (read, write), ClientSession(read, write) as client:
        await client.initialize()
        result = await client.call_tool("noisy_widget", {})
    assert not result.isError and result.content[0].text == "still fine"
