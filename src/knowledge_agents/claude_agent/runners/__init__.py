"""Two ways to run the agent over one stand-alone tool server: the SDK and `claude -p`.

Pick one with CLAUDE_AGENT_RUNNER=sdk|cli; the default, "inprocess", is the older path in
agent.py whose tools live inside the SDK's own process.
"""

from .base import RUNNERS, RunnerError

__all__ = ["RUNNERS", "RunnerError"]
