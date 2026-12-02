"""The rules `make vault-check` enforces. Each problem names the file, the rule and the fix.

Rules that need something outside git (the cached transcripts) are reported as skipped, never
as passed.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from typing import Any

from knowledge_agents.catalog import concepts, discussion, generate, graph, suggestions
from knowledge_agents.catalog.derive import STANCES, as_date, claim_answers
from knowledge_agents.catalog.patterns import HOME_RE, NOTEPLAN_PATH_RE, TRANSCRIPT_LINE_RE, bad_emails
from knowledge_agents.catalog.rank import UNATTRIBUTED
from knowledge_agents.catalog.vault import Note, Vault

QUESTION_STATUS = {"open", "partly-answered", "contested", "settled"}
QUESTION_STATE = {"proposed", "accepted"}
# Who a question is for, as a `role/<name>` tag; the site makes a page per tag.
QUESTION_ROLES = {"architect", "philosopher", "practitioner"}
MAX_QUOTE_WORDS = 14  # "under 15 words"
MAX_TRANSCRIPT_LINES = 4  # five or more transcript-looking lines means a pasted transcript
YOUTUBE_ID_RE = re.compile(r"^https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})$")
WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
BLOCKQUOTE_RE = re.compile(r"(?:^>.*(?:\n|$))+", re.MULTILINE)
FENCE_RE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)


@dataclass(frozen=True)
class Problem:
    path: str
    rule: str
    message: str
    fix: str

    def __str__(self) -> str:
        return f"{self.path}: [{self.rule}] {self.message}. Fix: {self.fix}"


@dataclass
class Report:
    problems: list[Problem]
    skipped: list[tuple[str, str]]  # (rule, why it could not run here)
    notes: int


def _need(meta: dict[str, Any], key: str) -> bool:
    value = meta.get(key)
    return value is None or (isinstance(value, str) and not value.strip())


class _Checker:
    def __init__(self, vault: Vault):
        self.v = vault
        self.problems: list[Problem] = []

    def add(self, path: str, rule: str, message: str, fix: str) -> None:
        self.problems.append(Problem(path, rule, message, fix))

    def ref(self, note: Note, target: Any, kinds: set[str], field: str) -> Note | None:
        """Check one reference: it resolves, to the right kind, and public never points at private."""
        if target is None or str(target).strip() == "":
            return None
        tid = str(target)
        other = self.v.notes.get(tid)
        if other is None:
            self.add(note.path, "unknown-id", f"{field} points at '{tid}', which no note has", f"create {tid}.md or correct the id")
            return None
        if other.kind not in kinds:
            self.add(note.path, "wrong-kind", f"{field} '{tid}' is a {other.kind}, expected {' or '.join(sorted(kinds))}", "point it at the right kind of note")
            return None
        if note.public and not other.public:
            self.add(note.path, "public-to-private", f"{field} points at private note '{tid}'", "remove the link, or promote the private note first")
        return other

    # --- per kind ---------------------------------------------------------------------------

    def visibility(self, n: Note) -> None:
        if n.visibility not in {"public", "private"}:
            self.add(n.path, "visibility", f"visibility is '{n.visibility}'", "set visibility: public or private")
        elif n.in_private_dir and n.public:
            self.add(n.path, "visibility", "a note under private/ is marked public", "set visibility: private (a note leaves private/ only after Omar has read and OK'd it)")
        elif not n.in_private_dir and not n.public:
            self.add(n.path, "visibility", "a private note sits outside private/", "move it under vault/private/")

    def question(self, n: Note) -> None:
        m = n.meta
        q = m.get("question")
        if not isinstance(q, str) or not q.strip().endswith("?"):
            self.add(n.path, "field", "question must be a sentence ending in '?'", "set question: \"...?\"")
        if m.get("status") not in QUESTION_STATUS:
            self.add(n.path, "field", f"status is '{m.get('status')}'", f"use one of {sorted(QUESTION_STATUS)}")
        if m.get("state") not in QUESTION_STATE:
            self.add(n.path, "field", f"state is '{m.get('state')}'", f"use one of {sorted(QUESTION_STATE)}")
        w = m.get("weight", 0)
        if not isinstance(w, int) or isinstance(w, bool) or not 0 <= w <= 3:
            self.add(n.path, "field", f"weight is '{w}'", "use a whole number from 0 to 3")
        self.ref(n, m.get("theme"), {"theme"}, "theme")
        for tag in m.get("tags") or []:
            if str(tag).startswith("role/") and str(tag)[5:] not in QUESTION_ROLES:
                self.add(n.path, "field", f"tag '{tag}' names no known role",
                         f"use one of {sorted('role/' + r for r in QUESTION_ROLES)}")
        for item in m.get("depends_on") or []:
            if not isinstance(item, dict) or not item.get("id") or not str(item.get("reason", "")).strip():
                self.add(n.path, "field", f"depends_on entry {item!r} needs an id and a reason", "write - {id: <question>, reason: <one line>}")
                continue
            if item["id"] == n.id:
                self.add(n.path, "cycle", "the question depends on itself", "remove that depends_on entry")
            self.ref(n, item["id"], {"question"}, "depends_on")
        for item in m.get("asked_by") or []:
            src = item.get("source") if isinstance(item, dict) else None
            if not src:
                self.add(n.path, "field", f"asked_by entry {item!r} needs a source", "write - {source: <source id>, at: <seconds>}")
                continue
            self.ref(n, src, {"video", "note"}, "asked_by")
        terms = m.get("search_terms")
        if terms is not None and (not isinstance(terms, list) or not terms
                                  or not all(isinstance(t, str) and t.strip() for t in terms)):
            self.add(n.path, "field", f"search_terms is {terms!r}", "write a list of short phrases, e.g. [llm evals, eval design]")
        if terms and not n.public:
            self.add(n.path, "private-search", "a private question has search_terms", "remove them: private questions are never searched on outside sites")

    def research(self, qid: str, data: dict[str, Any]) -> None:
        path = f"research/{qid}.yaml"
        q = self.v.notes.get(qid)
        if q is None or q.kind != "question":
            self.add(path, "unknown-id", f"no question has id '{qid}'", "rename the file to <question id>.yaml, or delete it")
            return
        if not q.public or q.in_private_dir:
            self.add(path, "private-search", f"'{qid}' is a private question, so it must never be searched or stored here",
                     "delete this file")
            return
        for message, fix in discussion.problems(qid, data):
            self.add(path, "research", message, fix)
        self.public_text(path, self.v.research_text.get(qid, ""))

    def claim(self, n: Note) -> None:
        m = n.meta
        if _need(m, "statement"):
            self.add(n.path, "field", "statement is missing", "write the claim as a paraphrase in our words")
        src = self.ref(n, m.get("source"), {"video", "note"}, "source")
        if _need(m, "source"):
            self.add(n.path, "field", "source is missing", "set source: <video or note id>")
        speaker = m.get("speaker")
        if speaker and speaker != UNATTRIBUTED:
            self.ref(n, speaker, {"speaker"}, "speaker")
        elif not speaker:
            self.add(n.path, "field", "speaker is missing", f"set speaker: <speaker id> or {UNATTRIBUTED}")

        pairs = claim_answers(m)
        if not pairs:
            self.add(n.path, "orphan-claim", "the claim answers no question", "add answers: [{question: <id>, stance: agrees|disagrees|nuance}]")
        for qid, stance in pairs:
            self.ref(n, qid, {"question"}, "answers")
            if stance not in STANCES:
                self.add(n.path, "field", f"stance '{stance}' for {qid}", f"use one of {list(STANCES)}")

        if m.get("new") is True:
            if m.get("same_as"):
                self.add(n.path, "field", "a claim cannot be both new and same_as another", "drop one of new / same_as")
        elif m.get("same_as"):
            self.ref(n, m.get("same_as"), {"claim"}, "same_as")
        else:
            self.add(n.path, "field", "the claim says neither new: true nor same_as", "set new: true, or same_as: <claim id>")

        if src is not None and src.kind == "video":
            self.video_claim(n, src)
        elif src is not None and src.kind == "note":
            hp = m.get("heading_path")
            if not hp or (isinstance(hp, list) and not all(str(h).strip() for h in hp)):
                self.add(n.path, "position", "a claim from a note needs heading_path", "set heading_path: [<heading>, <subheading>]")

        quotes = [m["quote"]] if m.get("quote") else []
        quotes += BLOCKQUOTE_RE.findall(n.body)
        if len(quotes) > 1:
            self.add(n.path, "quote", f"{len(quotes)} quotes; at most one is allowed", "keep one short quote and paraphrase the rest")
        for qt in quotes:
            words = len(re.sub(r"^>\s?", "", str(qt), flags=re.MULTILINE).split())
            if words > MAX_QUOTE_WORDS:
                self.add(n.path, "quote", f"a quote of {words} words; the limit is {MAX_QUOTE_WORDS}", "shorten it or paraphrase it")

    def video_claim(self, n: Note, src: Note) -> None:
        m = n.meta
        start, end = m.get("start_seconds"), m.get("end_seconds")
        if not isinstance(start, int) or isinstance(start, bool) or start < 0:
            self.add(n.path, "position", f"start_seconds is '{start}'", "set start_seconds to whole seconds into the video")
            return
        if not isinstance(end, int) or isinstance(end, bool) or end < start:
            self.add(n.path, "position", f"end_seconds is '{end}'", "set end_seconds to a whole number not before start_seconds")
        vid = YOUTUBE_ID_RE.match(str(src.meta.get("url", "")))
        if vid:
            want = f"https://www.youtube.com/watch?v={vid.group(1)}&t={start}s"
            if m.get("link") != want:
                self.add(n.path, "link", f"link is '{m.get('link')}'", f"set link: {want}")
        for key in ("verified_at", "passage_hash"):
            if _need(m, key):
                self.add(n.path, "unverified", f"{key} is missing: the timestamp was never checked against the transcript", "run the ingest merge step on the Mac, which checks it and writes both")

    def video(self, n: Note) -> None:
        m = n.meta
        for key in ("title", "channel"):
            if _need(m, key):
                self.add(n.path, "field", f"{key} is missing", f"set {key}")
        if not YOUTUBE_ID_RE.match(str(m.get("url", ""))):
            self.add(n.path, "field", f"url is '{m.get('url')}'", "use https://www.youtube.com/watch?v=<11-character id>")
        if not isinstance(as_date(m.get("published")), date):
            self.add(n.path, "field", "published is missing or not a date", "set published: YYYY-MM-DD")
        for sp in m.get("speakers") or []:
            self.ref(n, sp, {"speaker"}, "speakers")
        for span in m.get("speaker_spans") or []:
            self.ref(n, span.get("speaker") if isinstance(span, dict) else span, {"speaker"}, "speaker_spans")

    def concept(self, n: Note) -> None:
        for rule, message, fix in concepts.note_problems(n.meta):
            self.add(n.path, rule, message, fix)
        for key in ("broader", "related"):
            for target in concepts.ids(n.meta, key):
                if target == n.id:
                    self.add(n.path, "cycle", f"{key} names the concept itself", f"remove {n.id} from {key}")
                    continue
                self.ref(n, target, {"concept"}, key)

    def concept_overrides(self, n: Note) -> None:
        for rule, message, fix in concepts.override_problems(n):
            self.add(n.path, rule, message, fix)
        add, skip = concepts.overrides(n.meta)
        for entry in add:
            if isinstance(entry, dict) and entry.get("id"):
                self.ref(n, entry["id"], {"concept"}, "concepts_add")
        for cid in skip:
            self.ref(n, cid, {"concept"}, "concepts_skip")

    def simple(self, n: Note, key: str) -> None:
        if _need(n.meta, key):
            self.add(n.path, "field", f"{key} is missing", f"set {key}")

    # --- whole-vault rules ------------------------------------------------------------------

    def id_matches(self, n: Note) -> None:
        if "id" in n.meta and str(n.meta["id"]) != n.id:
            self.add(n.path, "id", f"id '{n.meta['id']}' does not match the file name", f"set id: {n.id}, or rename the file")

    def wikilinks(self, path: str, text: str, public: bool) -> None:
        for target in sorted(set(WIKILINK_RE.findall(text))):
            target = target.strip()
            other = self.v.notes.get(target)
            if other is None:
                if target.removesuffix(".md") not in {p.removesuffix(".md") for p in self.v.pages}:
                    self.add(path, "unknown-id", f"link [[{target}]] points at no note", f"create {target}.md or correct the link")
            elif public and not other.public:
                self.add(path, "public-to-private", f"link [[{target}]] points at a private note", "remove the link, or promote the private note first")

    def public_text(self, path: str, text: str) -> None:
        for no, line in enumerate(text.splitlines(), 1):
            if HOME_RE.search(line):
                self.add(f"{path}:{no}", "private-text", "a home folder path", "remove it")
            if bad_emails(line):
                self.add(f"{path}:{no}", "private-text", "an email address", "remove it")
            if NOTEPLAN_PATH_RE.search(line):
                self.add(f"{path}:{no}", "private-text", "a NotePlan file path", "refer to the note by its catalog id instead")
        prose = FENCE_RE.sub("", text)
        hits = sum(1 for line in prose.splitlines() if TRANSCRIPT_LINE_RE.match(line))
        if hits > MAX_TRANSCRIPT_LINES:
            self.add(path, "raw-transcript", f"{hits} lines look like a pasted transcript", "keep transcripts in the cache outside git; paraphrase claims instead")

    def cycles(self) -> bool:
        edges = {q.id: graph.depends_on(q.meta) for q in self.v.of_kind("question")}
        cycle = graph.find_cycle(edges)
        if cycle:
            path = self.v.notes[cycle[0]].path
            self.add(path, "cycle", "questions depend on each other in a loop: " + " -> ".join(cycle), "remove one depends_on link in that loop")
        return cycle is not None

    def run(self) -> Report:
        for rel, why in self.v.unread:
            fix = ("fix the YAML, or re-run the research merge step" if rel.startswith("research/")
                   else "fix the file so it starts with a YAML frontmatter block")
            self.add(rel, "unreadable", why, fix)
        for nid, first, second in self.v.duplicates:
            self.add(second, "duplicate-id", f"id '{nid}' is also used by {first}", "rename one of the files")
        per_kind = {
            "question": self.question,
            "claim": self.claim,
            "video": self.video,
            "note": lambda n: self.simple(n, "title"),
            "speaker": lambda n: self.simple(n, "name"),
            "theme": lambda n: self.simple(n, "title"),
            "concept": self.concept,
        }
        for n in self.v.notes.values():
            self.visibility(n)
            self.id_matches(n)
            per_kind[n.kind](n)
            self.concept_overrides(n)
            self.wikilinks(n.path, n.body, n.public)
            if n.public:
                self.public_text(n.path, n.text)
        for rel, text in self.v.pages.items():
            self.wikilinks(rel, text, True)
            self.public_text(rel, text)
        for qid, data in self.v.research.items():
            self.research(qid, data)
        for message, fix in suggestions.file_problems(self.v):
            self.add(suggestions.FILE, "suggestion", message, fix)
        if self.v.suggestions_text:
            self.public_text(suggestions.FILE, self.v.suggestions_text)
        for path, rule, message, fix in concepts.vault_problems(self.v.of_kind("concept"), self.v.of_kind("speaker")):
            self.add(path, rule, message, fix)

        skipped = []
        if self.cycles():
            skipped.append(("generated-current", "a dependency loop must be fixed first"))
        else:
            for rel in generate.stale(self.v):
                self.add(rel, "generated-stale", "the generated section is out of date", "run make vault-build and commit the result")
        if self.v.of_kind("claim") and any(
            self.v.notes.get(str(c.meta.get("source")), None) is not None and self.v.notes[str(c.meta["source"])].kind == "video"
            for c in self.v.of_kind("claim")
        ):
            skipped.append(("transcript-timestamps", "needs the cached transcripts outside git; only the verified_at marker was checked"))
        return Report(problems=self.problems, skipped=skipped, notes=len(self.v.notes))


def check_vault(vault: Vault) -> Report:
    return _Checker(vault).run()
