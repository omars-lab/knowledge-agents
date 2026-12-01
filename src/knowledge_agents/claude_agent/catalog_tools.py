"""The agent's catalog tools: the public question catalog in vault/, read through the export.

Public notes only, always: tool results go to the Claude API, and only public questions may go to
an outside service. So every tool reads `export.build_export`, which leaves private notes out,
and runs its private-text scan on the answer before returning it.
"""

from __future__ import annotations

import asyncio
import json
import logging
from pathlib import Path
from typing import Any, Callable

from claude_agent_sdk import tool

from ..catalog import lookup
from ..catalog.export import build_export, check_export
from ..catalog.vault import Vault, load_vault
from .config import ClaudeAgentSettings

logger = logging.getLogger(__name__)

_vault_dir = Path("vault")


def configure(settings: ClaudeAgentSettings) -> None:
    global _vault_dir
    _vault_dir = Path(settings.vault_dir).resolve()
    if not (_vault_dir / "questions").is_dir():
        logger.warning("ev=catalog_missing vault_dir=%s msg=\"no questions/ folder; the catalog tools will "
                       "fail. Set CLAUDE_AGENT_VAULT_DIR to the repo's vault/ folder.\"", _vault_dir)


def _error(text: str) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": text}], "is_error": True}


async def _answer(name: str, fn: Callable[[dict], Any], missing: str | None = None) -> dict[str, Any]:
    """Load the vault, build the public export, run fn on it, scan the answer for private text."""

    def work() -> tuple[Vault, Any]:
        if not (_vault_dir / "questions").is_dir():
            raise FileNotFoundError(f"no catalog at {_vault_dir}. Fix: set CLAUDE_AGENT_VAULT_DIR to the "
                                    "repo's vault/ folder (or run the agent from the repo root)")
        vault = load_vault(_vault_dir)
        return vault, fn(build_export(vault))

    try:
        vault, result = await asyncio.to_thread(work)
        if result is None and missing:
            return _error(missing)
        text = json.dumps(result, indent=1, ensure_ascii=False)
        check_export(vault, text)
        logger.info("ev=catalog_tool tool=%s chars=%d", name, len(text))
        return {"content": [{"type": "text", "text": text}]}
    except Exception as e:
        logger.error("ev=catalog_tool_failed tool=%s error=%s", name, e, exc_info=True)
        return _error(f"Error: {e}")


@tool(
    name="search_questions",
    description=(
        "Search the public AI question catalog: the key questions the AI field is asking, ranked. "
        "Matches by shared words in the question and its theme, and by glossary terms: a query "
        "naming a term by any of its names (an abbreviation like RAG, or a synonym) finds the "
        "questions that term reaches. Best match first, ties by rank. "
        "An empty query lists the top-ranked questions. Returns each question's id, text, theme, "
        "status (open, partly answered, contested, settled) and rank score. Use read_question next."
    ),
    input_schema={
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "Words to look for; empty for the top questions"},
            "limit": {"type": "integer", "description": "How many to return (default 10)"},
        },
        "required": ["query"],
    },
)
async def search_questions(args: dict[str, Any]) -> dict[str, Any]:
    limit = int(args.get("limit") or 10)
    return await _answer("search_questions", lambda d: lookup.search_questions(d, args.get("query", ""), limit))


@tool(
    name="read_question",
    description=(
        "Read one catalog question by id: its status, why it ranks where it does, the claims that "
        "answer it grouped by stance (agrees, disagrees, adds nuance), each with the speaker, the "
        "source and a link to the moment in the video, plus what it depends on and what depends on it."
    ),
    input_schema={
        "type": "object",
        "properties": {"id": {"type": "string", "description": "A question id from search_questions"}},
        "required": ["id"],
    },
)
async def read_question(args: dict[str, Any]) -> dict[str, Any]:
    qid = str(args["id"])
    return await _answer("read_question", lambda d: lookup.read_question(d, qid),
                         missing=f"No public question with id {qid!r}. Use search_questions to find one.")


@tool(
    name="question_dependencies",
    description=(
        "For one catalog question: the questions to answer first, all the way down, in reading "
        "order, and every question that leans on it, directly or through another."
    ),
    input_schema={
        "type": "object",
        "properties": {"id": {"type": "string", "description": "A question id from search_questions"}},
        "required": ["id"],
    },
)
async def question_dependencies(args: dict[str, Any]) -> dict[str, Any]:
    qid = str(args["id"])
    return await _answer("question_dependencies", lambda d: lookup.question_dependencies(d, qid),
                         missing=f"No public question with id {qid!r}. Use search_questions to find one.")


@tool(
    name="find_similar_claims",
    description=(
        "Find claims in the catalog that make a point like the given text, by shared words, best "
        "first. Each comes with its speaker, source, link and the questions it answers. Use it to "
        "see who else has said something, or whether a point is already in the catalog."
    ),
    input_schema={
        "type": "object",
        "properties": {
            "text": {"type": "string", "description": "The point, in a sentence"},
            "limit": {"type": "integer", "description": "How many to return (default 5)"},
        },
        "required": ["text"],
    },
)
async def find_similar_claims(args: dict[str, Any]) -> dict[str, Any]:
    limit = int(args.get("limit") or 5)
    return await _answer("find_similar_claims", lambda d: lookup.similar_claims(d, args["text"], limit))


@tool(
    name="lookup_term",
    description=(
        "Look up a term in the catalog's glossary by any name it goes by (\"RAG\", "
        "\"retrieval-augmented generation\" and \"search-then-answer\" are one term). Returns its "
        "definition, other names, broader and narrower terms, and the questions it reaches, "
        "narrower terms included. Use it when the user names a technical term or abbreviation."
    ),
    input_schema={
        "type": "object",
        "properties": {"name": {"type": "string", "description": "The term, abbreviation or phrase"}},
        "required": ["name"],
    },
)
async def lookup_term(args: dict[str, Any]) -> dict[str, Any]:
    name = str(args["name"])
    return await _answer("lookup_term", lambda d: lookup.find_term(d, name),
                         missing=f"No glossary term goes by {name!r}. Try search_questions with the same words.")


CATALOG_TOOLS = [search_questions, read_question, question_dependencies, find_similar_claims, lookup_term]
