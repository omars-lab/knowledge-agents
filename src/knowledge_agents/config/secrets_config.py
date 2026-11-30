"""Secrets configuration.

Secrets come from environment variables, filled from `.env` (git-ignored). The older loaders for
the OpenAI key and Docker secret files went with the retired OpenAI-library API
(docs/issues/retire-openai-agent-path.md).
"""

import os


def require_env(name: str, purpose: str) -> str:
    """Return an environment variable that must be set, or stop with the fix.

    This repo is public, so passwords never have a default in code; they come from `.env`.
    """
    value = os.getenv(name, "").strip()
    if not value:
        raise SystemExit(
            f'ev=config_missing key={name} msg="{purpose} needs {name}. Set it in .env '
            f'(see .env.example), then run with it exported: set -a; . ./.env; set +a"'
        )
    return value
