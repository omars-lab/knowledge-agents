# Concept tagging: the combined design

**What it is for.** Key names and ideas in the catalog get marked where they appear: models,
labs, products, methods, tasks, benchmarks, metrics, hardware and policies. It looks like spaCy's
entity marks. Each mark links to a glossary entry in our own vault and shows its type by colour
and a small label. There is a glossary page, a page per type, and a hover card on each mark.

**Where this comes from.** This is the doc to build from. Two researchers worked separately:
`concepts-A-design.md` (on branch `worktree-agent-adef8311dfee223a1`) and `concepts-B-design.md`
(on branch `worktree-agent-a83aa97f06b793c0a`), each with its raw findings file next to it. [`concepts-check.md`](concepts-check.md) sets the two side by
side and gives the evidence for each verdict. "Check 2.1" below points at a row there.

**Where the code is.** The vault, `docs/CATALOG.md`, `src/knowledge_agents/catalog/` and the
`publish-hub` skill live on branch `phase1/vault`, not on `main`. Before starting, commit the
catalog modules that branch is missing (check 4.1).

## The answer in short

1. **Concept notes.** Each concept is one note, `vault/concepts/c-<slug>.md`, shaped after
   SKOS. Its fields are one `name`, `aliases`, `hidden_aliases`, a one-line `definition`, one
   `type` from a fixed list of ten, and `broader`/`related` links.
2. **The sentence stays plain text.** No markup goes inside `question:` or `statement:`.
3. **Mentions are worked out at build time.** `make vault-build` matches the accepted concepts'
   names against each note. Exact case is the default, and only whole words count. The result is
   written as a generated "Concepts" line of real `[[links]]`. A note keeps only the exceptions:
   `concepts_add: [{id, text}]` and `concepts_skip: [id]`.
4. **The checker is strict.** It fails on a stale Concepts line, an unknown id, two concepts
   sharing a name, a loop through `broader`, and an exception whose words are not in the text.
5. **The site needs no plugin at first.** `site.py` links the first mention of each concept on a
   page. It files concepts under `concepts/<type>/` in the site copy and writes one CSS rule per
   type, keyed on `data-slug`. Quartz's own popovers, backlinks, graph and tag pages do the rest.
6. **Obsidian needs no plugin.** The generated links give backlinks, the graph and hover
   previews. Colour by type is an optional extra.
7. **Privacy is handled like everything else in the vault.** Private concepts live under
   `vault/private/concepts/`. The leak scan is widened to private concept names of any length.
8. **The model comes later.** Once the ingest step exists, the model proposes concepts, and a
   person accepts them.

## 1. The concept note

```yaml
---
id: c-swe-bench
name: SWE-bench                  # the one shown name. SKOS prefLabel, schema.org name
type: benchmark                  # one of the ten types in section 2
aliases: [SWE bench]             # other names, shown and matched. SKOS altLabel, schema.org alternateName.
                                 # Also Obsidian's own aliases property.
hidden_aliases: [SWEbench]       # matched, never shown, e.g. a misspelling. SKOS hiddenLabel
match_case: exact                # exact (default) | any
ambiguous: []                    # names never matched automatically (they mean other things too);
                                 # only a note's concepts_add can use them
definition: A test of whether a model can fix real bugs taken from open-source projects.
broader: [c-coding-benchmarks]   # direct parents. SKOS broader
related: [c-pass-at-k]           # sideways. SKOS related
wikidata: null                   # a Q-number a person picked, or null. SKOS exactMatch, schema.org sameAs
url: null                        # the official page, if any
state: proposed                  # proposed | accepted, as for questions
visibility: public
---

# SWE-bench

<optional paragraph in our own words>

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## Mentioned in
- grouped by question: the questions that mention it, then the claims under each
## Narrower
- the concepts whose `broader` is this one
<!-- catalog:generated:end -->
```

The reasons for each field:

