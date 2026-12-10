# The question catalog

The catalog is a set of markdown notes in `vault/`, indexed by the **key questions** the AI
field is asking. A source (a YouTube video, or a NotePlan note cleared for sharing) is broken
into **claims**. Each claim is attached to the questions it answers because of what is said, not
because of the source's title. Questions are grouped into **themes**, ranked, and linked by
"answer this one first" dependencies.

The vault opens in Obsidian. The frontmatter of each note is the data; the body is for a reader.
The plan behind it is [`plans/question-catalog.md`](plans/question-catalog.md).

## Commands

| Command | What it does |
|---|---|
| `make vault-check` | Checks every rule below. Exit 0 = clean, 1 = problems (each with the file and the fix), 2 = no vault folder. |
| `make vault-build` | Rewrites the generated sections (answers, rank, reading order, index). Refuses while questions depend on each other in a loop. |
| `make research-fetch Q=<id>` / `ALL=1` | Searches Hacker News, arXiv, YouTube and Reddit for a public question's `search_terms`; writes a batch of candidate links to the cache. See `/research-questions`. |
| `make research-merge Q=<id>` / `ALL=1` | After the judge agent has labelled the batch, writes `vault/research/<id>.yaml`. |
| `make organize-prepare` / `organize-merge` | Suggest how to organise the questions; each suggestion lands in `vault/suggestions.yaml` as open. See `/organize-questions`. |
| `make organize-accept S=<id>` / `organize-decline S=<id>` | Apply one suggestion after Omar's yes (tried on a copy of the vault first), or record his no. |
| `make cards` (`ONLY="<ids>"`) | Draws one card per public claim at 1080×1350, 1200×1200 and 1600×900 into `build/cards/` (not committed), with alt text; `make site-build` then adds a Cards page. Stops on private text or text that does not fit. See `/make-cards`. |
| `make catalog-export` | Writes `build/catalog/export.json` (not committed) for the social presence hub: public questions by rank, the claims that answer them with their links, and each claim's card pictures. Refuses while `vault-check` finds a problem or the file would hold private text. Shape: "Export file" below. |
| `make public-check` | The whole-repo check for home paths, personal emails and notebook outputs. Runs before `vault-check` in the commit hook and CI. |

Both vault commands are `python -m knowledge_agents.catalog check|build --vault vault` and need
only Python 3.11 and `pyyaml`. They log one line each to stderr, for example
`ev=vault_check notes=16 problems=0 skipped=0`.

The commit hook (`make install-hooks`) runs `vault-check` when a commit touches `vault/` or
`src/knowledge_agents/catalog/`. It reads the vault as it is on disk. CI runs it on every PR.

## Folders

| Folder | Kind | One note per |
|---|---|---|
| `vault/questions/` | question | key question |
| `vault/themes/` | theme | group of questions |
| `vault/claims/` | claim | piece of knowledge from one source |
| `vault/sources/videos/` | video | YouTube video |
| `vault/sources/notes/` | note | NotePlan note cleared for sharing |
| `vault/speakers/` | speaker | person speaking in a source |
| `vault/concepts/` | concept | key name or idea (a model, a method, a benchmark...) for the glossary |
| `vault/research/` | research file (`<question id>.yaml`) | public question searched on the web |
| `vault/private/` | any | not yet cleared; same layout; git-ignored and never published |

A NotePlan note is read only from a folder on `config/noteplan_sources.yaml` (empty until Omar
adds one). Its source note and claims land in `vault/private/sources/notes/` and
`vault/private/claims/`; a note claim carries `heading_path` instead of times and `speaker:
unattributed`. They move to the public folders only through `make vault-promote NOTE=<id> GO=1`,
after Omar has read what the preview prints. See `.claude/skills/ingest-source/SKILL.md`.

`index.md`, `README.md` and `review.md` at the vault root are pages, not notes. A note's id is
its file name without `.md`, and the `id` field must match it.

## Note formats

