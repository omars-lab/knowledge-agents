"""Unit tests for the catalog: vault reading, checker rules, rank, graph, generated sections.

All data is made up: fictional speakers, a placeholder video id, invented questions.
"""

from datetime import date
from pathlib import Path

import pytest

from knowledge_agents.catalog import flow, generate, graph
from knowledge_agents.catalog.__main__ import main
from knowledge_agents.catalog.check import check_vault
from knowledge_agents.catalog.rank import Answer, rank_question
from knowledge_agents.catalog.vault import load_vault

pytestmark = pytest.mark.unit

VIDEO_URL = "https://www.youtube.com/watch?v=AAAAAAAAAAA"

FILES = {
    "themes/t-evals.md": "---\nid: t-evals\ntitle: Evaluating models\nvisibility: public\n---\n\nHow we know a model is good.\n",
    "questions/q-what-is-eval.md": (
        "---\nid: q-what-is-eval\nquestion: What counts as an eval?\ntheme: t-evals\nstatus: open\n"
        "state: proposed\nweight: 1\nvisibility: public\ndepends_on: []\n---\n\nThe basic term.\n"
    ),
    "questions/q-evals-trusted.md": (
        "---\nid: q-evals-trusted\nquestion: Can public benchmarks be trusted?\ntheme: t-evals\nstatus: contested\n"
        "state: proposed\nweight: 0\nvisibility: public\n"
        "depends_on:\n  - {id: q-what-is-eval, reason: you need the term first}\n---\n\nAbout leaks.\n"
    ),
    "speakers/sp-ada.md": "---\nid: sp-ada\nname: Ada Example\nvisibility: public\n---\n",
    "speakers/sp-bo.md": "---\nid: sp-bo\nname: Bo Sample\nvisibility: public\n---\n",
    "sources/videos/v-panel.md": (
        f"---\nid: v-panel\ntitle: A made-up panel\nchannel: Example Channel\nurl: {VIDEO_URL}\n"
        "published: 2026-10-01\nspeakers: [sp-ada, sp-bo]\nvisibility: public\n---\n"
    ),
    "claims/v-panel-01.md": (
        "---\nid: v-panel-01\nstatement: Benchmarks leak into training data, so scores overstate skill.\n"
        "source: v-panel\nspeaker: sp-ada\nanswers:\n  - {question: q-evals-trusted, stance: disagrees}\n"
        f"new: true\nstart_seconds: 120\nend_seconds: 180\nlink: {VIDEO_URL}&t=120s\n"
        "verified_at: 2026-10-02\npassage_hash: abc123\nvisibility: public\n---\n"
    ),
    "claims/v-panel-02.md": (
        "---\nid: v-panel-02\nstatement: Held-out sets still track real progress.\n"
        "source: v-panel\nspeaker: sp-bo\nanswers:\n  - {question: q-evals-trusted, stance: agrees}\n"
        f"new: true\nstart_seconds: 200\nend_seconds: 240\nlink: {VIDEO_URL}&t=200s\n"
        "verified_at: 2026-10-02\npassage_hash: def456\nvisibility: public\n---\n\n> held-out sets still matter\n"
    ),
    "index.md": "# Key questions\n",
}


def make_vault(tmp_path: Path, extra: dict | None = None, drop: tuple = ()) -> Path:
    root = tmp_path / "vault"
    for rel, text in {**FILES, **(extra or {})}.items():
        if rel in drop:
            continue
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    generate.write(load_vault(root))
    return root


def rules(root: Path) -> set[str]:
    return {p.rule for p in check_vault(load_vault(root)).problems}


def test_valid_vault_passes(tmp_path):
    root = make_vault(tmp_path)
    report = check_vault(load_vault(root))
    assert report.problems == []
    assert ("transcript-timestamps" in {r for r, _ in report.skipped})


def test_generated_question_block_lists_answers_dependents_and_rank(tmp_path):
    root = make_vault(tmp_path)
    text = (root / "questions/q-evals-trusted.md").read_text()
    assert "### Agrees" in text and "[[v-panel-02]]" in text
    assert "### Disagrees" in text and "[[v-panel-01]]" in text
    assert "contested: 1 agree, 1 disagree" in text
    base = (root / "questions/q-what-is-eval.md").read_text()
    assert "- [[q-evals-trusted]]" in base  # depended on by


