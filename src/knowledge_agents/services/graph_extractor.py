"""
Pull entities, relationships and insights out of one note with one LM Studio call.

This replaces the old OpenAI-Agents graph builder, which went through the retired LiteLLM proxy
(docs/issues/retire-openai-agent-path.md). It sends the same prompt to LM Studio's
chat-completions endpoint and reads back the same JSON shape (`GraphBuilderAgentOutput`).
"""
from __future__ import annotations

import json
import logging
import os
import re

from openai import AsyncOpenAI
from pydantic import ValidationError

from ..prompts.graph_builder_agent import get_graph_builder_prompt
from ..types.graph import GraphBuilderAgentOutput
from .summarizer import DEFAULT_LM_STUDIO_KEY, DEFAULT_LM_STUDIO_URL, DEFAULT_MODEL

logger = logging.getLogger(__name__)

# Qwen3.5 spends ~900 tokens reasoning even with thinking off (CLAUDE.md gotcha 11), and a long
# entity list needs room after that.
GRAPH_MAX_TOKENS = 8000
JSON_ONLY = (
    "\n\nReply with one JSON object only, with the keys entities, relationships and insights, "
    "exactly as in the example. No text before or after it, no code fence."
)
_FENCE = re.compile(r"^```(?:json)?\s*|\s*```$", re.MULTILINE)


class GraphExtractionError(RuntimeError):
    """The model's reply could not be read as a GraphBuilderAgentOutput."""


def make_client(base_url: str | None = None) -> AsyncOpenAI:
    """An LM Studio client; LM_STUDIO_URL overrides the address."""
    return AsyncOpenAI(
        base_url=base_url or os.getenv("LM_STUDIO_URL", DEFAULT_LM_STUDIO_URL),
        api_key=DEFAULT_LM_STUDIO_KEY,
    )


def parse_graph_reply(text: str) -> GraphBuilderAgentOutput:
    """Read the model's reply, allowing a code fence or text around the JSON object."""
    cleaned = _FENCE.sub("", text.strip())
    start, end = cleaned.find("{"), cleaned.rfind("}")
    if start < 0 or end <= start:
        raise GraphExtractionError(f"no JSON object in the reply: {text[:200]!r}")
    try:
        return GraphBuilderAgentOutput.model_validate(json.loads(cleaned[start : end + 1]))
    except (json.JSONDecodeError, ValidationError) as e:
        raise GraphExtractionError(f"reply is not the graph shape: {e}") from e


async def extract_graph(
    note_content: str,
    file_path: str,
    client: AsyncOpenAI,
    model: str | None = None,
) -> GraphBuilderAgentOutput:
    """
    Extract the graph from one note. Raises GraphExtractionError when the reply is empty or not
    the expected shape, so the caller counts the note as failed instead of storing nothing.
    """
    model = model or os.getenv("GRAPH_MODEL", DEFAULT_MODEL)
    response = await client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": get_graph_builder_prompt(note_content, file_path) + JSON_ONLY}],
        temperature=0.1,
        max_tokens=GRAPH_MAX_TOKENS,
        extra_body={"chat_template_kwargs": {"enable_thinking": False}},
    )
    choice = response.choices[0]
    text = choice.message.content or ""
    if not text.strip():
        raise GraphExtractionError(
            f"ev=graph_empty_reply model={model} finish={choice.finish_reason} "
            f'msg="The model returned no text. Raise GRAPH_MAX_TOKENS or set GRAPH_MODEL."'
        )
    output = parse_graph_reply(text)
    logger.info(
        "ev=graph_extracted model=%s entities=%d relationships=%d insights=%d",
        model, len(output.entities), len(output.relationships), len(output.insights),
    )
    return output
