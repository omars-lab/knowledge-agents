# Concept tagging: recommended design (researcher A)

**The goal.** Key names and ideas in the catalog are marked where they appear, the way spaCy
marks named entities. That covers models, labs, methods, benchmarks, metrics and the like. Each
mark links to a glossary entry in our own vault and shows its type with a colour and a label.
There is a glossary page and a page per type. The raw evidence is in
[`concepts-A-findings.md`](concepts-A-findings.md), and the numbers in brackets below (like [2.2])
point at its rows.

**Where this applies.** The vault, `docs/CATALOG.md`, `src/knowledge_agents/catalog/` and the
`publish-hub` skill live on the catalog branch, not on `main` where this doc is committed. The
paths below are the ones on that branch.

## The answer in short

1. **One new kind of note: a concept,** at `vault/concepts/c-<slug>.md`. Its fields borrow from SKOS
   [1.4] and schema.org's DefinedTerm [1.5]. It has one label, its aliases, a one-line definition,
   a type from a fixed list, broader and related concepts, and an optional Wikidata id.
2. **The text stays clean.** No markup goes into a question's or claim's own words, because those
   words are frontmatter strings. They also feed page titles, the Answers lists, the leak scan and
   later the cards and the export [3.12]. Marks are added when a page is built, never stored in
   the sentence.
3. **Which concepts a note mentions is computed, not typed in.** `make vault-build` matches the
   glossary's labels and aliases against each note's text, by exact word and exact case. It writes
   the result as a generated "Concepts" line of real `[[links]]`. A note can add a match the
   matcher cannot make safely (`concepts_add`) or drop a wrong one (`concepts_skip`). The checker
   fails if any of that is stale or points at nothing.
4. **The model proposes new concepts; a person accepts them.** The ingest "read" step already looks
   at every passage. It now also returns new concept candidates from the fixed type list, each
   with the exact words it saw. The merge script throws out any candidate whose words are not in
   the text [2.8]. The rest arrive as `state: proposed`, for review like proposed questions.
5. **Display is Python first, a Quartz plugin later.** `site.py` turns the first mention of each
   concept on a page into a wikilink, plus one generated stylesheet that colours and labels links
   by concept type. Quartz then gives hover cards, backlinks, the graph and tag pages for free
   [3.7, 3.8, 3.10]. A Quartz plugin (a component listing "concepts on this page") comes only
   once that proves useful.

## 1. The tagging model

### Why not just use spaCy's labels

spaCy's labels are OntoNotes 5 [1.1]. They have no slot for a method, a benchmark or a metric,
and they lump models, tools and food together as PRODUCT. SciERC [1.3] has Method, Metric, Task
and Material, but no labs or named models. No standard AI label set exists for spans; everyone who
does this writes a custom list. So we use our own short list and keep a mapping to OntoNotes and
SciERC, so the types can be explained and exported.

### The type list to start with

| `type` | What it covers | Examples | Closest OntoNotes / SciERC |
|---|---|---|---|
| `model` | a named model or model family | GPT-4, Llama 3, Claude Opus | PRODUCT / Method |
| `org` | a lab, company or institute | OpenAI, DeepMind, Epoch AI | ORG |
| `product` | an app, tool or service built on models | ChatGPT, Claude Code, Cursor | PRODUCT |
| `method` | a technique or way of building or using models | RLHF, chain of thought, RAG, mixture of experts | Method |
| `benchmark` | a named test set or eval | SWE-bench, MMLU, ARC-AGI | Material (dataset) |
| `metric` | a measure | pass@k, Elo, tokens per second, cost per million tokens | Metric |
| `term` | a general idea of the field | agent, context window, hallucination, scaling law | Other-ScientificTerm |
| `hardware` | chips and systems | H100, TPU | PRODUCT |
| `policy` | a law, rule or standard | EU AI Act | LAW |

**People are not a concept type.** People already have speaker notes. A person named in text
links to their `speakers/sp-<slug>.md` note, which gains the same `aliases` field. One home for
each person; no second "person" entry that could drift from the speaker note.

**Left out on purpose:** dates, amounts and numbers (OntoNotes DATE, MONEY, CARDINAL and so on).
They are not glossary entries. Places are left out too.

New types are added to the list in `catalog/` (one place), with a colour, and the checker rejects
any other value.

### The concept note

