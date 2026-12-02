"""Both runners turn the same stream into the same events (a made-up stream, shaped like a real one).

The stream below copies the line shapes `claude -p --output-format stream-json --verbose
--include-partial-messages` prints: init, partial chunks, the full assistant message, the tool
result, a rate-limit line in the CLI's per-window form, and the result. Its content is invented.
"""

import json
import sys
from pathlib import Path

import pytest
from claude_agent_sdk._internal.message_parser import parse_message

from knowledge_agents.claude_agent import agent
from knowledge_agents.claude_agent.config import ClaudeAgentSettings
from knowledge_agents.claude_agent.runners import RunnerError, cli_runner, sdk_runner
from knowledge_agents.claude_agent.runners.events import StreamTranslator, sdk_message_to_line
from knowledge_agents.claude_agent.tools import TOOL_NAMES

pytestmark = pytest.mark.unit

SID = "00000000-0000-4000-8000-000000000001"
TOOL = "mcp__notes__semantic_search"


def _stream(server_status="connected"):
    def ev(event):
        return {"type": "stream_event", "event": event, "session_id": SID, "uuid": "u", "parent_tool_use_id": None}

    return [
        {"type": "system", "subtype": "hook_started", "session_id": SID, "uuid": "u"},
        {"type": "system", "subtype": "init", "session_id": SID, "uuid": "u", "tools": list(TOOL_NAMES),
         "mcp_servers": [{"name": "notes", "status": server_status}], "model": "made-up-model"},
        ev({"type": "message_start", "message": {"id": "m1", "role": "assistant", "content": []}}),
        ev({"type": "content_block_start", "index": 0,
            "content_block": {"type": "tool_use", "id": "t1", "name": TOOL, "input": {}}}),
        ev({"type": "content_block_delta", "index": 0, "delta": {"type": "input_json_delta", "partial_json": '{"query": '}}),
        ev({"type": "content_block_delta", "index": 0, "delta": {"type": "input_json_delta", "partial_json": '"widgets"}'}}),
        ev({"type": "content_block_stop", "index": 0}),
        {"type": "assistant", "session_id": SID, "uuid": "u", "parent_tool_use_id": None,
         "message": {"model": "made-up-model", "content": [{"type": "tool_use", "id": "t1", "name": TOOL,
                                                            "input": {"query": "widgets"}}]}},
        {"type": "user", "session_id": SID, "uuid": "u", "parent_tool_use_id": None,
         "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "t1", "is_error": False,
                                                  "content": [{"type": "text", "text": "two widget notes"}]}]}},
        {"type": "rate_limit_event", "session_id": SID, "uuid": "u",
         "rate_limit_info": {"status": "allowed", "resetsAt": 1700000000, "rateLimitType": "seven_day",
                             "unifiedWindows": {"seven_day": {"utilization": 0.5, "status": "allowed"}}}},
        ev({"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}}),
        ev({"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "You have "}}),
        ev({"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "two widget notes."}}),
        ev({"type": "content_block_stop", "index": 0}),
        {"type": "assistant", "session_id": SID, "uuid": "u", "parent_tool_use_id": None,
         "message": {"model": "made-up-model", "content": [{"type": "text", "text": "You have two widget notes."}]}},
        {"type": "result", "subtype": "success", "is_error": False, "session_id": SID, "uuid": "u",
         "duration_ms": 4000, "duration_api_ms": 3500, "num_turns": 2, "total_cost_usd": 0.0123,
         "stop_reason": "end_turn", "result": "You have two widget notes."},
    ]


EXPECTED = [
    {"type": "tool_start", "name": TOOL},
    {"type": "tool_input", "chunk": '{"query": '},
    {"type": "tool_input", "chunk": '"widgets"}'},
    {"type": "tool_complete", "name": TOOL, "input": '{"query": "widgets"}'},
    {"type": "rate_limit", "status": "allowed", "utilization": 0.5, "rate_limit_type": "seven_day",
     "resets_at": 1700000000},
    {"type": "text", "content": "You have "},
    {"type": "text", "content": "two widget notes."},
    {"type": "result", "session_id": SID, "cost_usd": 0.0123, "turns": 2, "duration_ms": 4000},
]


def test_the_translator_gives_the_events_the_chat_page_expects():
    tr = StreamTranslator()
    events = [e for line in _stream() for e in tr.feed(line)]
    assert events == EXPECTED
    assert tr.tool_calls == [{"name": TOOL, "input": '{"query": "widgets"}'}]
    assert tr.text == "You have two widget notes."


# --- the CLI runner, against a stand-in `claude` that prints the stream --------------------

FAKE_CLAUDE = """#!{python}
import json, sys
args = sys.argv[1:]
prompt = sys.stdin.read()
with open({out!r}, "w") as f:
    json.dump({{"args": args, "prompt": prompt}}, f)
for line in json.load(open({stream!r})):
    print(json.dumps(line), flush=True)
print("a line on stderr", file=sys.stderr)
sys.exit({code})
"""


def _fake_claude(tmp_path: Path, stream, code=0) -> tuple[ClaudeAgentSettings, Path]:
    stream_file = tmp_path / "stream.json"
    stream_file.write_text(json.dumps(stream))
    seen = tmp_path / "seen.json"
    script = tmp_path / "claude"
    script.write_text(FAKE_CLAUDE.format(python=sys.executable, out=str(seen), stream=str(stream_file), code=code))
    script.chmod(0o755)
    return ClaudeAgentSettings(claude_cli=str(script), runner="cli", max_turns=7), seen


async def _collect(gen):
    return [e async for e in gen]


@pytest.mark.asyncio
async def test_the_cli_runner_gives_the_same_events(tmp_path):
    settings, seen = _fake_claude(tmp_path, _stream())
    assert await _collect(cli_runner.run("how many widget notes?", settings)) == EXPECTED
    called = json.loads(seen.read_text())
    assert called["prompt"] == "how many widget notes?"
    args = called["args"]
    assert args[args.index("--tools") + 1] == ""
    assert args[args.index("--setting-sources") + 1] == ""
    assert args[args.index("--max-turns") + 1] == "7"
    assert set(args[args.index("--allowedTools") + 1].split(",")) == set(TOOL_NAMES)
    assert "--strict-mcp-config" in args and "--resume" not in args


def test_the_mcp_config_holds_no_settings_or_secrets(tmp_path):
    settings = ClaudeAgentSettings(neo4j_password="not-a-real-password")
    cli_runner.build_command(settings, tmp_path)
    config = (tmp_path / "mcp.json").read_text()
    assert "not-a-real-password" not in config
    assert json.loads(config)["mcpServers"]["notes"]["args"] == ["-m", "knowledge_agents.claude_agent.tool_server"]


@pytest.mark.asyncio
async def test_the_cli_runner_fails_loudly_when_the_tool_server_did_not_connect(tmp_path):
    settings, _ = _fake_claude(tmp_path, _stream(server_status="failed"))
    with pytest.raises(RunnerError, match="'notes' tool server is failed"):
        await _collect(cli_runner.run("q", settings))


@pytest.mark.asyncio
async def test_a_pending_tool_server_names_the_claude_code_version_to_fix(tmp_path):
    settings, _ = _fake_claude(tmp_path, _stream(server_status="pending"))
    with pytest.raises(RunnerError, match="still connecting.*CLAUDE_CODE_VERSION"):
        await _collect(cli_runner.run("q", settings))


@pytest.mark.asyncio
async def test_the_cli_runner_fails_loudly_on_a_non_zero_exit(tmp_path):
    settings, _ = _fake_claude(tmp_path, _stream(), code=3)
    with pytest.raises(RunnerError, match="exited 3: a line on stderr"):
        await _collect(cli_runner.run("q", settings))


@pytest.mark.asyncio
async def test_a_missing_login_names_the_reason_and_the_fix(tmp_path):
    # What `claude -p` prints with no login: the init line, then an error result; exit 1.
    stream = _stream()[:2] + [
        {"type": "result", "subtype": "success", "is_error": True,
         "session_id": SID, "uuid": "u", "api_error": "no_credential",
         "result": "Not logged in · Please run /login",
         "num_turns": 1, "total_cost_usd": 0, "duration_ms": 10},
    ]
    settings, _ = _fake_claude(tmp_path, stream, code=1)
    expected = "api_error=no_credential: Not logged in.*claude-agent-auth-seed"
    with pytest.raises(RunnerError, match=expected):
        await _collect(cli_runner.run("q", settings))


@pytest.mark.asyncio
async def test_an_error_result_with_exit_0_fails_and_is_not_sent_as_a_finish(tmp_path):
    stream = _stream()[:2] + [
        {"type": "result", "subtype": "error_max_turns", "is_error": True,
         "session_id": SID, "uuid": "u", "result": "",
         "num_turns": 9, "total_cost_usd": 0, "duration_ms": 10},
    ]
    settings, _ = _fake_claude(tmp_path, stream, code=0)
    seen: list[dict] = []
    expected = r"claude -p exited 0: .*error result, no text"
    with pytest.raises(RunnerError, match=expected):
        async for event in cli_runner.run("q", settings):
            seen.append(event)
    assert not [e for e in seen if e.get("type") == "result"]


def test_an_api_error_that_is_not_a_string_is_quoted_not_crashed_on():
    result = {"is_error": True, "api_error": {"type": "x"}, "result": "boom"}
    message = cli_runner.exit_error(1, [], result)
    assert message == 'claude -p exited 1: api_error={"type": "x"}: boom'


def test_an_exit_with_nothing_to_quote_says_so():
    message = cli_runner.exit_error(1, [], None)
    assert message == "claude -p exited 1: no stderr and no result line"


# --- the SDK runner, against the SDK's own parsing of the same stream -----------------------

@pytest.mark.asyncio
async def test_the_sdk_runner_gives_the_same_events(monkeypatch):
    seen = {}

    async def fake_query(prompt, options):
        seen["options"] = options
        for line in _stream():
            yield parse_message(line)

    monkeypatch.setattr(sdk_runner, "query", fake_query)
    events = await _collect(sdk_runner.run("q", ClaudeAgentSettings(runner="sdk"), session_id="prev"))
    assert events == EXPECTED
    opts = seen["options"]
    assert opts.tools == [] and set(opts.allowed_tools) == set(TOOL_NAMES)
    assert opts.permission_mode is None and opts.resume == "prev"
    assert opts.mcp_servers["notes"]["type"] == "stdio"


def test_the_sdk_runner_runs_the_same_claude_as_the_cli_runner(tmp_path, caplog):
    settings, _ = _fake_claude(tmp_path, _stream())
    assert sdk_runner.build_options(settings).cli_path == settings.claude_cli
    missing = ClaudeAgentSettings(claude_cli=str(tmp_path / "no-such-claude"))
    assert sdk_runner.build_options(missing).cli_path is None
    assert "ev=sdk_bundled_cli" in caplog.text


def test_the_inprocess_runner_also_runs_the_installed_claude(tmp_path):
    # The API refuses the SDK's bundled copy as too old, so the default runner must not use it.
    settings, _ = _fake_claude(tmp_path, _stream())
    assert agent._build_options(settings).cli_path == settings.claude_cli


def test_sdk_messages_turn_back_into_the_lines_they_came_from():
    for line in _stream():
        back = sdk_message_to_line(parse_message(line))
        assert back["type"] == line["type"]


@pytest.mark.asyncio
async def test_the_agent_uses_the_runner_setting_and_writes_the_session(monkeypatch, tmp_path):
    async def fake_run(message, settings, session_id=None, translator=None):
        for line in _stream():
            for event in translator.feed(line):
                yield event

    monkeypatch.setattr(cli_runner, "run", fake_run)
    monkeypatch.chdir(tmp_path)
    text, meta = await agent.run_agent_buffered("q", ClaudeAgentSettings(runner="cli"))
    assert text == "You have two widget notes." and meta["tools_used"] == [TOOL]
    session = json.loads((tmp_path / "build/sessions" / SID / "session.json").read_text())
    assert session["tools_used"] == [TOOL] and session["turns"] == 2


class _FakeObservation:
    def __init__(self, log, name):
        self.log, self.name = log, name

    def update(self, **kw):
        self.log.append(("update", self.name, kw))

    def end(self):
        self.log.append(("end", self.name))


class _FakeLangfuse:
    def __init__(self, fail=False):
        self.log, self.fail = [], fail

    def start_observation(self, name, **kw):
        if self.fail:
            raise RuntimeError("langfuse is down")
        self.log.append(("start", name, kw))
        return _FakeObservation(self.log, name)


def _fake_cli_run(monkeypatch):
    async def fake_run(message, settings, session_id=None, translator=None):
        for line in _stream():
            for event in translator.feed(line):
                yield event

    monkeypatch.setattr(cli_runner, "run", fake_run)


@pytest.mark.asyncio
async def test_the_runner_path_traces_the_chat_and_its_tools_in_langfuse(monkeypatch, tmp_path):
    _fake_cli_run(monkeypatch)
    lf = _FakeLangfuse()
    monkeypatch.setattr(agent, "get_langfuse", lambda: lf)
    monkeypatch.setattr(agent, "langfuse_flush", lambda: lf.log.append(("flush",)))
    monkeypatch.chdir(tmp_path)
    await agent.run_agent_buffered("q", ClaudeAgentSettings(runner="cli"))

    starts = [e for e in lf.log if e[0] == "start"]
    assert starts[0][1] == "chat" and starts[0][2]["metadata"]["runner"] == "cli"
    assert starts[1][1] == TOOL and starts[1][2]["as_type"] == "tool"
    update = next(e for e in lf.log if e[0] == "update" and e[1] == "chat")[2]
    assert update["output"] == "You have two widget notes."
    assert update["metadata"]["runner"] == "cli" and update["metadata"]["tools_used"] == [TOOL]
    assert ("end", "chat") in lf.log and lf.log[-1] == ("flush",)


@pytest.mark.asyncio
async def test_a_langfuse_failure_is_logged_and_the_chat_still_answers(monkeypatch, tmp_path, caplog):
    _fake_cli_run(monkeypatch)
    monkeypatch.setattr(agent, "get_langfuse", lambda: _FakeLangfuse(fail=True))
    monkeypatch.chdir(tmp_path)
    text, _ = await agent.run_agent_buffered("q", ClaudeAgentSettings(runner="cli"))
    assert text == "You have two widget notes."
    assert "ev=langfuse_failed" in caplog.text


@pytest.mark.asyncio
async def test_an_unknown_runner_is_refused():
    with pytest.raises(RunnerError, match="CLAUDE_AGENT_RUNNER"):
        await _collect(agent.stream_agent_response("q", ClaudeAgentSettings(runner="other")))
