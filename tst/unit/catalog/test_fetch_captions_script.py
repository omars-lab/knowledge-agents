"""Tests for the ingest skill's caption fetch script (made-up ids, no network)."""

import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[3] / ".claude" / "skills" / "ingest-source" / "scripts" / "fetch_captions.py"
_spec = importlib.util.spec_from_file_location("fetch_captions_script", SCRIPT)
fetch_captions = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fetch_captions)


@pytest.mark.unit
def test_an_id_starting_with_a_dash_is_a_target_not_an_option():
    args = fetch_captions.parse(["aaaaaaaaaaa", "-bbbbbbbbbb", "--turns", "https://youtu.be/ccccccccccc"])
    assert args.turns and not args.refresh
    assert sorted(args.targets) == ["-bbbbbbbbbb", "aaaaaaaaaaa", "https://youtu.be/ccccccccccc"]


@pytest.mark.unit
@pytest.mark.parametrize("target,want", [
    ("https://www.youtube.com/watch?v=-bbbbbbbbbb&t=30s", "-bbbbbbbbbb"),
    ("https://youtu.be/aaaaaaaaaaa?si=x", "aaaaaaaaaaa"),
    ("aaaaaaaaaaa", "aaaaaaaaaaa"),
])
def test_video_id_from_url_or_bare_id(target, want):
    assert fetch_captions.video_id(target) == want


@pytest.mark.unit
def test_no_id_fails_loudly():
    with pytest.raises(fetch_captions.FetchError):
        fetch_captions.video_id("https://example.org/not-a-video")