Every note has `visibility: public` or `visibility: private`, and it must match the folder:
private notes live under `private/`, public ones outside it.

### Question

```yaml
id: q-benchmarks-trusted
question: Can public benchmark scores be trusted?   # a sentence ending in "?"
theme: t-evals                                      # a theme id
status: open          # open | partly-answered | contested | settled
state: proposed       # proposed (a draft) | accepted (Omar has OK'd it)
weight: 0             # Omar's own 0-3; adds 2 points per step to the rank
depends_on:           # questions to answer first, each with a one-line reason
  - {id: q-what-counts-as-eval, reason: you judge a benchmark against what a good eval is}
asked_by: []          # where it was raised: - {source: <video or note id>, at: <seconds>}
search_terms: [llm evals, benchmark contamination]  # optional; 2-4 phrases people type; public questions only
visibility: public
```

### Research file (`vault/research/<question id>.yaml`)

Written by `make research-merge`, never by hand. Only public questions may have one.

```yaml
question: q-what-counts-as-eval
researched_at: 2026-11-28
search_terms: [llm evals, llm evaluation]
sites:
  hackernews: {status: ok, searched: 2, found: 1432}   # found: the site's total matches, a rough size
  reddit: {status: couldnt_check, reason: HTTP 403 from reddit}   # never stored as 0
links:   # only links the judge kept; titles at most 140 characters
  - {site: hackernews, url: https://news.ycombinator.com/item?id=1, title: ..., where: Hacker News,
     date: 2026-03-02, role: asks, engagement: 120}   # role: asks | discusses | answers
runs:    # earlier runs, oldest first; each merge on a later day adds the run it replaces
  - {researched_at: 2026-10-01, search_terms: [llm evals, llm evaluation], found: {hackernews: 1210}, links: 14}
```

A question page says whether talk is **rising, falling or steady** ("Over time") only when an
earlier run used the same search terms. It compares the sites' own match counts (`found`), not
the kept links, which are capped per term. A change under 10% either way reads as steady.

### Suggestions file (`vault/suggestions.yaml`)

Written by `organize.py merge`, `accept` and `decline`, never by hand. It is public, so it holds
only public ids and text written from public sources.

```yaml
suggestions:
  - id: s-001
    kind: depends-on        # new-question | depends-on | theme | merge | split
    decision: open          # open | accepted | declined; a declined row stays, so it is never suggested again
    suggested_at: 2026-11-29
    question: q-benchmarks-trusted
    on: q-what-counts-as-eval
    reason: you judge a benchmark against what a good eval is
  # new-question rows carry text, id_new, theme, why, blurb, search_terms, asked_by, depends_on;
  # theme rows question, theme, reason; merge rows questions, into, reason; split rows question, into, reason
```

### Claim

```yaml
id: v-panel-01
statement: Benchmarks stop telling models apart once most score above 90%.  # a paraphrase
source: v-panel                 # a video or note id
speaker: sp-ada                 # a speaker id, or "unattributed" when the transcript is not clear
answers:
  - {question: q-benchmarks-trusted, stance: disagrees}   # agrees | disagrees | nuance
new: true                       # or same_as: <claim id> when it repeats one already there
# from a video:
start_seconds: 754
end_seconds: 812
link: https://www.youtube.com/watch?v=<id>&t=754s   # must match the video url and start
verified_at: 2026-11-28         # written by the ingest merge step after checking the transcript
passage_hash: <hash>            # same
# from a note, instead of the four above:
heading_path: [Evals, Benchmarks]
quote: optional, one only, at most 14 words
visibility: public
```

### Concept (`vault/concepts/c-<slug>.md`)

A glossary entry, shaped after SKOS (the W3C standard for glossaries and vocabularies). The design
and the reasons behind it are in `docs/research/concepts-design.md`.

