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