```yaml
---
id: c-swe-bench
label: SWE-bench                 # the one name shown (SKOS prefLabel; schema.org name)
type: benchmark                  # from the type list above
aliases: [SWE bench]             # other names (SKOS altLabel). Also Obsidian's aliases, so
                                 # links by these names work there
hidden_aliases: []               # matched but never shown, e.g. a common misspelling (SKOS hiddenLabel)
match_case: exact                # exact (default) | any. "any" only for lowercase ideas like
                                 # "chain of thought"
ambiguous: []                    # aliases never matched automatically, because they mean
                                 # other things too (see risks)
definition: A test of whether a model can fix real bugs taken from open-source GitHub projects.
broader: [c-coding-benchmarks]   # direct parent only (SKOS broader)
related: [c-pass-at-k]           # SKOS related
wikidata: null                   # a QID like Q116709136 picked by a person, or null
url: null                        # the official page, if there is one
state: proposed                  # proposed | accepted, as for questions
visibility: public
---

# SWE-bench

<one or two paragraphs in our own words, optional>

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## Mentioned in
- grouped by question: the claims that mention it, then the questions that mention it
## Narrower
- concepts whose `broader` is this one
<!-- catalog:generated:end -->
```

Rules from SKOS that the checker enforces: one `label`; a string appears only once across `label`,
`aliases` and `hidden_aliases` of one concept [1.4]; `broader` and `related` never point at
the same concept; and `broader` has no loops (reuse the question cycle check in `graph.py`).

Exporting it later as JSON-LD `DefinedTerm`/`DefinedTermSet` [1.5] or SKOS is a direct mapping:
`label` to name or prefLabel, `aliases` to alternateName or altLabel, `definition` to
description or definition, `wikidata` to sameAs or exactMatch. We do not need RDF in the vault.

### How a question or claim refers to concepts

| Option | What it looks like | Verdict |
|---|---|---|
| Inline span markup in the text, e.g. `[[c-swe-bench\|SWE-bench]]` inside `statement:` | links in the YAML string | **No.** It pollutes the title, the Answers list, the cards and the leak scan. Obsidian does not render links inside a property's text. |
| Offsets, Web Annotation style (`start`/`end`) | a list of character positions | **No.** It breaks the moment a statement is reworded [1.6]. |
| A hand-kept `concepts: [ids]` list in frontmatter | an id list | Workable, but it drifts from the text. Nothing makes the list match what the sentence says. |
| **Computed list plus small overrides (chosen)** | the matcher finds the mentions; the note holds only `concepts_add` / `concepts_skip` for the hard cases | The text stays the single truth, and the checker can recompute the list and fail when it is stale. |

The overrides, on a question or claim, only when needed:

```yaml
concepts_add:                    # mentions the matcher may not make on its own
  - {id: c-o1, text: o1}         # "text" is the exact words in the note (a TextQuoteSelector's
                                 # "exact" [1.6]); the checker fails if those words are not there
concepts_skip: [c-gemini]        # a match that is wrong here
```

`make vault-build` then writes, in the note's generated section:

```
**Concepts:** [[c-swe-bench|SWE-bench]] (benchmark) · [[c-openai|OpenAI]] (org)
```

These are real links, so in Obsidian the concept note's backlinks list every claim and question
that mentions it, and the graph shows them. `derive.py` exposes the same list as data for the
export, the search index payload and the cards.

### New checker rules

| Rule | Fails when |
|---|---|
| `field` (extended) | a concept has no `label`, `type`, `definition`, or a `type` outside the list |
| `label-clash` | the same string is a label or alias of two concepts (or of a concept and a speaker) and is not in either one's `ambiguous` list |
| `unknown-id` / `wrong-kind` (extended) | `concepts_add`, `concepts_skip`, `broader` or `related` points at no note, or at something other than a concept (or speaker, for `concepts_add`) |
| `public-to-private` (unchanged, now covers concepts) | a public note mentions or adds a private concept |
| `concept-text` | a `concepts_add` entry's `text` is not in the note's text |
| `cycle` (extended) | `broader` links loop |
| `generated-stale` (unchanged) | the Concepts line or a concept's "Mentioned in" is not what `vault-build` would write |

All of these fail loudly, naming the file and the fix, like the existing rules.

## 2. Finding the mentions