| Decision | Reason | Source |
|---|---|---|
| Name the shown name `name`, not `label`. | `site_text` already titles pages from `name`, and `private_markers` already scans it, so both work with no change. Speakers use `name` too. | `site.py` (check 2.3) |
| Three kinds of label (`name`, `aliases`, `hidden_aliases`), never overlapping, and one `name`. | These are SKOS's three label kinds and its rules S13 and S14. | SKOS reference, fetched (check 1.3) |
| Call the alias field `aliases`. | It is Obsidian's own property, so link suggestions and "unlinked mentions" find concepts with no plugin. Quartz turns each alias into a redirect page. | Obsidian aliases help; `AliasRedirects.md` (check 1.18) |
| Leave out a `kind` field and `tags` in the vault. | The folder decides the kind, as for every other note. `generate.py` writes only the block between the markers, so the type tag is added in the site copy instead. | `vault.py` `kind_for`; `generate.py` `with_block` (check 2.7) |
| Make `wikidata` optional and picked by a person. | Many new models have no item, and some names have several. | Wikidata search, fetched by A (check 1.5) |
| Reuse the `state` field. | It is the same proposed → accepted flow questions use. Only accepted concepts are matched or shown on the site. | `check.py` `QUESTION_STATE` |
| Plan an export with no RDF in the vault. | JSON-LD `DefinedTermSet` and SKOS map field for field: `name` → name/prefLabel, `aliases` → alternateName/altLabel, `definition` → description/definition, `wikidata` → sameAs/exactMatch, `id` → termCode. | schema.org DefinedTerm, fetched (check 1.4) |

## 2. The types

A short, closed list kept in `catalog/` with a colour for each. The checker rejects any other
value. Adding a type is a code change, so the model can never invent one.

| `type` | What counts | Examples | Closest OntoNotes / SciERC |
|---|---|---|---|
| `model` | a named model or model family | GPT-4, Llama 3 | PRODUCT / Method |
| `org` | a lab, company or institute | a research lab, a university | ORG |
| `product` | an app, tool, library or service that is not a model | a chat app, an agent framework | PRODUCT |
| `method` | a technique, training recipe or architecture | RLHF, mixture of experts, RAG | Method |
| `task` | a kind of problem models are applied to | code repair, summarisation | Task |
| `benchmark` | a named test set or eval | SWE-bench, MMLU | Material (dataset) |
| `metric` | a measure of quality or cost | pass@k, tokens per second | Metric |
| `hardware` | chips and systems | an accelerator chip | PRODUCT |
| `policy` | a law, rule or standard | a regional AI act | LAW |
| `term` | a general idea of the field that fits none of the above | context window, scaling law | Other-ScientificTerm |

Why this list:

- **spaCy's default labels do not fit.** They have no slot for methods, benchmarks or metrics
  (spaCy `glossary.py`, fetched by both).
- **SciERC is the closest published set.** It is the source of `method`, `task`, `metric` and
  `term` (arXiv 1808.09602, Appendix A, re-fetched). `task` is also backed by TDMSci, but only
  through a snippet. Models are split out of SciERC's Method, because the catalog compares named
  models.
- **Some types came from only one researcher.** `hardware` and `policy` came from A, and are
  cheap to keep. B's `tool` is folded into `product`.
- **`term` is the catch-all.** If it grows past about a fifth of all concepts, a new type is due.
- **No dates, amounts or places.** They are not glossary entries.
- **No `person` type for now.** A speaker mention links to the speaker note, and the
  `label-clash` rule covers speaker names. Whether non-speakers get a type is for the owner to
  decide (see "Owner decisions").

## 3. How mentions are kept

**Worked out, not typed in.** The matcher in a new `catalog/concepts.py` runs inside
`vault-build` and `vault-check`. It finds the mentions in each note and writes them as a
generated line:

```
**Concepts:** [[c-swe-bench|SWE-bench]] (benchmark) · [[c-openai|OpenAI]] (org)
```

**Overrides, only when needed,** on a question or claim:

```yaml
concepts_add:                 # mentions the matcher may not make alone (short or ambiguous names)
  - {id: c-o1, text: o1}      # text = the exact words in this note (a W3C TextQuoteSelector "exact")
concepts_skip: [c-gemini]     # a match that is wrong here
```

**What the matcher reads.** For a question: `question` plus the body prose. For a claim:
`statement` plus the body prose.

**What it skips.** Headings, links, code and mermaid fences, tables, and the generated block.
It also skips names in a concept's `ambiguous` list and concepts that are not `accepted`.

**How it matches:**

- longest name first;
- whole words only, where `-`, `.` and `@` count as part of a name, so "GPT-4" and "pass@k" stay
  whole;
- exact case unless the concept says `match_case: any`.

