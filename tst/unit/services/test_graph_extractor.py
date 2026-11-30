"""
Unit tests for services/graph_extractor.py: reading the model's reply and the one LM Studio call.

Synthetic data only; the client is a stand-in, so nothing reaches LM Studio.
"""
import json
from types import SimpleNamespace

import pytest

from knowledge_agents.services.graph_extractor import (
    GraphExtractionError,
    extract_graph,
    parse_graph_reply,
)

pytestmark = pytest.mark.unit

REPLY = {
    "entities": [
        {"name": "Sample Project", "type": "Project", "properties": {}},
        {"name": "Example Person", "type": "Person", "properties": {}},
    ],
    "relationships": [
        {"from_entity": "Example Person", "to_entity": "Sample Project", "type": "WORKS_ON", "properties": {}},
    ],
    "insights": ["A made-up insight."],
}


class FakeCompletions:
    def __init__(self, content, finish_reason="stop"):
        self.content = content
        self.finish_reason = finish_reason
        self.calls = []

    async def create(self, **kwargs):
        self.calls.append(kwargs)
        message = SimpleNamespace(content=self.content)
        return SimpleNamespace(choices=[SimpleNamespace(message=message, finish_reason=self.finish_reason)])


def fake_client(content, finish_reason="stop"):
    completions = FakeCompletions(content, finish_reason)
    return SimpleNamespace(chat=SimpleNamespace(completions=completions)), completions


def test_parse_plain_json():
    output = parse_graph_reply(json.dumps(REPLY))
    assert [e.name for e in output.entities] == ["Sample Project", "Example Person"]
    assert output.relationships[0].type == "WORKS_ON"
    assert output.insights == ["A made-up insight."]


def test_parse_inside_code_fence():
    output = parse_graph_reply("```json\n" + json.dumps(REPLY) + "\n```")
    assert len(output.entities) == 2


def test_parse_with_text_around_the_object():
    output = parse_graph_reply("Here is the graph:\n" + json.dumps(REPLY) + "\nDone.")
    assert len(output.relationships) == 1


def test_parse_no_object_raises():
    with pytest.raises(GraphExtractionError, match="no JSON object"):
        parse_graph_reply("I could not find anything.")


def test_parse_bad_json_raises():
    with pytest.raises(GraphExtractionError, match="not the graph shape"):
        parse_graph_reply('{"entities": [ broken }')


def test_parse_wrong_shape_raises():
    with pytest.raises(GraphExtractionError, match="not the graph shape"):
        parse_graph_reply('{"entities": [{"type": "Person"}]}')


async def test_extract_graph_sends_one_call_with_thinking_off(monkeypatch):
    monkeypatch.delenv("GRAPH_MODEL", raising=False)
    client, completions = fake_client(json.dumps(REPLY))
    output = await extract_graph("A synthetic note body.", "Notes/sample.md", client, model="test-model")
    assert len(output.entities) == 2
    assert len(completions.calls) == 1
    call = completions.calls[0]
    assert call["model"] == "test-model"
    assert call["extra_body"] == {"chat_template_kwargs": {"enable_thinking": False}}
    assert "A synthetic note body." in call["messages"][0]["content"]


async def test_extract_graph_model_from_env(monkeypatch):
    monkeypatch.setenv("GRAPH_MODEL", "env-model")
    client, completions = fake_client(json.dumps(REPLY))
    await extract_graph("Synthetic.", "Notes/sample.md", client)
    assert completions.calls[0]["model"] == "env-model"


async def test_extract_graph_empty_reply_raises():
    client, _ = fake_client("", finish_reason="length")
    with pytest.raises(GraphExtractionError, match="ev=graph_empty_reply") as err:
        await extract_graph("Synthetic.", "Notes/sample.md", client, model="test-model")
    assert "finish=length" in str(err.value)
