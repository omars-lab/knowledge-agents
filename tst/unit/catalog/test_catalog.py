"""Unit tests for the catalog: vault reading, checker rules, rank, graph, generated sections.

All data is made up: fictional speakers, a placeholder video id, invented questions.
"""

from datetime import date
from pathlib import Path

import pytest
import yaml

from knowledge_agents.catalog import concepts, flow, generate, graph, rank
from knowledge_agents.catalog.__main__ import main
from knowledge_agents.catalog.check import check_vault
from knowledge_agents.catalog.rank import Answer, rank_question
from knowledge_agents.catalog.vault import Note, load_vault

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


def test_role_tags_must_name_a_known_role(tmp_path):
    q = FILES["questions/q-what-is-eval.md"]
    good = make_vault(tmp_path / "good", {"questions/q-what-is-eval.md": q.replace("weight: 1\n", "weight: 1\ntags: [role/architect, other]\n")})
    assert rules(good) == set()
    bad = make_vault(tmp_path / "bad", {"questions/q-what-is-eval.md": q.replace("weight: 1\n", "weight: 1\ntags: [role/archtect]\n")})
    assert "field" in rules(bad)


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


def test_rank_says_when_claims_have_no_named_speaker():
    answers = [Answer("unattributed", "agrees", None), Answer("unattributed", "nuance", None)]
    r = rank_question(answers, dependents=0, weight=0, newest_source=None)
    assert r.score == 0
    assert r.reasons == ["2 claims, none from a named speaker yet"]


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


# --- web discussion research ------------------------------------------------------------------

RESEARCH = (
    "question: q-what-is-eval\nresearched_at: 2026-11-01\nsearch_terms: [made up term]\n"
    "sites:\n"
    "  hackernews: {status: ok, searched: 1, found: 40}\n"
    "  arxiv: {status: ok, searched: 1, found: 9}\n"
    "  youtube: {status: couldnt_check, reason: yt-dlp timed out}\n"
    "  reddit: {status: couldnt_check, reason: HTTP 403 from reddit}\n"
    "links:\n"
    "  - {site: hackernews, url: 'https://example.org/hn/1', title: Ask about evals, where: Hacker News,"
    " date: 2026-09-01, role: asks, engagement: 120}\n"
    "  - {site: hackernews, url: 'https://example.org/hn/2', title: A debate on evals, where: Hacker News,"
    " date: 2024-01-01, role: discusses, engagement: 30}\n"
    "  - {site: arxiv, url: 'https://example.org/arxiv/3', title: An eval method, where: arXiv cs.CL,"
    " date: 2025-05-01, role: answers, engagement: null}\n"
)


def test_web_points_scale_cap_and_recency_from_research_date():
    web = rank.WebDiscussion({"Hacker News": 3}, newest=date(2026, 10, 1), researched_at=date(2026, 11, 1))
    points, reasons = rank.web_points(web)
    assert points == 2 + 1  # log2(1+3) = 2, plus 1 for a link in the year before research
    assert "Hacker News 3" in reasons[0]
    old = rank.WebDiscussion({"Hacker News": 3}, newest=date(2020, 1, 1), researched_at=date(2026, 11, 1))
    assert rank.web_points(old)[0] == 2
    many = rank.WebDiscussion({"Hacker News": 500}, newest=None, researched_at=date(2026, 11, 1))
    assert rank.web_points(many)[0] == rank.WEB_CAP
    assert rank.web_points(None) == (0.0, [])


def test_unresearched_question_says_so(tmp_path):
    root = make_vault(tmp_path)
    text = (root / "questions/q-what-is-eval.md").read_text()
    assert "## At a glance" in text and "not researched yet" in text
    assert "## Where it's discussed on the web" not in text


def test_research_file_feeds_glance_web_section_and_rank(tmp_path):
    before = make_vault(tmp_path / "a")
    after = make_vault(tmp_path / "b", {"research/q-what-is-eval.yaml": RESEARCH})
    assert check_vault(load_vault(after)).problems == []
    text = (after / "questions/q-what-is-eval.md").read_text()
    assert "3 relevant links: Hacker News 2, arXiv 1" in text
    assert "Couldn't check:** YouTube (yt-dlp timed out)" in text  # couldn't check, never 0
    assert "Not searched:** X (" in text and "Reddit (Reddit's search needs" in text  # left out on purpose
    assert "HTTP 403 from reddit" not in text  # an old Reddit entry reads as left out, not as a failure
    assert "1 ask it, 1 discuss it, 1 answer it" in text
    assert "### Asked" in text and "[Ask about evals](https://example.org/hn/1)" in text and "120 points" in text
    score = lambda root: generate.derive(load_vault(root)).ranks["q-what-is-eval"].score  # noqa: E731
    assert score(after) == score(before) + 2 + 1  # log2(1+3) = 2, plus 1 for the Sep 2026 link