```yaml
id: c-swe-bench
name: SWE-bench                # the name shown; one per concept
type: benchmark                # model | org | product | method | task | benchmark | metric | hardware | policy | term
aliases: [SWE bench]           # other names, shown on its page and matched in text
hidden_aliases: [SWEbench]     # misspellings: matched, never shown
match_case: exact              # exact (default) | any; short or all-capitals names must stay exact
ambiguous: []                  # names it shares with another concept; never marked without an override
definition: A test of whether a model can fix real bugs taken from open-source projects.
broader: []                    # parent concepts; no loops
related: [c-coding-agent]      # sideways links; not one already above or below it through broader
wikidata: null                 # a Q-number such as Q42, or null
url: null
state: proposed                # proposed | accepted; only accepted concepts go on the site
visibility: public
```

**How a concept is found in notes.** `make vault-build` looks for every name of every public
concept (`name`, `aliases`, `hidden_aliases`, but not names under `ambiguous`) in the text of each
public question, claim, theme, video, note and speaker: the `question`, `statement`, `title` and
`definition` fields and the body. It skips the generated section, code, headings, tables, links
and `[[links]]`. A name matches as whole words only: `-`, `.` and `@` count as part of a name,
so `GPT-4` does not match inside `GPT-4o`, and a space in a name also matches a line break. When
two names overlap, the longer one wins. Questions are written in plain words, so a concept is
usually found through a plain-word `hidden_aliases` entry ("thinks longer" for test-time compute).

The build prints each concept that no public note names, and logs `ev=concept_hits` with the
count for each one. A concept with no hits needs the words notes really use, or dropping.

**Fixing a wrong or missing match by hand**, in the note's frontmatter:

```yaml
concepts_add:                  # mark a concept the matcher missed
  - {id: c-rag, text: search-then-answer}   # text must appear in the note's text
concepts_skip: [c-context-window]          # never mark this concept on this note
```

### Video, note, speaker, theme

| Kind | Required fields |
|---|---|
| video | `title`, `channel`, `url` (`https://www.youtube.com/watch?v=<11 characters>`), `published` (YYYY-MM-DD); optional `speakers: [ids]` and `speaker_spans: [{start_seconds, end_seconds, speaker}]`, written by `name_speakers.py --merge`. The spans are the saved decision; each claim's `speaker` is worked out from them (the one speaker holding at least 75% of the claim's time, else `unattributed`) |
| note | `title` |
| speaker | `name` |
| theme | `title` |

## Generated sections

Text between these two markers is written by `make vault-build` and overwritten each time:

```
<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
<!-- catalog:generated:end -->
```

