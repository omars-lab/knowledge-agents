"""One translator from Claude Code's stream-json lines to the agent's event dicts.

Both runners feed it: the CLI runner reads the lines `claude -p --output-format stream-json`
prints, and the SDK runner turns each SDK message back into the same line shape first
(`sdk_message_to_line`). So the chat page gets the same events whichever runner answered:

  {"type": "tool_start", "name": "mcp__notes__semantic_search"}
  {"type": "tool_input", "chunk": '{"query": ...'}
  {"type": "tool_complete", "name": "...", "input": "..."}
  {"type": "text", "content": "..."}
  {"type": "rate_limit", "status": "allowed", "utilization": 0.7, "rate_limit_type": "...", "resets_at": 1}
  {"type": "result", "session_id": "...", "cost_usd": 0.01, "turns": 3, "duration_ms": 5000}

These are the shapes `agent.stream_agent_response` has always sent.
"""

from __future__ import annotations

import dataclasses
from typing import Any, Iterator

from claude_agent_sdk.types import (
    AssistantMessage,
    RateLimitEvent,
    ResultMessage,
    StreamEvent,
    SystemMessage,
    TextBlock,
    ToolResultBlock,
    ToolUseBlock,
    UserMessage,
)


class StreamTranslator:
    """Keeps the state one answer needs (the tool being streamed, the text so far)."""

    def __init__(self) -> None:
        self.current_tool: str | None = None
        self.tool_input = ""
        self.text = ""
        self.tool_calls: list[dict[str, str]] = []
        self.init: dict[str, Any] | None = None
        self.result: dict[str, Any] | None = None

    def feed(self, line: dict[str, Any]) -> Iterator[dict[str, Any]]:
        kind = line.get("type")
        if kind == "stream_event":
            yield from self._stream_event(line.get("event") or {})
        elif kind == "assistant":
            for block in (line.get("message") or {}).get("content", []):
                # Text normally arrives as deltas first; send only what the deltas missed.
                if block.get("type") == "text" and block.get("text") and block["text"] not in self.text:
                    self.text += block["text"]
                    yield {"type": "text", "content": block["text"]}
        elif kind == "system" and line.get("subtype") == "init":
            self.init = line
        elif kind == "rate_limit_event":
            yield _rate_limit(line.get("rate_limit_info") or {})
        elif kind == "result":
            self.result = line
            yield {
                "type": "result",
                "session_id": line.get("session_id"),
                "cost_usd": line.get("total_cost_usd"),
                "turns": line.get("num_turns"),
                "duration_ms": line.get("duration_ms"),
            }

    def _stream_event(self, event: dict[str, Any]) -> Iterator[dict[str, Any]]:
        kind = event.get("type")
        if kind == "content_block_start":
            block = event.get("content_block") or {}
            if block.get("type") == "tool_use":
                self.current_tool = block.get("name")
                self.tool_input = ""
                yield {"type": "tool_start", "name": self.current_tool}
        elif kind == "content_block_delta":
            delta = event.get("delta") or {}
            if delta.get("type") == "input_json_delta":
                chunk = delta.get("partial_json", "")
                self.tool_input += chunk
                yield {"type": "tool_input", "chunk": chunk}
            elif delta.get("type") == "text_delta":
                text = delta.get("text", "")
                self.text += text
                yield {"type": "text", "content": text}
        elif kind == "content_block_stop" and self.current_tool:
            self.tool_calls.append({"name": self.current_tool, "input": self.tool_input})
            yield {"type": "tool_complete", "name": self.current_tool, "input": self.tool_input}
            self.current_tool = None


def _rate_limit(info: dict[str, Any]) -> dict[str, Any]:
    kind = info.get("rateLimitType")
    utilization = info.get("utilization")
    if utilization is None and kind:
        # The CLI puts it per window: rate_limit_info.unifiedWindows.<window>.utilization
        utilization = ((info.get("unifiedWindows") or {}).get(kind) or {}).get("utilization")
    return {
        "type": "rate_limit",
        "status": info.get("status"),
        "utilization": utilization,
        "rate_limit_type": kind,
        "resets_at": info.get("resetsAt"),
    }


def _block(block: Any) -> dict[str, Any]:
    if isinstance(block, TextBlock):
        return {"type": "text", "text": block.text}
    if isinstance(block, ToolUseBlock):
        return {"type": "tool_use", "id": block.id, "name": block.name, "input": block.input}
    if isinstance(block, ToolResultBlock):
        return {"type": "tool_result", "tool_use_id": block.tool_use_id, "content": block.content,
                "is_error": block.is_error}
    return {"type": type(block).__name__}


def sdk_message_to_line(msg: Any) -> dict[str, Any] | None:
    """An SDK message as the stream-json line the CLI would have printed for it."""
    if isinstance(msg, StreamEvent):
        return {"type": "stream_event", "event": msg.event, "session_id": msg.session_id}
    if isinstance(msg, AssistantMessage):
        return {"type": "assistant", "message": {"content": [_block(b) for b in msg.content]}}
    if isinstance(msg, UserMessage):
        content = msg.content if isinstance(msg.content, str) else [_block(b) for b in msg.content]
        return {"type": "user", "message": {"content": content}}
    if isinstance(msg, SystemMessage):
        return {"type": "system", "subtype": msg.subtype, **(msg.data or {})}
    if isinstance(msg, ResultMessage):
        return {"type": "result", **dataclasses.asdict(msg)}
    if isinstance(msg, RateLimitEvent):
        info = msg.rate_limit_info
        # `raw` keeps fields the SDK does not model, such as unifiedWindows (the per-window usage).
        return {"type": "rate_limit_event", "rate_limit_info": {
            **(getattr(info, "raw", None) or {}),
            "status": info.status, "resetsAt": info.resets_at, "rateLimitType": info.rate_limit_type,
            "utilization": info.utilization}}
    return None