EARLIER = "runs:\n  - {researched_at: 2026-10-01, search_terms: [made up term], found: {hackernews: 20, arxiv: 9}, links: 2}\n"


def test_earlier_run_with_the_same_terms_shows_a_trend(tmp_path):
    root = make_vault(tmp_path, {"research/q-what-is-eval.yaml": RESEARCH + EARLIER})
    assert check_vault(load_vault(root)).problems == []
    text = (root / "questions/q-what-is-eval.md").read_text()
    # 20 + 9 then, 40 + 9 now: up by more than 10%
    assert "**Over time:** rising since 2026-10-01" in text and "Hacker News 20 → 40, arXiv 9 → 9" in text
    other_terms = EARLIER.replace("[made up term]", "[another term]")
    root = make_vault(tmp_path / "o", {"research/q-what-is-eval.yaml": RESEARCH + other_terms})
    assert "Over time" not in (root / "questions/q-what-is-eval.md").read_text()  # different searches don't compare
    steady = EARLIER.replace("hackernews: 20", "hackernews: 38")
    root = make_vault(tmp_path / "s", {"research/q-what-is-eval.yaml": RESEARCH + steady})
    assert "**Over time:** steady" in (root / "questions/q-what-is-eval.md").read_text()


def test_one_run_shows_no_trend(tmp_path):
    root = make_vault(tmp_path, {"research/q-what-is-eval.yaml": RESEARCH})
    assert "Over time" not in (root / "questions/q-what-is-eval.md").read_text()


@pytest.mark.parametrize("change, rule", [
    (("links:\n", "runs: [{found: {hackernews: 1}}]\nlinks:\n"), "research"),  # an earlier run with no date
    (("links:\n", "runs: {a: 1}\nlinks:\n"), "research"),
    (("question: q-what-is-eval", "question: q-evals-trusted"), "research"),
    (("https://example.org/hn/1", "http://example.org/hn/1"), "research"),
    (("role: asks", "role: shouts"), "research"),
    (("reason: HTTP 403 from reddit", "note: nothing"), "research"),
    (("site: arxiv", "site: reddit"), "research"),  # a link from a site we couldn't check
    (("Ask about evals", "write to someone" + "@" + "realmail.org"), "private-text"),  # split so public-check passes
])
def test_bad_research_files_are_reported(tmp_path, change, rule):
    root = make_vault(tmp_path, {"research/q-what-is-eval.yaml": RESEARCH.replace(*change)})
    assert rule in rules(root)


def test_research_on_unknown_or_private_question_is_refused(tmp_path):
    root = make_vault(tmp_path, {"research/q-nope.yaml": RESEARCH.replace("q-what-is-eval", "q-nope")})
    assert "unknown-id" in rules(root)
    private_q = FILES["questions/q-what-is-eval.md"].replace("visibility: public", "visibility: private")
    root = make_vault(tmp_path / "p", {"private/questions/q-what-is-eval.md": private_q,
                                       "research/q-what-is-eval.yaml": RESEARCH},
                      drop=("questions/q-what-is-eval.md",))
    assert "private-search" in rules(root)


def test_search_terms_must_be_phrases(tmp_path):
    bad = FILES["questions/q-what-is-eval.md"].replace("depends_on: []", "depends_on: []\nsearch_terms: evals")
    assert "field" in rules(make_vault(tmp_path, {"questions/q-what-is-eval.md": bad}))
    good = bad.replace("search_terms: evals", "search_terms: [llm evals, eval design]")
    assert check_vault(load_vault(make_vault(tmp_path / "g", {"questions/q-what-is-eval.md": good}))).problems == []


def test_unreadable_research_file_is_reported(tmp_path):
    root = make_vault(tmp_path, {"research/q-what-is-eval.yaml": "question: [unclosed\n"})
    assert "unreadable" in rules(root)