- **Question:** "At a glance" (rank and why, who answers it here, how much it comes up on the
  web, where, and which sites couldn't be checked), its answers grouped as agrees / disagrees /
  adds nuance, the questions that depend on it, and "Where it's discussed on the web" (the kept
  links grouped as asked / discussed / answered, most engagement first). On the site, "At a
  glance" is moved to the top of the page.
- **Theme:** its questions in reading order (dependencies first, then by rank) and a mermaid
  diagram of how they depend on each other.
- **`index.md`:** the top 25 questions by rank.
- **Question and claim, "Concepts" line:** the accepted concepts the note names, each linked to
  its page, above "Answers" on a question. Left out when there are none.
- **Concept:** "Mentioned in" (the public notes that name it, questions first, with the words
  that named it) and "Narrower" (concepts that list it under `broader`). A proposed concept lists
  the notes it *would* mark, so it can be judged before it is accepted.
- **`glossary.md`:** accepted concepts grouped by type, with their other names, definition and
  how many notes mention them.
- **`review.md`:** the open suggestions for the questions, one line each with its id, then
  proposed concepts grouped by type, with how many notes each would mark. This page stays in the
  vault and is never copied to the site.
- **`/decide` on the local site** (`catalog/review_page.py`, added by `make site-build`, never by
  `make site-publish`): one card per open suggestion and per proposed question or concept, each
  saying what a yes and a no would do, with Yes and No buttons. A button leaves a page comment
  ("Yes to s-006: …", plus any note); the watcher hands it to Claude, who replies on the card.
  For a suggestion (`s-…`) Claude runs `make organize-accept` or `organize-decline`; for a
  proposed question or term (`q-…`, `c-…`) Claude sets `state: accepted`, or deletes the note
  (git keeps it). The page itself changes nothing. Open it at http://127.0.0.1:7140/decide after `make site-serve`.

Everything generated is built from **public notes only**, so a private note never shows up in
a public page. A concept marks notes and joins the glossary only once it is `state: accepted`
and public; a private concept never marks a public note, even through `concepts_add`.

## Rank

Computed in `catalog/rank.py`, never hand-edited, and always shown with its reasons:

| Part | Points |
|---|---|
| each separate named speaker who answers it (not "unattributed") | 2 |
| each question that depends on it | 1.5 |
| how contested: the smaller of (agreeing answers, disagreeing answers) | 2 each |
| at least one answer from a source published within 90 days of the newest source in the vault | 1 (once) |
| Omar's `weight` | 2 per step |
| relevant web links in its research file | log2(1 + links), at most 4 |
| a relevant web link dated within 365 days before `researched_at` | 1 (once) |

The web parts are measured from the research date, not today, so rebuilding never moves a rank
by itself; only a new research run does.

Ties break by id, so the order is stable.

## Rules `vault-check` enforces

| Rule | Fails when |
|---|---|
| `unreadable` | a file has no readable YAML frontmatter |
| `duplicate-id` | two files share a name |
| `id` | the `id` field differs from the file name |
| `visibility` | visibility is missing or does not match the folder |
| `field` | a required field is missing or has a value outside its list |
| `unknown-id` / `wrong-kind` | a frontmatter id or `[[link]]` points at no note, or at the wrong kind |
| `public-to-private` | a public note points at a private one |
| `cycle` | questions depend on each other in a loop, or concepts are broader than each other in a loop |
| `label-clash` | one name is in two fields of a concept, or names two concepts or a concept and a speaker, unless one lists it under `ambiguous` |
| `concept-stopword` | a concept name is an everyday word of the field (`agent`, `model`, `eval`...) |
| `concept-short-name` | a name of 3 letters or fewer, or mostly capitals, has `match_case: any` |
| `concept-related` | `related` names a concept already above or below it through `broader` |
| `wikidata` | `wikidata` is not a Q-number |
| `concept-text` | a `concepts_add` entry's `text` is not in the note's text (a wrong shape of `concepts_add` or `concepts_skip` is a `field` problem) |
| `orphan-claim` | a claim answers no question |
| `position` | a video claim has no `start_seconds`/`end_seconds`, or a note claim has no `heading_path` |
| `link` | a video claim's link is not the video url at its start second |
| `unverified` | a video claim has no `verified_at` and `passage_hash` |
| `quote` | more than one quote, or a quote over 14 words |
| `private-text` | a public note holds a home folder path, an email address or a NotePlan file path |
| `raw-transcript` | more than 4 lines look like pasted transcript (timestamps, caption timings, `>>` speaker marks), outside code blocks |
| `generated-stale` | a generated section is not what `make vault-build` would write |
| `research` | a research file's question, date, sites or links are malformed (unknown site, http link, bad role, a link from a site marked couldn't check, a couldn't-check site with no reason) |
| `private-search` | a private question has `search_terms` or a research file |
| `suggestion` | a row in `suggestions.yaml` has a bad or repeated id, repeats another row, or (while open) names an id that is not a public question or theme, or lacks a reason |

**Rules it cannot run, it says so.** Whether a claim's timestamp really matches the transcript
needs the cached transcript, which is outside git. The ingest merge step checks that on the Mac
and writes `verified_at` and `passage_hash`; `vault-check` only checks they are present, and
lists `transcript-timestamps` as skipped whenever a video claim exists. While there is a
dependency loop it also skips `generated-current`, because the reading order cannot be built.

## Export file

`make catalog-export` writes `build/catalog/export.json`. It is worked out from the vault each
time and never committed; the social presence hub reads it and keeps nothing it can work out
again. It is built from public notes only (nothing under `vault/private/`), and the whole file goes
through the same private-text scan as the cards and the site before it is written. When the scan
finds anything, nothing is written.

```json
{
  "format": 1,
  "themes": [{"id": "t-agents", "title": "Agents in practice"}],
  "questions": [{
    "id": "q-...", "question": "...", "theme": "t-...",
    "status": "open", "state": "proposed",
    "rank": {"score": 15.0, "reasons": ["2 separate speakers answer it", "..."]},
    "depends_on": [{"id": "q-...", "reason": "..."}],
    "dependents": ["q-..."],
    "answers": {"agrees": ["<claim id>"], "disagrees": [], "nuance": []}
  }],
  "claims": [{
    "id": "v-<video id>-01", "statement": "... (a paraphrase)",
    "answers": [{"question": "q-...", "stance": "disagrees"}],
    "speaker": {"id": "sp-...", "name": "..."},
    "source": {"id": "v-...", "kind": "video", "title": "...", "channel": "...", "url": "https://www.youtube.com/watch?v=..."},
    "start_seconds": 15, "end_seconds": 55,
    "link": "https://www.youtube.com/watch?v=...&t=15s",
    "same_as": null,
    "cards": {"1080x1350": "build/cards/<claim id>/1080x1350.png", "1200x1200": "...", "1600x900": "..."},
    "card_alt": "Card. Question: ... (the alt text to post with the picture)"
  }],
  "concepts": [{
    "id": "c-rag", "name": "retrieval-augmented generation", "type": "method",
    "definition": "...",
    "names": ["retrieval-augmented generation", "RAG", "search-then-answer"],
    "broader": ["c-..."],
    "questions": ["q-..."], "claims": ["<claim id>"]
  }]
}
```

- **`format`** goes up when a field is renamed or removed. A reader should refuse a format it
  does not know rather than guess. Adding a field does not change it.
- **Questions** are in rank order, highest first, ties by id, the same order as `index.md`.
  `answers` lists only stances that have a claim.
- **A claim** is listed when it answers at least one public question; its `answers` name only
  those. `speaker`, `source` and `same_as` are `null` when the note they point at is missing or
  private, so a private name never travels.
- **`cards`** are paths from the repo root, from `build/cards/manifest.json`, and `card_alt` is the
  card's alt text from the same file. They are `{}` and `""` when
  `make cards` has not run, and the command says so; run `make cards` first to include them.
- **`concepts`** is the glossary: accepted, public terms only. `names` holds every name the
  term goes by, the matched-only ones too, because search matches on them; `questions` and
  `claims` are the public notes its names are found in. The agent's search uses it so that a
  question asked by another name (RAG, SLM, a synonym) still finds the right questions.
- It logs `ev=catalog_export out=... questions=N claims=N claims_with_cards=N format=1`, or
  `ev=catalog_export result=refused why=vault_check|private_text`.

## Code

`src/knowledge_agents/catalog/`: `vault.py` (reads notes and research files), `graph.py` (dependencies, loops,
reading order), `rank.py`, `concepts.py` (concept types, everyday words, concept rules, finding concepts in note text), `discussion.py` (research file shape and rules), `dates.py`, `derive.py` (answers and edges from public notes), `generate.py`
(generated sections), `check.py` (the rules), `patterns.py` (private-text patterns shared with
`scripts/public_check.py`), `suggestions.py` (the suggestions file: rules, merge, applying one),
`trial.py` (try a change on a copy of the vault first), `cards.py` (what each claim card says,
its HTML and the site's Cards page), `leaks.py` (the private-text scan the cards, the site and
the export share), `export.py` (the file for the social hub), `__main__.py` (the three commands). Tests: `tst/unit/catalog/`, made-up
data only.