def test_theme_reading_order_puts_dependency_first(tmp_path):
    root = make_vault(tmp_path)
    text = (root / "themes/t-evals.md").read_text()
    assert text.index("1. [[q-what-is-eval]]") < text.index("2. [[q-evals-trusted]]")
    assert "q_what_is_eval --> q_evals_trusted" in text


def test_build_is_idempotent_and_keeps_hand_text(tmp_path):
    root = make_vault(tmp_path)
    assert generate.write(load_vault(root)) == []
    assert "About leaks." in (root / "questions/q-evals-trusted.md").read_text()


def test_stale_generated_section_is_reported(tmp_path):
    root = make_vault(tmp_path)
    p = root / "claims/v-panel-02.md"
    p.write_text(p.read_text().replace("stance: agrees", "stance: nuance"))
    assert "generated-stale" in rules(root)


def test_unknown_ids_and_wrong_kinds(tmp_path):
    root = make_vault(
        tmp_path,
        {"claims/v-panel-03.md": FILES["claims/v-panel-01.md"].replace("v-panel-01", "v-panel-03").replace("q-evals-trusted", "q-missing").replace("speaker: sp-ada", "speaker: q-what-is-eval")},
    )
    assert {"unknown-id", "wrong-kind"} <= rules(root)


def test_dependency_cycle_is_reported_and_build_refuses(tmp_path, capsys):
    loop = FILES["questions/q-what-is-eval.md"].replace("depends_on: []", "depends_on:\n  - {id: q-evals-trusted, reason: loop}")
    root = make_vault(tmp_path, drop=("questions/q-what-is-eval.md",))
    (root / "questions/q-what-is-eval.md").write_text(loop)
    assert "cycle" in rules(root)
    assert main(["build", "--vault", str(root)]) == 1


def test_claim_must_answer_a_question(tmp_path):
    orphan = FILES["claims/v-panel-01.md"].replace("answers:\n  - {question: q-evals-trusted, stance: disagrees}\n", "")
    root = make_vault(tmp_path, {"claims/v-panel-01.md": orphan})
    assert "orphan-claim" in rules(root)


def test_video_claim_needs_timestamp_link_and_verification(tmp_path):
    bad = (
        FILES["claims/v-panel-01.md"]
        .replace("start_seconds: 120", "start_seconds: 121")
        .replace("verified_at: 2026-10-02\n", "")
    )
    root = make_vault(tmp_path, {"claims/v-panel-01.md": bad})
    assert {"link", "unverified"} <= rules(root)


def test_note_claim_needs_heading_path(tmp_path):
    extra = {
        "sources/notes/n-reading.md": "---\nid: n-reading\ntitle: Reading list\ndate: 2026-09-01\nvisibility: public\n---\n",
        "claims/n-reading-01.md": (
            "---\nid: n-reading-01\nstatement: Small evals beat no evals.\nsource: n-reading\nspeaker: unattributed\n"
            "answers:\n  - {question: q-what-is-eval, stance: nuance}\nnew: true\nvisibility: public\n---\n"
        ),
    }
    root = make_vault(tmp_path, extra)
    assert "position" in rules(root)


def test_quotes_limited_to_one_short_one(tmp_path):
    long_quote = "> " + " ".join(["word"] * 20) + "\n"
    bad = FILES["claims/v-panel-02.md"] + "\n" + long_quote
    root = make_vault(tmp_path, {"claims/v-panel-02.md": bad})
    assert "quote" in rules(root)


def test_public_note_cannot_point_at_private(tmp_path):
    private = "---\nid: q-secret\nquestion: A private question?\nstatus: open\nstate: proposed\nvisibility: private\n---\n"
    linked = FILES["questions/q-what-is-eval.md"].replace("The basic term.", "See [[q-secret]].")
    root = make_vault(tmp_path, {"private/questions/q-secret.md": private, "questions/q-what-is-eval.md": linked})
    found = check_vault(load_vault(root)).problems
    assert any(p.rule == "public-to-private" and "q-what-is-eval" in p.path for p in found)


def test_private_notes_stay_out_of_generated_sections(tmp_path):
    private_claim = (
        FILES["claims/v-panel-01.md"].replace("v-panel-01", "v-panel-09").replace("visibility: public", "visibility: private")
    )
    root = make_vault(tmp_path, {"private/claims/v-panel-09.md": private_claim})
    assert "v-panel-09" not in (root / "questions/q-evals-trusted.md").read_text()
    assert "v-panel-09" not in (root / "index.md").read_text()
    assert check_vault(load_vault(root)).problems == []


