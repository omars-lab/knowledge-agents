"""require_env: passwords come from the environment, never a default in code."""

import pytest

from knowledge_agents.config.secrets_config import require_env


@pytest.mark.unit
def test_returns_the_value_when_set(monkeypatch):
    monkeypatch.setenv("FAKE_SERVICE_PASSWORD", "  not-a-real-secret  ")
    assert require_env("FAKE_SERVICE_PASSWORD", "a test") == "not-a-real-secret"


@pytest.mark.unit
@pytest.mark.parametrize("value", [None, "", "   "])
def test_stops_with_the_fix_when_missing(monkeypatch, value):
    if value is None:
        monkeypatch.delenv("FAKE_SERVICE_PASSWORD", raising=False)
    else:
        monkeypatch.setenv("FAKE_SERVICE_PASSWORD", value)
    with pytest.raises(SystemExit) as stop:
        require_env("FAKE_SERVICE_PASSWORD", "a test")
    message = str(stop.value)
    assert "ev=config_missing key=FAKE_SERVICE_PASSWORD" in message
    assert ".env.example" in message