def test_flow_page_links_each_question_and_escapes_text():
    page = flow.flow_page({"q-a": [], "q-b": ["q-a"]}, {"q-a": "Is <a> safe?", "q-b": "What next?"})
    assert 'href="questions/q-a"' in page and 'href="questions/q-b"' in page
    assert "Is &lt;a&gt; safe?" in page and "<a> safe" not in page
    assert page.index('id="q-a"') < page.index('id="q-b"')  # q-a helps answer one, so it comes first


def concept(cid: str, name: str, **fields) -> dict:
    meta = {"id": cid, "name": name, "type": "term", "aliases": [], "hidden_aliases": [],
            "match_case": "exact", "ambiguous": [], "definition": "A made-up idea.", "broader": [],
            "related": [], "wikidata": None, "url": None, "state": "proposed", "visibility": "public"}
    meta.update(fields)
    return {f"concepts/{cid}.md": f"---\n{yaml.safe_dump(meta, sort_keys=False)}---\n\n# {name}\n"}


def test_valid_concepts_pass(tmp_path):
    extra = {**concept("c-widget", "widget scoring", aliases=["WS"], related=["c-gadget"]),
             **concept("c-gadget", "gadget ranking", broader=["c-gizmo"], wikidata="Q42"),
             **concept("c-gizmo", "gizmo method", type="method")}
    assert rules(make_vault(tmp_path, extra)) == set()


@pytest.mark.parametrize("fields, rule", [
    ({"type": "person"}, "field"),
    ({"definition": ""}, "field"),
    ({"state": "done"}, "field"),
    ({"match_case": "sometimes"}, "field"),
    ({"aliases": "not a list"}, "field"),
    ({"ambiguous": ["nowhere"]}, "field"),
    ({"wikidata": "42"}, "wikidata"),
    ({"aliases": ["Widget Scoring"]}, "label-clash"),
    ({"aliases": ["agent"]}, "concept-stopword"),
    ({"match_case": "any", "aliases": ["WS"]}, "concept-short-name"),
    ({"broader": ["c-nothing"]}, "unknown-id"),
    ({"broader": ["sp-ada"]}, "wrong-kind"),
    ({"broader": ["c-widget"]}, "cycle"),
])
def test_bad_concept_fields_are_reported(tmp_path, fields, rule):
    assert rule in rules(make_vault(tmp_path, concept("c-widget", "widget scoring", **fields)))


def test_same_name_in_two_concepts_clashes_unless_marked_ambiguous(tmp_path):
    a = concept("c-a", "alpha thing", aliases=["shared name"])
    b = concept("c-b", "beta thing", aliases=["shared name"])
    assert "label-clash" in rules(make_vault(tmp_path / "1", {**a, **b}))
    b = concept("c-b", "beta thing", aliases=["shared name"], ambiguous=["shared name"])
    assert "label-clash" not in rules(make_vault(tmp_path / "2", {**a, **b}))


def test_concept_name_clashes_with_speaker_name(tmp_path):
    assert "label-clash" in rules(make_vault(tmp_path, concept("c-ada", "Ada Example")))


def test_broader_loop_is_reported(tmp_path):
    extra = {**concept("c-a", "alpha thing", broader=["c-b"]), **concept("c-b", "beta thing", broader=["c-a"])}
    assert "cycle" in rules(make_vault(tmp_path, extra))


def test_related_that_is_already_broader_is_reported(tmp_path):
    extra = {**concept("c-a", "alpha thing", broader=["c-b"], related=["c-b"]), **concept("c-b", "beta thing")}
    assert "concept-related" in rules(make_vault(tmp_path, extra))


def test_public_concept_cannot_point_at_private_one(tmp_path):
    extra = {**concept("c-a", "alpha thing", related=["c-b"]), "private/concepts/c-b.md":
             concept("c-b", "beta thing", visibility="private")["concepts/c-b.md"]}
    assert "public-to-private" in rules(make_vault(tmp_path, extra))


PAGES = {"glossary.md": "# Glossary\n", "review.md": "# Review\n"}


def block(root: Path, rel: str) -> str:
    text = (root / rel).read_text(encoding="utf-8")
    return text[text.find(generate.START):] if generate.START in text else ""


