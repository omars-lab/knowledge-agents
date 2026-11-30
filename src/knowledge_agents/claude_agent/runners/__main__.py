"""Ask the agent one question through a chosen runner, without the API server, and print its events.

    python -m knowledge_agents.claude_agent.runners --runner cli "what do my notes say about X?"

One JSON event per line on stdout; logs on stderr. Settings come from CLAUDE_AGENT_* as usual.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import logging
import sys

from ..agent import stream_agent_response
from ..config import ClaudeAgentSettings
from .base import RUNNERS


async def _main(args: argparse.Namespace) -> int:
    overrides = {"runner": args.runner}
    if args.model:
        overrides["claude_model"] = args.model
    if args.max_turns:
        overrides["max_turns"] = args.max_turns
    settings = ClaudeAgentSettings(**overrides)
    async for event in stream_agent_response(args.message, settings, args.resume):
        if args.text_only:
            if event["type"] == "text":
                print(event["content"], end="", flush=True)
        else:
            print(json.dumps(event), flush=True)
    if args.text_only:
        print()
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("message")
    parser.add_argument("--runner", choices=RUNNERS, default="cli")
    parser.add_argument("--model", help="e.g. claude-haiku-5-5; default is the setting")
    parser.add_argument("--max-turns", type=int)
    parser.add_argument("--resume", help="a session id from an earlier answer")
    parser.add_argument("--text-only", action="store_true", help="print only the answer's text")
    args = parser.parse_args()
    logging.basicConfig(stream=sys.stderr, level=logging.INFO,
                        format="%(asctime)s pid=%(process)d %(levelname)s %(name)s %(message)s")
    sys.exit(asyncio.run(_main(args)))


if __name__ == "__main__":
    main()