What practitioners combine [2.1, 2.2, 2.9]: a gazetteer (the glossary's names) matches the known
concepts exactly; a model finds what the list does not know yet; a person accepts new entries.
Our pipeline already has the model reading every passage, so we do not need a separate NER model.

1. **Match (script, every build).** A small pure-Python matcher in `catalog/concepts.py`. It is
   built from every accepted concept's label and aliases, longest first. It matches whole words
   only, and treats `-`, `.` and `@` as part of a name, so "GPT-4" and "pass@k" stay whole
   [2.3]. Case must match exactly unless the concept says `match_case: any`. It skips `ambiguous`
   aliases, and never matches inside links, code, headings or the generated sections. It is the
   same idea as spaCy's EntityRuler with pattern ids [2.2], without adding spaCy as a dependency.
   If we later want token patterns, the EntityRuler is the drop-in.
2. **Read (model, during ingest).** The batch file for each passage gets two new parts: the
   concepts the matcher found in it, including ambiguous ones flagged, and the fixed type list
   with one-line definitions and a few examples, both positive and negative, as spacy-llm does
   [2.6]. The model returns:
   - for each ambiguous match, which concept it is, or none, which becomes a `concepts_add` or
     `concepts_skip`;
   - new concept candidates: `{text, type, label, definition, reason}`, where `text` is the exact
     words in the passage. The definition is in our own words; no quotes.
   This works the same with Claude or the local Qwen models, because it is one more field in the
   same JSON answer.
3. **Merge (script).** It drops any candidate whose `text` is not in the claim it came from, as
   LangExtract does [2.8], and logs `ev=concept_dropped reason=not_in_text`. It folds a candidate
   into an existing concept when its text equals a label or alias. It also checks a nearest-match
   lookup in a new Qdrant collection `catalog_concepts` (label plus definition embedded with the
   local model). When the match is close, it proposes an alias for the existing concept instead
   of a new note, the same "same as" step claims already use. What is left becomes
   `vault/concepts/c-<slug>.md` with `state: proposed`. If it came from a NotePlan source, it goes
   under `vault/private/concepts/` like everything else from NotePlan.
4. **Review (person).** Proposed concepts are listed on the same review page as proposed questions
   (`vault/review.md`): label, type, definition, and the claims it came from. Accepting sets
   `state: accepted`. Only accepted concepts are matched by step 1, so a wrong proposal never
   spreads.
5. **Link out (optional, by hand).** A small script looks up Wikidata candidates for an accepted
   public concept (`wbsearchentities`) and shows the top few with descriptions. A person picks
   one, because names like "GPT-4" have more than one item [1.7]. It only ever sends public concept
   labels.

**Back-filling the claims already there:** step 1 handles known concepts. For finding the starting
glossary, the cheapest route is one model pass over all public claims with the same prompt as
step 2. A one-off seed from the Papers with Code dump [1.10] or AIO [1.9] is possible for
`method` and `benchmark`, but only for terms that actually occur in our claims.

**GLiNER** [2.4, 2.5] is the fallback if we ever need tagging without an LLM in the loop, for
example a fast local re-scan. Use v2.1, which is Apache-2.0, not v0 or v1, which are
non-commercial. It is not needed for the first version.

## 3. Display

### The look

- **Each concept gets one mark per page, at its first mention.** Wikipedia links once per major
  section [3.3]; our pages are short (one question or one claim), so once per page is our stricter
  version of that rule. It keeps a claim list from turning into a wall of colour. Later mentions stay plain text.
- **A mark** is the linked text with a soft background in its type's colour and a small upper-case
  type label after it, like displaCy [3.1, 3.2]: `SWE-bench BENCHMARK`. The colours are tokens with
  dark-mode values; the label is hidden on narrow screens if it crowds the text.
- **The hover card** is Quartz's popover of the concept page, which starts with the definition
  [3.8].
- **The concept page** shows the label, type, definition, aliases, broader and related links, the
  Wikidata link, and "Mentioned in" grouped by question.
- **The glossary page,** `vault/glossary.md`, is generated: every accepted public concept, grouped
  by type, A to Z, each with its definition. It is linked from `index.md`.
- **Tag pages per type:** `site.py` adds `tags: [concept/<type>]` to each concept in the site copy
  only, so the type is written once in the vault. Quartz's tag page plugin then gives `/tags/concept`
  and `/tags/concept/model` [3.10].

### Quartz: transformer plugin or a rewrite in our build script?

| | Markdown rewrite in `site.py` (chosen first) | A Quartz plugin (transformer + component) |
|---|---|---|
| What it does | turns first mentions into `[[c-id\|text]]` before Quartz runs, and writes one generated `concepts.scss` | a rehype step after link processing (order above 60) adds `data-concept-type` and the mark; a component lists concepts on the page |
| Hover card, backlinks, graph | free: they are ordinary internal links [3.7, 3.8] | the same, if it runs before order 60 or rewrites links itself |
| Language and tests | Python, next to the matcher and checker, unit-tested on made-up notes | TypeScript, its own build, a committed `dist/` [3.6] |
| Risk | low; uses only what Quartz already does | the plugin API moves with Quartz versions; how a local plugin is named in `quartz.config.yaml` is not confirmed [3.6]; `site.py` rewrites the config on each build |
| Gives that the rewrite cannot | — | a "concepts on this page" sidebar; concept data in `contentIndex.json` for search filters |

**The colour by type, with no plugin.** Every internal link carries `data-slug`, the target's full
slug [3.7]. So `site.py` writes a small stylesheet from the glossary:

```scss
a.internal[data-slug^="concepts/"] { background: var(--concept-bg); border-radius: .3em; padding: 0 .25em; }
a.internal[data-slug="concepts/c-swe-bench"] { --concept-bg: var(--c-benchmark); }
a.internal[data-slug="concepts/c-swe-bench"]::after { content: "BENCHMARK"; font-size: .7em; font-weight: 600; margin-left: .3em; }
```

One rule per concept is fine at a few hundred concepts. `site.py` copies it into the Quartz
checkout's `quartz/styles/custom.scss`, the same way it already copies `quartz.config.yaml` in. I
have not confirmed in a real build that the custom stylesheet is picked up and that `data-slug`
carries the `concepts/` folder. That is the first check of step 3 below.

**Where marks go, and where they do not:** in the question's body, the claim's statement as shown
on its page, and the Answers lists. Never in the page title, headings, links or code. Never in a
card's text; a card may list its concepts as chips instead.

**Why the Python rewrite comes first, even though a component approach was asked for.** The marks,
hover cards, backlinks, graph and tag pages all come from Quartz's own link handling once a
mention is a wikilink. So the rewrite gets the whole look working with no TypeScript and no
unconfirmed plugin wiring. The component plan below is the target shape; it reads the links the
rewrite made, so nothing is thrown away when it lands.

### The Quartz component plan (phase 2)

One local plugin, `quartz-concepts`, kept in `.claude/skills/publish-hub/quartz-concepts/`, with
three parts [3.4, 3.5]:

| Part | Kind | What it reads | What it does | Where it sits |
|---|---|---|---|---|
| Concept mark | transformer, `htmlPlugins` (rehype), order **above 60** so it runs after the built-in link step | each `a.internal` whose `data-slug` starts with `concepts/`, and the concept's `type` from that page's frontmatter (via `allFiles` data the plugin collects) | adds `data-concept-type="benchmark"` and a `class="concept"` to the link, plus a small `<span class="concept-label">` after it. This replaces the generated per-concept CSS with one rule per type | inline, no layout slot |
| Concepts on this page | component (Preact) | `fileData.links` (filled by link processing) filtered to `concepts/`, and `allFiles` for each concept's label, type and definition | a short list grouped by type, each with its colour chip and definition on hover | `layout` position `right`, priority 20 (between graph at 10 and the table of contents at 30), shown on `content` pages only |
| Glossary | page type, one virtual page | `allFiles` filtered to `concepts/` with `state: accepted` | the glossary grouped by type, A to Z, replacing the generated `vault/glossary.md` | its own page at `/glossary` |
| Search by concept | `extendContentIndex` | each page's concept ids | adds a `concepts` field to `contentIndex.json`, so search could later filter by concept | none |

The component's `.css` holds the type colours as tokens with dark-mode values. If a script ever
adds links after the page loads, it must fire the `render` event so popovers pick them up [3.5].

**Not yet confirmed for phase 2:**

- how a local plugin's `source:` line is written in `quartz.config.yaml` (the docs show
  `npx quartz plugin add ./path`, which symlinks into `.quartz/plugins/` and pins it in
  `quartz.lock.json`) [3.6];
