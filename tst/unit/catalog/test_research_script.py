"""Tests for the research skill's script (made-up links only)."""

import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[3] / ".claude" / "skills" / "research-questions" / "scripts" / "research.py"
_spec = importlib.util.spec_from_file_location("research_script", SCRIPT)
research = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(research)


def link(n, title, site="hackernews", points=1):
    return {"site": site, "url": f"https://example.org/{site}/{n}", "title": title, "engagement": points}


@pytest.mark.unit
def test_same_post_submitted_again_counts_once_keeping_the_most_points():
    links = [
        link(1, "Show: Approval Gate for agents", points=3),
        link(2, "Another post"),
        link(3, "show:  approval gate for AGENTS", points=40),
        link(4, "Show: Approval Gate for agents", points=None),
    ]
    kept, repeats = research.drop_repeats(links)
    assert repeats == 2
    assert [k["url"] for k in kept] == ["https://example.org/hackernews/3", "https://example.org/hackernews/2"]


@pytest.mark.unit
def test_same_title_on_two_sites_is_two_links():
    kept, repeats = research.drop_repeats([link(1, "Scaling laws"), link(2, "Scaling laws", site="youtube")])
    assert repeats == 0
    assert len(kept) == 2


@pytest.mark.unit
def test_reddit_credentials_come_from_env_then_dot_env_and_are_refused_when_missing(tmp_path, monkeypatch):
    for key in research.REDDIT_KEYS:
        monkeypatch.delenv(key, raising=False)
    monkeypatch.setattr(research, "REPO", tmp_path)
    monkeypatch.setattr(research, "_reddit_token", {})
    assert research.reddit_credentials() is None
    with pytest.raises(research.ResearchError, match="REDDIT_CLIENT_ID"):
        research.reddit("made-up term")
    (tmp_path / ".env").write_text('OTHER=1\nREDDIT_CLIENT_ID="fake-id"\nREDDIT_CLIENT_SECRET=fake-secret\n')
    assert research.reddit_credentials() == ("fake-id", "fake-secret")
    monkeypatch.setenv("REDDIT_CLIENT_ID", "env-id")
    assert research.reddit_credentials() == ("env-id", "fake-secret")
    monkeypatch.delenv("REDDIT_CLIENT_ID")
    (tmp_path / ".env").write_text("export REDDIT_CLIENT_ID=fake-id  # my app\nREDDIT_CLIENT_SECRET='fake-secret'\n")
    assert research.reddit_credentials() == ("fake-id", "fake-secret")


@pytest.mark.unit
def test_reddit_token_is_renewed_when_it_runs_out(monkeypatch):
    calls = []

    def fake_get(url, site, headers=None, data=None):
        calls.append(url)
        return b'{"access_token": "tok-%d", "expires_in": 3600}' % len(calls)

    clock = [1000.0]
    monkeypatch.setattr(research, "get", fake_get)
    monkeypatch.setattr(research, "reddit_credentials", lambda: ("fake-id", "fake-secret"))
    monkeypatch.setattr(research.time, "monotonic", lambda: clock[0])
    monkeypatch.setattr(research, "_reddit_token", {})
    assert research.reddit_token() == "tok-1"
    clock[0] += 600
    assert research.reddit_token() == "tok-1" and len(calls) == 1
    clock[0] += 3000
    assert research.reddit_token() == "tok-2" and len(calls) == 2
