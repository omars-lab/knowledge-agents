"""
Integration test configuration and fixtures: thin conftest delegating to modules.

The old OpenAI-agent fixtures (agents_client, litellm_api_key, vector_store) are no longer
loaded: they needed the retired LiteLLM proxy (docs/issues/retire-openai-agent-path.md).
"""
from tst.integration.fixtures.cleanup import *  # noqa: F401,F403
from tst.integration.fixtures.db_setup import *  # noqa: F401,F403
from tst.integration.fixtures.http_client import *  # noqa: F401,F403
from tst.integration.fixtures.integ_test_data import *  # noqa: F401,F403
from tst.integration.fixtures.test_improvements import *  # noqa: F401,F403
