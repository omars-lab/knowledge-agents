"""The agent's catalog tools over a made-up vault: public only, clear errors, registered by name."""

import json
from pathlib import Path

import pytest

from knowledge_agents.claude_agent import catalog_tools
from knowledge_agents.claude_agent.config import ClaudeAgentSettings
from knowledge_agents.claude_agent.tools import ALL_TOOLS, TOOL_NAMES

pytestmark = pytest.mark.unit

FILES = {
    "themes/t-one.md": "---\nid: t-one\ntitle: Theme one\nvisibility: public\n---\n",
    "questions/q-base.md": "---\nid: q-base\nquestion: What is a widget?\ntheme: t-one\nvisibility: public\n---\n",
    "questions/q-secret.md": ("---\nid: q-secret\nquestion: A made-up private question about gadgets?\n"
                              "theme: t-one\nvisibility: private\n---\n"),
}


@pytest.fixture
def configured(tmp_path: Path):
    for rel, text in FILES.items():
        p = tmp_path / "vault" / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    catalog_tools.configure(ClaudeAgentSettings(vault_dir=str(tmp_path / "vault")))
    yield
    catalog_tools.configure(ClaudeAgentSettings())


def _json(result):
    assert not result.get("is_error"), result
    return json.loads(result["content"][0]["text"])


@pytest.mark.asyncio
async def test_search_returns_public_questions_only(configured):
    rows = _json(await catalog_tools.search_questions.handler({"query": ""}))
    assert [r["id"] for r in rows] == ["q-base"]


@pytest.mark.asyncio
async def test_a_private_or_unknown_id_is_an_error_naming_the_fix(configured):
    result = await catalog_tools.read_question.handler({"id": "q-secret"})
    assert result["is_error"] and "search_questions" in result["content"][0]["text"]


@pytest.mark.asyncio
async def test_a_missing_vault_fails_loudly(tmp_path):
    catalog_tools.configure(ClaudeAgentSettings(vault_dir=str(tmp_path / "nowhere")))
    try:
        result = await catalog_tools.search_questions.handler({"query": "widget"})
        assert result["is_error"] and "CLAUDE_AGENT_VAULT_DIR" in result["content"][0]["text"]
    finally:
        catalog_tools.configure(ClaudeAgentSettings())


def test_the_catalog_tools_are_registered_and_allowed():
    for t in catalog_tools.CATALOG_TOOLS:
        assert t in ALL_TOOLS and f"mcp__notes__{t.name}" in TOOL_NAMES
    assert len(ALL_TOOLS) == len(TOOL_NAMES)
