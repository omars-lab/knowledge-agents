"""Tests for the make-cards script's drawing loop: retry, reuse and cleanup (made-up cards, Chrome faked)."""

import importlib.util
import struct
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[3] / ".claude" / "skills" / "make-cards" / "scripts" / "cards.py"
_spec = importlib.util.spec_from_file_location("cards_script", SCRIPT)
script = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(script)


def made_up_card(cid="v-test-01"):
    return script.Card(id=cid, question="Is a made-up question answered?", question_id="q-made-up",
                       stance="agrees", statement="A made-up speaker says the made-up thing works.",
                       speaker="", speaker_role="", channel="Example Channel", video_title="Example video",
                       at_seconds=42, link="https://www.youtube.com/watch?v=example&t=42s")


def fake_png(path, width, height):
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\x0d" + b"IHDR" + struct.pack(">II", width, height))


class FakeChrome:
    """Stands in for headless Chrome; `fail` lists which calls (1-based) exit 2 without a PNG."""

    def __init__(self, fail=()):
        self.calls, self.fail = 0, set(fail)

    def __call__(self, html_path, png, width, height):
        self.calls += 1
        if self.calls in self.fail:
            return subprocess.CompletedProcess([], 2, stdout="", stderr="Teardown watchdog expired")
        fake_png(png, width, height)
        return subprocess.CompletedProcess([], 0, stdout='<div data-fit="ok"></div>', stderr="")


@pytest.fixture
def chrome(monkeypatch):
    monkeypatch.setattr(script, "CHROME", sys.executable)  # any file that exists

    def install(fake):
        monkeypatch.setattr(script, "_run_chrome", fake)
        return fake

    return install


@pytest.mark.unit
def test_a_failed_draw_is_tried_once_more(chrome, tmp_path):
    fake = chrome(FakeChrome(fail={1}))
    row = script.draw_card(made_up_card(), tmp_path, {})
    assert fake.calls == len(script.SIZES) + 1
    assert len(row["files"]) == len(script.SIZES)


@pytest.mark.unit
def test_two_failures_delete_only_that_card(chrome, tmp_path):
    chrome(FakeChrome())
    script.draw_card(made_up_card("v-test-01"), tmp_path, {})
    chrome(FakeChrome(fail={1, 2}))
    with pytest.raises(script.CardsError, match="twice"):
        script.draw_card(made_up_card("v-test-02"), tmp_path, {})
    assert not (tmp_path / "v-test-02").exists()
    assert len(list((tmp_path / "v-test-01").glob("*.png"))) == len(script.SIZES)


@pytest.mark.unit
def test_an_unchanged_card_is_not_drawn_again(chrome, tmp_path):
    chrome(FakeChrome())
    script.draw_card(made_up_card(), tmp_path, {})
    again = chrome(FakeChrome())
    script.draw_card(made_up_card(), tmp_path, {})
    assert again.calls == 0


@pytest.mark.unit
def test_a_changed_card_is_drawn_again(chrome, tmp_path):
    chrome(FakeChrome())
    script.draw_card(made_up_card(), tmp_path, {})
    again = chrome(FakeChrome())
    changed = made_up_card()
    changed.statement = "A made-up speaker now says something else."
    script.draw_card(changed, tmp_path, {})
    assert again.calls == len(script.SIZES)


@pytest.mark.unit
def test_stale_folders_go_unless_only_some_cards_are_drawn(chrome, tmp_path, monkeypatch):
    chrome(FakeChrome())
    monkeypatch.setattr(script, "load_vault", lambda _: None)
    monkeypatch.setattr(script, "private_markers", lambda _: {})
    monkeypatch.setattr(script, "cards", lambda _: ([made_up_card("v-test-01"), made_up_card("v-test-02")], []))
    (tmp_path / "v-gone-01").mkdir()
    script.build(tmp_path, tmp_path, only=["v-test-01"])
    assert (tmp_path / "v-gone-01").exists()
    script.build(tmp_path, tmp_path, only=[])
    assert not (tmp_path / "v-gone-01").exists()
    assert (tmp_path / "manifest.json").exists()