This is the EntityRuler idea ("longer patterns take priority", patterns that carry an id),
written in plain Python with no new dependency.

**Why this way, and not a stored `concepts: [{id, text}]` list (check 2.1):**

- **New concepts reach old notes.** Accepting a concept marks every note that mentions it on
  the next build. A stored list would need another model pass over every old claim.
- **The text is the single truth.** The checker recomputes the list and fails when it is stale.
  A stored list can be correct and still incomplete, and nothing would notice.
- **It covers hand-written notes.** The 12 questions are written by hand and never go through
  ingest. A stored list would need them filled in by hand.
- **Obsidian sees it.** A frontmatter list of objects is not a link in Obsidian. The generated
  line is a link, so backlinks and the graph work.
- **B's good idea is kept.** The `{id, text}` exact-words shape is used for `concepts_add`, and
  the model's judgement is used where it pays: the ambiguous cases (section 5).
- **Switching is cheap now and costly later.** Today there are 12 questions and no claims. After
  ingest has written claims, changing how mentions are kept means migrating every claim.

**The case default is a judgement call.** No source decides it. Exact case fails safe: it misses
a mention rather than marking a wrong one. Tools that ignore case by default cause exactly the
"Gemini", "Claude", "Llama" collisions (check 2.2).

## 4. Checker rules

The existing rule names are reused where the existing code already emits them (`ref()` emits
`unknown-id`, `wrong-kind` and `public-to-private`). Every rule fails loudly, naming the file and
the fix.

| Rule | Fails when | Source of the rule |
|---|---|---|
| `field` (extended) | a concept has no `name`, `type` or `definition`; `type` is not in the list; `match_case` or `state` has an unknown value | the existing `field` rule |
| `unknown-id` / `wrong-kind` (extended) | an id in `concepts_add`, `concepts_skip`, `broader` or `related` resolves to no note, or not to a concept (`concepts_add` may also name a speaker) | `check.py` `ref()` |
| `public-to-private` (extended) | a public note's `concepts_add` names a private concept; or a public concept's `broader`/`related` is private. (The matcher never matches a private concept in a public note, so a plain-text private name there is caught by the leak scan, section 8.) | `ref()` |
| `concept-text` | a `concepts_add` entry's `text` is not in the note's text (exact, or ignoring case when the concept allows it) | W3C TextQuoteSelector; both designs |
| `label-clash` | a string appears twice within one concept's names (SKOS S13); or is a name or alias of two concepts, or of a concept and a speaker, unless it is in one of their `ambiguous` lists | SKOS S13; A |
| `concept-short-name` | a name of 3 characters or fewer, or one that is mostly capitals, under `match_case: any` | B's rule, turned around to fit the exact-case default |
| `concept-stopword` | an alias or name is on the everyday-words list in `catalog/` ("agent", "model", "AI" and so on) | A and B |
| `cycle` (extended) | `broader` links form a loop (reuses `graph.find_cycle`) | SKOS hierarchy; existing rule |
| `concept-related` | `related` names a concept already reached through `broader` at any depth | SKOS S27, fetched (check 2.5) |
| `wikidata` | the value does not match `^Q[0-9]+$` | Wikidata identifiers page |
| `generated-stale` (extended) | a Concepts line, a concept's "Mentioned in"/"Narrower" or `glossary.md` is not what `vault-build` would write | the existing rule |

## 5. Finding concepts

**Now: by hand.** The ingest step that both researchers planned to extend is not on
`phase1/vault` yet (check 4.3). Until it exists, concepts are written by hand as
`state: proposed`, starting with 10 to 20 drawn from the existing questions.

**Later, inside ingest.** It uses the prepare, read and merge steps that `docs/CATALOG.md`
describes:

1. **Prepare (script).** The matcher's hits for each passage go into the batch, with ambiguous
   ones flagged. The type table goes in too, with definitions and a few positive and negative
   examples. This is how spacy-llm's NER task is set up.
2. **Read (model).** For each ambiguous hit, the model says which concept it is, or none. The
   answer becomes a `concepts_add` or a `concepts_skip`. The model also proposes new concepts as
   `{text, type, name, definition}`, where `text` is the exact words it saw.