@pytest.mark.parametrize("name, text, found", [
    ("GPT-4", "We tried GPT-4.", True),
    ("GPT-4", "We tried GPT-4o today.", False),
    ("GPT-4", "We tried GPT-4.5 today.", False),
    ("pass@k", "Scored by pass@k here.", True),
    ("pass@k", "Scored by pass@kx here.", False),
    ("training data", "leaks into training\n  data quickly", True),
    ("widget", "a widgets list", False),
])
def test_name_pattern_keeps_names_whole(name, text, found):
    assert bool(concepts.name_pattern(name).search(text)) is found


def test_longest_name_takes_the_words():
    notes = [Note(id="q-x", kind="question", path="questions/q-x.md", meta={"question": "Is training data enough?"},
                  body="", text="")]
    fake = [Note(id="c-long", kind="concept", path="", meta={"name": "training data"}, body="", text=""),
            Note(id="c-short", kind="concept", path="", meta={"name": "training"}, body="", text="")]
    assert concepts.mentions(notes, fake) == {"q-x": {"c-long": "training data"}}


def test_proposed_concept_shows_only_on_its_own_page_and_review(tmp_path):
    root = make_vault(tmp_path, {**PAGES, **concept("c-data", "training data")})
    assert "[[v-panel-01]] (claim, as \"training data\")" in block(root, "concepts/c-data.md")
    assert "Proposed" in block(root, "concepts/c-data.md")
    assert "Concepts:" not in block(root, "claims/v-panel-01.md")
    assert "c-data" not in block(root, "glossary.md")
    assert "[[c-data]] **training data**" in block(root, "review.md")
    assert rules(root) == set()


def test_accepted_concept_marks_notes_and_joins_the_glossary(tmp_path):
    root = make_vault(tmp_path, {**PAGES, **concept("c-data", "training data", state="accepted")})
    assert "**Concepts:** [[c-data|training data]] (term)" in block(root, "claims/v-panel-01.md")
    assert "Mentioned in 1 note." in block(root, "glossary.md")
    assert "c-data" not in block(root, "review.md")
    assert rules(root) == set()


def test_private_note_never_listed_as_a_mention(tmp_path):
    private = ("---\nid: q-secret\nquestion: Is training data private?\ntheme: t-evals\nstatus: open\n"
               "state: proposed\nweight: 0\nvisibility: private\ndepends_on: []\n---\n")
    root = make_vault(tmp_path, {**concept("c-data", "training data", state="accepted"),
                                 "private/questions/q-secret.md": private})
    assert "q-secret" not in block(root, "concepts/c-data.md")


def test_private_concept_never_marks_a_public_note(tmp_path):
    secret = concept("c-data", "training data", state="accepted", visibility="private")["concepts/c-data.md"]
    claim = FILES["claims/v-panel-01.md"].replace(
        "visibility: public", "concepts_add:\n  - {id: c-data, text: training data}\nvisibility: public")
    root = make_vault(tmp_path, {**PAGES, "private/concepts/c-data.md": secret, "claims/v-panel-01.md": claim})
    assert "c-data" not in block(root, "claims/v-panel-01.md")
    assert "c-data" not in block(root, "glossary.md") + block(root, "review.md")
    assert "public-to-private" in rules(root)


def test_concepts_add_and_skip(tmp_path):
    extra = {**concept("c-data", "training data", state="accepted"),
             **concept("c-leak", "leak detection", state="accepted")}
    claim = FILES["claims/v-panel-01.md"].replace(
        "visibility: public",
        "concepts_add:\n  - {id: c-leak, text: leak into}\nconcepts_skip: [c-data]\nvisibility: public")
    root = make_vault(tmp_path, {**extra, "claims/v-panel-01.md": claim})
    line = block(root, "claims/v-panel-01.md")
    assert "[[c-leak|leak into]]" in line and "c-data" not in line
    assert rules(root) == set()


def test_concepts_add_with_words_not_in_the_note_is_reported(tmp_path):
    claim = FILES["claims/v-panel-01.md"].replace(
        "visibility: public", "concepts_add:\n  - {id: c-data, text: nowhere words}\nvisibility: public")
    root = make_vault(tmp_path, {**concept("c-data", "training data"), "claims/v-panel-01.md": claim})
    assert "concept-text" in rules(root)


def test_build_reports_a_concept_no_note_names(tmp_path, capsys):
    root = make_vault(tmp_path, concept("c-none", "gizmo method"))
    assert main(["build", "--vault", str(root)]) == 0
    out = capsys.readouterr()
    assert "concept c-none is found in no public note" in out.out
    assert "ev=concept_hits" in out.err and "unmatched=1" in out.err
