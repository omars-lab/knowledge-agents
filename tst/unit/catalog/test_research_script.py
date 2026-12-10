"""Tests for the research skill's script (made-up links only)."""

import importlib.util
from datetime import date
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



STORED = (
    "question: q-made-up\nresearched_at: 2026-11-01\nsearch_terms: [made up term]\n"
    "sites:\n  hackernews: {status: ok, searched: 1, found: 40}\n"
    "  youtube: {status: ok, searched: 1, found: null}\n"
    "  arxiv: {status: couldnt_check, reason: timed out}\n"
    "links:\n  - {site: hackernews, url: 'https://example.org/1', title: A, role: asks}\n"
    "runs:\n  - {researched_at: 2026-10-01, search_terms: [made up term], found: {hackernews: 20}, links: 3}\n"
)


@pytest.mark.unit
def test_a_new_run_keeps_the_stored_run_beside_the_earlier_ones(tmp_path):
    path = tmp_path / "q-made-up.yaml"
    assert research.earlier_runs(path, date(2026, 12, 1)) == []  # nothing stored yet
    path.write_text(STORED)
    runs = research.earlier_runs(path, date(2026, 12, 1))
    assert [str(r["researched_at"]) for r in runs] == ["2026-10-01", "2026-11-01"]
    # only sites that were searched and gave a count; links are counted, not kept
    assert runs[-1]["found"] == {"hackernews": 40} and runs[-1]["links"] == 1
    # a second merge on the same day replaces that day's run instead of adding it
    assert len(research.earlier_runs(path, date(2026, 11, 1))) == 1


@pytest.mark.unit
def test_an_older_batch_is_not_merged_over_a_newer_run(tmp_path):
    path = tmp_path / "q-made-up.yaml"
    path.write_text(STORED)
    with pytest.raises(research.ResearchError, match="newer than this batch"):
        research.earlier_runs(path, date(2026, 10, 15))