3. **Merge (script).**
   - **Exact words.** Drop any proposal whose `text` is not in its claim, and log
     `ev=concept_dropped reason=not_in_text`. This is LangExtract's rule.
   - **Folding.** Fold a proposal into an existing concept when it equals a name or alias.
   - **Everything else.** Write it as `state: proposed`, under `vault/private/concepts/` when
     the source is private.
   - **Near duplicates (optional).** A nearest-name lookup could catch them. It is flagged
     because nothing uses Qdrant in the catalog yet.
4. **Review (person).** Proposed concepts get a section on `vault/review.md`, grouped by type.
   That page is planned but not built (check 4.2). The reviewer can accept, merge (move the
   names into the other concept's `aliases`) or delete.

**Optional extras, only if review shows misses.** GLiNER v2.x (Apache-2.0) as a second opinion.
A Wikidata picker run by hand, on public accepted concepts only.

## 6. Generated pages

All of these are built from public notes only, like every generated section today.

| Page | What it holds | Code change |
|---|---|---|
| question block | a new Concepts line above "Answers"; first mentions linked inside the Answers list's statements | `question_block` |
| claim block (new) | the Concepts line | new branch in `expected_texts` |
| concept block (new) | "Mentioned in", grouped by question; "Narrower" | new branch in `expected_texts` |
| `vault/glossary.md` (new root page) | every accepted public concept, grouped by type, A to Z: name, aliases, definition, how many notes mention it; linked from `index.md` | `ROOT_PAGES` in `vault.py`; a glossary block in `generate.py` |
| `index.md` table | **no marks in table cells**, because `\|` inside `[[c\|text]]` would break the row | the matcher skips tables |
| theme reading order | first mentions linked | `theme_block` |

## 7. Display

### 7.1 The look (site and Obsidian)

- **One mark per concept per page, at the first mention.** This is the Wikipedia linking rule,
  made stricter because our pages are short.
- **A mark** is the link text on a soft tint in its type's colour. On the site a small
  upper-case type label follows it, as displaCy does: `SWE-bench BENCHMARK`.
- **Colours are tokens with dark-mode values.** On narrow screens the label is hidden if it
  crowds the text.
- **Never marked:** titles, headings, tables, code or mermaid, and card text. A card lists its
  concepts as chips.

### 7.2 The site, phase 1 (no plugin)

`site.py` changes:

1. **Copy concepts by type.** Accepted public concepts go into `concepts/<type>/c-<slug>.md` in
   the site copy. Proposed ones are not copied and not linked.
   - **Why by type:** `data-slug` carries the folder (confirmed in source and in the built site,
     check 1.14), so one CSS rule per type matches by prefix.
   - **Linking still works:** `markdownLinkResolution: shortest` lets `[[c-x]]` keep resolving
     by file name.
2. **Add the type tag** in the site copy only: `tags: [concept/<type>]`. Quartz's tag-page
   plugin then gives `/tags/concept` and `/tags/concept/<type>`, one page per level.
3. **Show the page's own sentence with marks.** `site_text` makes the question or statement the
   title and drops the matching heading. So the sentence is added again, marked, as a lead
   paragraph at the top of the body (check 3.1).
4. **Link first mentions** in the body and in the generated lists: `[[c-x|text]]`.
5. **Copy `glossary.md`** by adding it to `SITE_PAGES`. Today only `index.md` is copied
   (check 3.3).
6. **Write `quartz/styles/custom.scss`** from the type table. One rule per type:

   ```scss
   article a.internal-link[data-slug^="concepts/benchmark/"] {
     background: var(--concept-benchmark); border-radius: .3em; padding: 0 .2em;
   }
   article a.internal-link[data-slug^="concepts/benchmark/"]::after {
     content: "BENCHMARK"; font-size: .65em; font-weight: 600; margin-left: .3em;
   }
   ```

   - **Why scope to `article`:** body links sit inside `<article class="popover-hint">`, while
     backlinks and the explorer sit outside it (check 2.9).
   - **Why the file is picked up:** Quartz imports `custom.scss` into its stylesheet and rebuilds
     the bundle on every build (check 1.15).
   - **The checkout's tag check still passes:** overwriting a tracked file there does not change
     what `ensure_quartz` checks (check 3.14).
7. **Show the concept fields:** add `name`, `type` and `definition` to `note-properties` in
   `quartz.config.yaml`.

**What Quartz gives for free:**

- the hover card, since popovers work on every internal link and a concept page leads with its
  definition;
- backlinks and the graph;
- tag pages and folder pages per type;
- alias redirect pages.

### 7.3 The site, phase 2 (one plugin, only when wanted)

A local plugin in `.claude/skills/publish-hub/quartz-plugins/concepts/`, one package with
`"category": ["transformer", "component"]` and no `default` export (manifest doc, check 2.11).
It has three parts:

- **Transformer:** an `htmlPlugins` step at an order above 60 (check 2.10). It wraps concept
  links in `<mark class="concept" data-type="…" title="<definition>">` with a label span. This
  replaces the CSS `::after` labels.
- **Component, "Concepts on this page":** in the right-hand column at priority 20, between the
  graph (10) and the table of contents (30). It reads `fileData.links` for links into
  `concepts/` and `allFiles` for each concept's name, type and definition.
- **Search field (optional):** `extendContentIndex` adds concept ids to `contentIndex.json`.

**Wiring.**

- **Install:** `site.py` overwrites the checkout's config each build, so the plugin's
  `source: ./…` entry lives in our `quartz.config.yaml`. `site.py` runs
  `npx quartz plugin install --from-config` before building, because `npx quartz build` installs
  only missing *Git* plugins (check 3.13).
- **First job:** a throwaway plugin with an empty step, to prove the wiring.

### 7.4 Obsidian

- **What works with nothing installed:**
  - the generated Concepts lines are real links, so backlinks, the graph and Page Preview hover
    work;
  - `aliases` make `[[SWE bench` offer the concept as you type, and "unlinked mentions" find
    plain mentions.
- **Optional colour:**
  - a snippet in `vault/.obsidian/snippets/` on `data-href^="c-"` colours every concept link
    one colour. This rests on memory and forum posts, so it is unconfirmed;
  - colour **by type** needs the Supercharged Links plugin, which puts the target note's `type`
    on the link.
- **Optional, for the owner's own writing:** Virtual Linker, limited to the `concepts/` folder
  and set to case-sensitive. Its links do not count in backlinks or the graph, so it never
  replaces the generated lines.
- **The repo never depends on a plugin.**

## 8. Privacy (the repo is public)

| Risk | What stops it |
|---|---|
| A concept seen first in a private source | It is written under `vault/private/concepts/` with `visibility: private`. It leaves only after the owner has read and cleared it, as with every note. |
| A public note pointing at a private concept | `public-to-private` on `concepts_add` and `broader`/`related`. The matcher never matches a private concept inside a public note, so a generated line can never link one. |
| A short private name reaching the built site | The leak scan is widened. For concepts, every private concept's id, `name`, `aliases` and `hidden_aliases` are scanned at **any length**, as whole words. Today the scan skips values under 12 characters and never reads aliases (check 1.17). Expect a few false alarms; that is the safe side. |
| Aliases becoming URLs | Only public concepts are copied, so only their aliases become redirect pages. |
| Proposed, half-reviewed names | They are not copied to the site and not linked there. |
| Outside services | Only the Wikidata picker calls out. It is run by hand, and only on public, accepted concepts. |
| Named people | There is no `person` type for now, which avoids public pages about private people. Speaker notes keep their own rules. |

## 9. Build order (value for effort)

1. **Concept notes and the checker.**
   - **Steps:** commit the missing catalog modules on `phase1/vault`; add `concepts` to
     `KIND_DIRS`; add the type list and the rules in section 4; add a `docs/CATALOG.md` section
     on concept notes; write unit tests on made-up concepts; write 10 to 20 hand-made
     `proposed` concepts from the existing questions.
   - **Check:** `make vault-check` passes, and a broken id, a name clash, a loop and an S27
     breach each fail with their fix.
2. **The matcher and the generated pages.**
   - **Steps:** the Concepts lines, "Mentioned in", "Narrower", `glossary.md`, and
     `concepts_add`/`concepts_skip`.
   - **Check:** unit tests for GPT-4, pass@k, o1, case and tables. Then open the vault in
     Obsidian and look at a concept's backlinks.
3. **The site.**
   - **Steps:** the type folders, the tags, the lead paragraph, the first-mention links, the
     glossary copy, `custom.scss`, the properties, and the wider leak scan.
   - **Check:** look at a question page at 1280 and 390 px in Chrome DevTools: marks, colours,
     labels, the hover card, the tag pages and dark mode.
4. **Ingest concepts,** once the ingest step exists: the prompt part, the merge checks and the
   review section.
   - **Check:** on one video, every proposed concept's words are in its claim, and a second run
     proposes nothing new.
5. **Later, when wanted:** the phase 2 plugin, the Obsidian colour snippet, the Wikidata picker,
   JSON-LD on the glossary, GLiNER, and marks in theme and source prose.

## 10. Owner decisions

These are the forks that are truly the owner's. Everything else above is a stated default that
can be changed after seeing it rendered. Two such defaults, stated so they are visible: the mark
looks like section 7.1 (tint plus a small type label), and the first scope is the questions and
claims only, not theme or source prose.

1. **People who are not speakers.**

   | Option | Pros | Cons | Implications |
   |---|---|---|---|
   | **No `person` type (recommended)** | No public pages about people who never spoke in a source. Smaller privacy surface. One home per person. | A paper author named in a claim stays plain text. | They can be added later with no migration. Speakers keep their own notes. |
   | `person` type for non-speakers | Every named person gets a mark and a page. | Every non-speaker named gets a public page on the site, and the leak scan and review carry more weight. | A rule is needed on who may be named (public figures only). |
   | Make them speaker notes | One kind of note for every person. | "Speaker" then also means "someone mentioned", which blurs the rank, since speakers count in the rank. | Rank code would need to tell the two apart. |

2. **How mentions are kept** (default chosen; overturn it now if at all).

   | Option | Pros | Cons | Implications |
   |---|---|---|---|
   | **Worked out at build time, with overrides (recommended)** | Old notes pick up new concepts. The checker proves the list is complete. It covers hand-written questions. | A wrong match needs a `concepts_skip`. Exact case may miss some mentions. | It is cheap to switch away from now; costly after ingest. |
   | Stored `concepts: [{id, text}]` in frontmatter | Every mention is confirmed by the model. The list is explicit. | Old claims need a re-run when a concept is accepted. Nothing forces the list to be complete. Hand-written notes need it filled in by hand. Obsidian still needs body links. | Ingest has to write the list for every claim. |

## 11. Guesses not yet confirmed, and the cheap test for each

| Guess | Rests on | Cheap test |
|---|---|---|
| A changed `custom.scss` shows up in the built CSS | source only (`componentResources.ts`, `handlers.js`) | Put one marker rule in it, run `make site-build`, and grep `build/site/public/index-*.css` for the marker. |
| `[[c-x]]` resolves to `concepts/<type>/c-x` and its `data-slug` carries that folder | config and `links.ts`; tried only with flat folders | Build with one concept under `concepts/benchmark/`, then grep the question page for `data-slug="concepts/benchmark/c-x"`. |
| A popover on a `[[c-x\|text]]` link shows the concept page | the popover docs | Hover the link in Chrome DevTools after step 3. |
| A link with `\|` breaks a markdown table row | likely, not tried | Add one marked cell to a scratch table, build, and look. (The design avoids it anyway.) |
| Alias redirect pages work with concepts in type folders | the `AliasRedirects` docs | Build and check that `/swe-bench` redirects. |
| A local plugin installs from our config through `plugin install --from-config` and survives `site.py` overwriting the config | `docs/cli/plugin.md` | Phase 2's throwaway plugin with an empty step. |
| Obsidian reading view puts `data-href` on internal links | memory and forum snippets | Open the vault, inspect a link in the developer tools, and try a one-line snippet. |
| Exact case misses few real mentions | judgement | Run the matcher over the 12 questions and the first ingest's claims; count misses against a hand list. |
| The matcher's false-match rate is low with the stop list and the `ambiguous` lists | judgement | The same run; count wrong matches. |
| `term` stays under a fifth of concepts | judgement | Count after the first 50 concepts. |
| TDMSci backs the `task` type | a snippet only | Open the paper's own page and read its label list; if it does not hold, `task` still stands on SciERC. |
| Papers with Code, AIO and CSO could seed `method`/`benchmark` | snippets | Not needed. Only revisit if hand seeding is slow. |
| `phase1/vault` is missing the `dates` and `discussion` modules that `derive.py` imports | a tree listing of that branch (check 4.1) | `git ls-tree -r phase1/vault src/knowledge_agents/catalog/`, then `python -c "import knowledge_agents.catalog.derive"` on that branch. |
