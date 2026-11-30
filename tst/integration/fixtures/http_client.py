"""
Integration event-loop and service-wait fixtures.
"""
import asyncio
import logging
import os
import time

import pytest
import requests
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from knowledge_agents.config.secrets_config import require_env

logger = logging.getLogger(__name__)


@pytest.fixture(scope="session")
@pytest.mark.fixtures_integration
def event_loop():
    """Create an instance of the default event loop for the test session."""
    policy = asyncio.get_event_loop_policy()
    loop = policy.new_event_loop()
    try:
        yield loop
    finally:
        # Explicitly close to avoid DeprecationWarning about unclosed loop
        loop.close()


@pytest.fixture(scope="session")
@pytest.mark.fixtures_integration
async def wait_for_services():
    """
    Wait for Postgres to accept connections before running tests.

    This used to wait on the old agentic-api's /health, which is retired
    (docs/issues/retire-openai-agent-path.md). The database tests need Postgres; the Claude
    Agent tests check their own server and skip unless CLAUDE_AGENT_TESTS_ENABLED is on.
    """
    db_url = require_env("DATABASE_URL", "the integration tests")
    if db_url.startswith("postgresql://"):
        db_url = db_url.replace("postgresql://", "postgresql+asyncpg://", 1)

    max_wait = 180  # seconds
    start_time = time.time()
    last_error = None
    while time.time() - start_time < max_wait:
        engine = create_async_engine(db_url)
        try:
            async with engine.connect() as conn:
                await conn.execute(text("SELECT 1"))
            logger.info("ev=services_ready service=postgres")
            return
        except Exception as e:  # refused, DNS not ready yet, server still starting
            last_error = f"{type(e).__name__}: {e}"
        finally:
            await engine.dispose()
        await asyncio.sleep(2)

    error_msg = (
        f"ev=services_timeout service=postgres wait={max_wait}s last_error={last_error!r} "
        f'msg="Postgres did not accept connections. Start it with: docker compose up -d postgres"'
    )
    logger.error(error_msg)
    pytest.fail(error_msg)


@pytest.fixture
@pytest.mark.fixtures_integration
def tidy_mcp_url():
    """Get tidy-mcp service URL from environment"""
    return os.getenv("TIDY_MCP_URL", "http://tidy-mcp:8000")


@pytest.fixture
@pytest.mark.fixtures_integration
def tidy_mcp_available(tidy_mcp_url):
    """Check if tidy-mcp service is available and healthy"""
    try:
        response = requests.get(f"{tidy_mcp_url}/health", timeout=5)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False