- that `site.py` copies our `quartz.config.yaml` over the checkout's on every build, so the
  plugin's entry must live in our copy, and the lock file and symlink must survive a rebuild;
- whether the plugin's `dist/` is committed or built on each run.

The first job of phase 2 is a throwaway plugin with an empty rehype step, wired through
`site.py`, to settle those three before any real code.

### In Obsidian

- The generated **Concepts** line gives real links, so backlinks, the graph and hover previews work
  in Obsidian with nothing installed.
- `aliases` on concept notes means typing `[[SWE bench` offers the concept, and "unlinked mentions"
  finds plain mentions [3.13].
- **Optional inline marks:** the Virtual Linker plugin shows title and alias matches as links
  without changing the file [3.14]. Limit it to the `concepts/` folder and turn on
  case-sensitive matching, because its default is case-insensitive (see risks).
- **Optional colour:** a CSS snippet in `vault/.obsidian/snippets/` that colours links whose target
  starts with `c-`. That rests on Obsidian's `data-href` attribute, which I did not check here
  [3.15].

## 4. Risks and how the design handles them

| Risk | Handling |
|---|---|
| **False matches on short or common names** ("o1", "R1", "AI", "Gemini", "Claude", "Llama", "agent") | Case must match by default [4.1]; whole words only; any alias of 3 characters or fewer must be all-caps, or a mix of letters and digits, or else be listed as `ambiguous`; `ambiguous` aliases are never matched automatically, only through the model's `concepts_add` with the exact words; `concepts_skip` fixes a wrong one; only `accepted` concepts are matched; only the first mention is marked. The `label-clash` rule stops one string silently pointing at two concepts [4.2]. |
| **The model invents a mention** | A candidate's exact words must be in the text, or it is dropped and logged [4.3]. |
| **Overlinking** | One mark per concept per page; `term` concepts are accepted sparingly. A test of everyday words that should never match a concept would help, for example a stop list in `catalog/` that the checker applies to labels and aliases. |
| **Private text reaching the public site** | Concepts follow the vault's visibility rule: a concept from a NotePlan source starts in `vault/private/concepts/`, and a public note cannot point at a private concept (`public-to-private`). The generated glossary and "Mentioned in" lists are built from public notes only, like every generated section. **Gap:** `site.py`'s leak scan skips private titles under 12 characters [4.4]. Concept labels are often short, so for concepts the scan should also look for each private concept's id, label and aliases as whole words in the built HTML, whatever their length. |
| **Outside services** | The Wikidata lookup sends a label to Wikidata. It is run by hand, and only on public, accepted concepts. |
| **Aliases become public URLs** | `alias-redirects` publishes each alias as a redirect page [3.9]. That is fine for public concepts and useful (`/swe-bench`). `site.py` already copies public notes only, so private aliases never reach it. |
| **Checker strictness** | Every id in `concepts_add`, `concepts_skip`, `broader` and `related` must resolve, and every Concepts line must match a fresh build (`generated-stale`), so a renamed or deleted concept fails the commit hook and CI instead of leaving dead links. |
| **Speakers and concepts overlap** | People live only as speakers; `label-clash` covers speaker aliases too. |