def test_visibility_must_match_folder(tmp_path):
    misplaced = FILES["speakers/sp-bo.md"].replace("visibility: public", "visibility: private")
    root = make_vault(tmp_path, {"speakers/sp-bo.md": misplaced})
    assert "visibility" in rules(root)


@pytest.mark.parametrize(
    "line",
    [
        # Built from parts so this test file itself passes the public check.
        "/" + "Users/someone/notes/x.md",
        "write to someone" + "@" + "realmail.org",
        "Library/Containers/co.noteplan.NotePlan3/Data",
    ],
)
def test_private_text_is_refused_in_public_notes(tmp_path, line):
    bad = FILES["speakers/sp-ada.md"] + f"\n{line}\n"
    root = make_vault(tmp_path, {"speakers/sp-ada.md": bad})
    assert "private-text" in rules(root)


def test_pasted_transcript_is_refused(tmp_path):
    transcript = "\n".join(f"00:0{i}:00.000 --> 00:0{i}:05.000\nsome words" for i in range(6))
    bad = FILES["sources/videos/v-panel.md"] + "\n" + transcript + "\n"
    root = make_vault(tmp_path, {"sources/videos/v-panel.md": bad})
    assert "raw-transcript" in rules(root)


def test_unreadable_and_misplaced_files_are_reported(tmp_path):
    root = make_vault(tmp_path, {"questions/no-frontmatter.md": "just text\n", "misc/stray.md": "---\nid: x\n---\n"})
    assert "unreadable" in rules(root)


def test_check_command_exit_codes(tmp_path, capsys):
    root = make_vault(tmp_path)
    assert main(["check", "--vault", str(root)]) == 0
    assert main(["check", "--vault", str(tmp_path / "nope")]) == 2


# --- rank and graph -------------------------------------------------------------------------


def test_rank_formula_and_reasons():
    answers = [
        Answer("sp-a", "agrees", date(2026, 10, 1)),
        Answer("sp-b", "disagrees", date(2026, 10, 1)),
        Answer("unattributed", "agrees", None),
    ]
    r = rank_question(answers, dependents=2, weight=1, newest_source=date(2026, 11, 1))
    # 2 speakers x2 + 2 dependents x1.5 + contested min(2,1)=1 x2 + recent 1 + weight 1 x2
    assert r.score == 4 + 3 + 2 + 1 + 2
    assert len(r.reasons) == 5


def test_rank_with_nothing_says_so():
    r = rank_question([], dependents=0, weight=0, newest_source=None)
    assert r.score == 0 and r.reasons == ["no answers, dependents or weight yet"]


def test_old_sources_get_no_recency_point():
    r = rank_question([Answer("sp-a", "agrees", date(2026, 1, 1))], 0, 0, newest_source=date(2026, 11, 1))
    assert r.score == 2


def test_find_cycle_and_reading_order():
    assert graph.find_cycle({"a": ["b"], "b": ["c"], "c": ["a"]}) == ["a", "b", "c", "a"]
    assert graph.find_cycle({"a": ["b"], "b": [], "c": ["x"]}) is None
    order = graph.reading_order(["a", "b", "c"], {"a": ["b"], "b": [], "c": []}, {"c": 5, "b": 1, "a": 9})
    assert order == ["c", "b", "a"]


def test_flow_rows_sort_by_dependents_and_drop_unknown_targets():
    # base <- mid <- top, and base <- side; "hidden" is not in the set (e.g. private), so it is dropped
    edges = {"q-base": [], "q-mid": ["q-base"], "q-top": ["q-mid", "q-hidden"], "q-side": ["q-base"]}
    rows = flow.flow_rows(edges)
    assert [r.id for r in rows] == ["q-base", "q-mid", "q-side", "q-top"]
    base = rows[0]
    assert base.helps == ["q-mid", "q-side"] and base.needs == [] and base.downstream == 3
    top = next(r for r in rows if r.id == "q-top")
    assert top.needs == ["q-mid"] and top.helps == []


def test_flow_page_links_each_question_and_escapes_text():
    page = flow.flow_page({"q-a": [], "q-b": ["q-a"]}, {"q-a": "Is <a> safe?", "q-b": "What next?"})
    assert 'href="questions/q-a"' in page and 'href="questions/q-b"' in page
    assert "Is &lt;a&gt; safe?" in page and "<a> safe" not in page
    assert page.index('id="q-a"') < page.index('id="q-b"')  # q-a helps answer one, so it comes first