## What to build first (in order of value for effort)

1. **Concept notes and the checker** (`catalog/`): add the `concepts` folder to `KIND_DIRS`, the
   type list, the concept fields, the new rules above, and unit tests on made-up concepts. Then
   write 10 to 20 concepts by hand from the existing questions, as `state: proposed`, to prove the
   format. *Check:* `make vault-check` passes, and a deliberately broken id, clash or loop fails
   with its fix.
2. **The matcher and the generated sections:** the Concepts line on questions and claims,
   "Mentioned in" on concepts, `vault/glossary.md`, and `concepts_add`/`concepts_skip`. *Check:*
   unit tests for the tricky names (GPT-4, pass@k, o1, case); open the vault in Obsidian and look
   at a concept's backlinks.
3. **The site:** the first-mention rewrite and the generated `concepts.scss` in `site.py`, the
   `concept/<type>` tags in the site copy, and the extended leak scan. *Check:* build, then look
   at a question page at 1280 and 390 px in Chrome DevTools: marks, colours, labels, the hover
   card, the tag pages. Confirm `data-slug` and the custom stylesheet behave as assumed.
4. **Ingest:** the concept part of the read prompt and the merge checks (exact words, fold into
   existing concepts, the `catalog_concepts` collection), plus proposed concepts on the review
   page. *Check:* run on one video; every proposed concept's words are in its claim; a second run
   proposes nothing new.
5. **Later, when wanted:** the Wikidata picker, the Quartz plugin for a "concepts on this page"
   panel, the Obsidian CSS snippet, and the JSON-LD or SKOS export.

## Assumptions made (say if wrong)

- Concepts are limited to things worth a glossary entry. Numbers, dates and places are not marked.
- People stay as speakers; a named person who is not a speaker gets a speaker note.
- Only accepted concepts are marked on the site; proposed ones wait on the review page.
- The first version adds no new Python dependency (no spaCy, FlashText or GLiNER).
