# Concept tagging: recommended design (researcher B)

**The ask.** Mark the key concepts in question and claim text (models, labs, people, methods,
benchmarks, metrics), the way spaCy's entity view does. Each mark links to a glossary entry in
our own vault, carries a type tag, and the glossary has its own page.

**The short answer.**

- Each concept is its own note in `vault/concepts/`, shaped after the W3C glossary standard (SKOS).
- Claims and questions list the concepts they mention in their frontmatter. The sentence itself
  stays plain text.
- The scripts add the coloured marks and links when they build pages. The vault build does it
  for Obsidian, and the site build does it for Quartz.
- A plain alias matcher finds known concepts. The model that already reads every passage
  confirms them and proposes new ones, which wait for review.
- The site needs no custom Quartz plugin at first. Generated CSS plus Quartz's own hover
  previews give the look. Later, one small plugin can add definition-on-hover marks and a
  "Concepts on this page" side panel component.

The evidence behind each choice is in [`concepts-B-findings.md`](concepts-B-findings.md); the
section numbers below (F1.4 and so on) point into it.

**Files this design touches.** They are on the `phase1/vault` branch, not on this one:

- `src/knowledge_agents/catalog/vault.py` (reads the vault);
- `src/knowledge_agents/catalog/check.py` (the checker);
- `src/knowledge_agents/catalog/generate.py` (the generated sections);
- `.claude/skills/publish-hub/scripts/site.py` (the site build);
- `.claude/skills/publish-hub/quartz.config.yaml`.

Below they are named by file name only.

---

## 1. The concept note

One file per concept: `vault/concepts/<id>.md`. The id starts with `c-`, like `q-` for
questions. The fields follow SKOS (F1.4), with names that Obsidian and Quartz already
understand where one exists (F3.3, F3.5).

Made-up example:

```yaml
---
id: c-swe-bench
kind: concept
name: SWE-bench                 # the one display name (SKOS prefLabel)
type: benchmark                 # one value from the fixed list in section 2
aliases: [SWE bench, SWEbench]  # other names, shown and matched (SKOS altLabel)
match: [swe-bench verified]     # extra spellings, matched but never shown (SKOS hiddenLabel)
case_sensitive: false           # true for short or all-caps names, see section 6
definition: A benchmark of real GitHub issues that a model must fix with a code patch.
broader: [c-coding-benchmark]   # parent concepts (SKOS broader)
related: [c-agentic-coding]     # sideways links (SKOS related)
wikidata: Q123456789            # optional, made-up here (SKOS exactMatch, schema.org sameAs)
state: accepted                 # proposed until the owner accepts it
visibility: public
tags: [concept/benchmark]       # written by vault-build from type, never by hand
---
<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## Mentioned in
- [[q-what-counts-as-eval]] What counts as a real eval?
- [[cl-example-claim]] Most coding benchmarks leak into training data. (A Speaker)
<!-- catalog:generated:end -->
```

Why these choices:

- **`name` + `aliases` + `match`** are the three SKOS label kinds: one shown name, other names,
  and spellings kept only for matching. The checker enforces the SKOS rule that they don't
  overlap (F1.4).
- **`aliases`** is Obsidian's own property name, so Obsidian's link suggestions find the concept
  by any alias with no plugin. One catch is that Quartz's alias plugin makes a redirect page for
  each alias, and skips one with a warning if it clashes with a page address (F3.3). That is
  harmless, but the checker should stop two concepts sharing an alias anyway (section 7).
- **`type`** is a single value from a closed list. The tag `concept/<type>` is derived from it,
  so tag pages group the glossary by type for free, one page per level (F3.3).
- **`wikidata`** is optional. It gives an outside identity where one exists. Many new models
  won't have one (F1.7).
- **`state`** reuses the catalog's own proposed and accepted flow.

## 2. The label set (types)

The list is small and closed. Names are borrowed from SciERC and TDMSci (F1.2, F1.3), with
models split out from methods, because the catalog compares named models. The spaCy default
labels (OntoNotes, F1.1) only help with people and organisations.

| type | what counts | made-up examples | closest standard label |
|---|---|---|---|
| `model` | a named, released AI model or model family | GPT-4, Llama 3, Claude | SciERC Method; OntoNotes PRODUCT |
| `org` | a lab, company or institution | a research lab, a university | OntoNotes ORG |
| `person` | a named person who is not a speaker in our catalog | a paper author | OntoNotes PERSON |
| `method` | a technique, training recipe or architecture | RLHF, mixture of experts, RAG | SciERC Method |
| `benchmark` | a named dataset or test suite used to score models | SWE-bench, MMLU | SciERC Material; TDMSci Dataset |
| `metric` | a measure of quality or cost | pass@1, accuracy, tokens per second | SciERC Metric; TDMSci Metric |
| `task` | a kind of problem models are applied to | code repair, summarisation | SciERC Task; TDMSci Task |
| `tool` | a named product, library or framework that is not a model | a vector database, an agent framework | OntoNotes PRODUCT |
| `idea` | a named concept that fits none of the above | scaling laws, alignment tax | SciERC OtherScientificTerm |

Rules:

- **One type per concept.** If something is both a method and a product, pick the reading the
  claims use most.
- **People who are speakers are not concepts.** A speaker already has a note in `speakers/`. A
  mention of a speaker links straight to that note, and the `concepts:` list may name a
  speaker id (section 3). `person` is only for people we don't hold talks from.
- **Adding a type is a code change** (the list lives in the checker) and comes with a colour.
  The model can never invent one.
- **`idea` is the overflow type.** If it grows past about a fifth of all concepts, that is a
  sign a new type is needed.

## 3. How claims and questions point at concepts

**Mentions are kept beside the text, not inside it.** This "stand-off" style follows the W3C
Web Annotation quote selector (F1.6). Each claim or question gets a `concepts:` list in its
frontmatter. Every entry names the concept and the exact words used for it:

```yaml
---
id: cl-example-claim
statement: Most coding benchmarks like SWE-bench leak into GPT-4's training data.
concepts:
  - {id: c-swe-bench, text: SWE-bench}
  - {id: c-gpt-4, text: GPT-4}
  - {id: c-coding-benchmark, text: coding benchmarks}
# ... the claim's other fields as today
---
```

Why not write `[[c-gpt-4|GPT-4]]` straight into the `statement`:

- **The question and statement text is used in many places as plain text.** That includes page
  titles (`site.py`), the search index, mermaid labels and the index table (`generate.py`),
  cards and the export. Link markup would show up raw in all of them (F4).
- **Frontmatter is not link-checked.** The checker reads `[[links]]` only from note bodies
  (F4), so a broken link written there would pass.
- **Mentions are data.** A plain list can be counted, filtered and checked exactly ("each
  `text` appears in the statement"). Markup spread through a sentence can't be.

Notes on the list:

- **`text` is the exact words, never character offsets.** Offsets break when a sentence is
  lightly edited. Exact words survive the edit, or fail the checker loudly (F1.6, F2.5).
- **The same `text` twice in one sentence is fine.** The first one gets the link (section 5).
  If a pair ever needs telling apart, an optional `prefix` can be added, as in the W3C
  selector. Leave it out until it's needed.
- **A question uses the same field.** Its `text` must appear in `question`.
- **Body prose is out of scope for now.** That means long notes, theme intros and source notes.
  Section 9 covers it as a later step.

## 4. Finding concepts (the pipeline)

The catalog already reads each passage with a model, in three steps: prepare (script), read
(model), merge (script). Concepts fit into the same steps. No new model or service is needed.

1. **Prepare (script): match known names.**
   - Build one matcher from every accepted concept's `name`, `aliases` and `match`.
   - The matcher is a regular expression with the longest names first and word boundaries on
     both sides, the same "longest match wins" rule as spaCy's EntityRuler and FlashText (F2.1,
     F2.2). It is a few lines of Python with no new dependency, because the checker only needs
     `pyyaml`.
   - It ignores case unless the concept says `case_sensitive: true`.
   - Each passage then goes to the model with its hits, and with the definitions of the
     closest concepts by embedding. Our Qdrant setup already supplies nearest questions and
     claims the same way, so concepts can use a third collection, `catalog_concepts`.
2. **Read (model): confirm, link, propose.** Along with the claims it already writes, the model
   returns a `concepts:` list for each claim.
   - **Confirm or drop each hit.** For example, "Claude" the person is not "Claude" the model.
   - **Link to a candidate or say none.** The prompt carries a short list of glossary
     candidates with their definitions, and the model picks one or says none. This is the
     multiple-choice linking that spacy-llm's EntityLinker and the LLM entity-linking papers
     use (F2.5, F2.6).
   - **Propose new concepts.** For a key term with no match, it suggests a `name`, a `type` from
     the fixed list and a one-line `definition`.
   - **Prompt contents.** The prompt holds the type table from section 2, with definitions and
     a few negative examples ("'the model' is not a concept"), the way spacy-llm's NER task is
     set up (F2.5).
   - **Exact words only.** The model returns the exact words it saw, never positions.
3. **Merge (script): check and write.**
   - **Text check.** Every `text` must appear in its statement or question.
   - **Concept ids.** Every id must exist, or be a new proposal in the same run.
   - **New proposals.** These are written as `vault/concepts/<id>.md` with `state: proposed`.
     Anything drawn from a private source goes under `vault/private/concepts/` instead
     (section 6).
   - **Mentions of proposed concepts.** They are kept in the vault, where Obsidian shows them
     as ordinary links. The site doesn't link or mark them until the concept is accepted
     (section 5.3).

**Reviewing new concepts.**

- **Where.** Proposed concepts appear in their own section on the existing review page,
  grouped by type. Each shows its definition and the claims that mention it.
- **Owner's choices.** Accept it (set `state: accepted`), merge it into an existing concept
  (move its names into that concept's `aliases`, and the merge script rewrites the ids), or
  reject it (delete it and its mentions).
- **Accepted names feed the matcher.** Once accepted, a concept's names join the matcher, so
  the model sees it as a candidate from then on.

**Optional second opinion.** GLiNER is a small model that runs on a laptop CPU and takes our
type names as labels (F2.3). It can run over the passages in the prepare step to catch terms
both the matcher and the model missed. Use only its v2.x models, which are Apache-2.0. The
v0 and v1 models are non-commercial. Add it only if the review page shows obvious misses.

## 5. Display

### 5.1 What the mark looks like (both places)

Borrow the displaCy look (F3.1): a soft tinted background, one colour per type, and on the
site a small capitals type label after the word. Link only the **first mention** on a page.
Later mentions stay plain, which follows Wikipedia's overlinking rule (F3.2).

### 5.2 In Obsidian (vault-build writes it)

- **Concept links in generated lists.** `generate.py` already writes claim statements into
  generated blocks (`[[claim-id]] statement`). In those blocks it links the first mention of
  each concept: `... like [[c-swe-bench|SWE-bench]] leak into ...`. These blocks are note
  bodies, so the existing link check covers them.
- **Mentioned in.** Each concept note gets a generated "Mentioned in" list (section 1).
- **Glossary page.** A new root page, `vault/glossary.md`, is fully generated. It has one
  section per type, and each entry shows the name, its aliases, the definition and how many
  claims mention it. It must be added to `ROOT_PAGES` in `vault.py`.
- **Hover cards.** Obsidian's built-in Page Preview shows the concept note on hover, with no
  plugin needed.
- **Optional colour by type.** This needs the Supercharged Links plugin, which puts the target
  note's `type` on each link, plus a small CSS snippet (F3.5). The link selectors that snippet
  relies on come from forum posts, so they need trying in the real vault first. The repo
  should work without the plugin; plain links are fine.
- **Virtual Linker is optional and only for the owner's own writing.** It links names wherever
  they appear without changing files (F3.5), but those links don't count in the graph or
  backlinks, so they can't replace the `concepts:` lists.

### 5.3 On the Quartz site, phase 1: no plugin

`site.py` already rewrites each note's text before Quartz builds it. Three small additions:

1. **Link the first mention.** In the copied text of each public claim and question, replace
   the first mention of each concept with `[[c-…|text]]`. Do it in the body and in any list of
   statements, but never in the `title`, which stays plain text.
   - **The page's own sentence.** `site_text` makes the question or statement the page
     `title`, and drops a body heading that repeats it. On its own, then, a question page
     would show no marks on its own sentence, which is the main thing asked for. So `site.py`
     adds the sentence again as the first line of the body, with its marks, set off as a lead
     paragraph. The `concepts:` list stays in the copied frontmatter, because `site_text`
     keeps every field.
   - **Proposed concepts.** These are not linked or marked on the site until accepted, and
     their notes are not copied. That keeps half-reviewed names off the public site, and it
     means the CSS never has to tell the two states apart.
   - **Where concepts land.** Concepts are copied into `concepts/<type>/` in the site's content
     folder, a site-only layout; the vault keeps one flat `concepts/` folder. The link then
     points into a folder named after its type.
2. **Write the colours.** Generate `quartz/styles/custom.scss` from the type table: one rule per
   type, keyed on the link's own attribute.
   - **The attribute.** Quartz already puts the full target path on every internal link as
     `data-slug`; we checked this in our built site (F3.4).
   - **The rule.** It looks like
     `article a.internal-link[data-slug^="concepts/benchmark/"] { background: <tint>; border-radius: 3px; padding: 0 .2em; }`.
   - **Scoped to the page text.** The selector is limited to links in the page body. We checked
     a built question page: links in the body carry `class="internal internal-link"` inside
     `<article class="popover-hint">`. Backlinks links carry only `class="internal"`, and the
     explorer and graph sit outside the article. So `article a.internal-link` misses the side
     panels. Popovers copy the article, so the marks show in hover cards too, which is wanted.
   - **The type label.** A `::after { content: "BENCHMARK"; font-size: .65em; … }` rule adds the
     small type label displaCy shows.
3. **Rely on what Quartz already has.**
   - **Hover cards.** Popovers already show a preview of any internal link (F3.3). A concept
     page that leads with its name, type and definition is the hover card.
   - **Glossary by type.** The tag page for `concept`, and one per `concept/<type>`, come from
     the `tags` field. Quartz also makes folder pages for `concepts/<type>/` (F3.3). The glossary
     page is copied as is.
   - **Properties to show.** Add `name`, `type` and `definition` to `note-properties` in
     `quartz.config.yaml`, so they appear at the top of a concept page.

Why phase 1 is built this way:

- **No TypeScript.** Phase 1 needs no plugin package and no Quartz upgrade risk.
- **Keeps the safety point.** `site.py` is already where the public-only copy and the leak scan
  happen, so the new rewrite sits in the same place.

### 5.4 On the Quartz site, phase 2: one plugin with a transformer and a component

**Why it waits.** Phase 1 already gives the marks, the hover cards and the glossary. Phase 2
adds what CSS can't: a short definition on hover, and a panel listing the page's concepts.

**One package can do both.** The plugin manifest allows
`"category": ["transformer", "component"]` for a plugin that is several things at once
(`build/quartz/docs/advanced/plugin manifest.md`). The components are exported from the
package's `./components` entry, each with a `defaultPosition`.

- **The transformer.** An `htmlPlugins` (rehype) step finds body links whose `data-slug`
  starts with `concepts/`. It wraps each one in a displaCy-style
  `<mark class="concept" data-type="benchmark" title="<definition>">` with a label `<span>`.
  Per the manifest doc, a transformer that reads `file.data.links` must use `htmlPlugins`
  with an order above 60.
- **The component: "Concepts on this page".** It sits in the right-hand column. It reads the
  page's `concepts:` list from `fileData.frontmatter`, and looks each id up in `allFiles` for
  its name and type. It shows them grouped by type, each a coloured chip linking to the
  concept page. This is the "component-driven" part of the ask.
  - **Why it can't come in phase 1.** Nothing built in does this job. The `tag-list`
    component is turned off in our config, and the `concept/<type>` tags sit on concept notes,
    not on the claims and questions that mention them.
  - **Phase 1 stand-in.** `site.py` can write a plain "Concepts" list at the end of each page
    body.
- **Where its data comes from.** It reads a `concepts.json` that `site.py` writes: id, type,
  name, definition and state.
- **How it must be written.** Quartz plugins are separate packages, built with a manifest and a
  `dist/`, and may import only from `@quartz-community/*` (F3.3).
- **Where it lives.** The source lives in the repo at
  `.claude/skills/publish-hub/quartz-plugins/concept-marks/`, not under `build/`, which is
  git-ignored. `site.py` installs it with `npx quartz plugin add ./…` before the build.

Two things the research rules out:

- **A custom inline syntax**, such as `{GPT-4|model}`. Our Quartz setup uses Obsidian's own
  parser, which ignores other plugins' syntax add-ons (F3.3), so plain wikilinks are the only
  safe markup.
- **A component for the marks themselves.** The marks sit inside the page text, which a
  layout component doesn't render. They belong to the transformer; the component is only for
  the side panel.

## 6. Risks and how each is handled

### Short and ambiguous names

For example "o1", "R1", "Go", "Claude" (a model or a first name), "Gemini", "agent" and "AI".

- **Case.** A name of 3 letters or fewer, or one that is mostly capitals, matches by exact case
  only. The checker fails such a concept unless it says `case_sensitive: true`. This follows
  Virtual Linker's capitals rule (F3.5).
- **Word boundaries.** Names match only as whole words, never inside a longer word.
- **Model check.** Every hit goes past the model, which can drop it, so a wrong match costs one
  model judgement and never reaches a page unchecked.
- **Generic words.** Words like "agent", "model" and "AI" are kept out of `aliases`, even when a
  concept is named that way. Put the precise form ("AI agent") in `aliases` instead.

### Privacy (the repo is public)

- **Where private concepts go.** A concept first seen in a private source goes to
  `vault/private/concepts/` with `visibility: private`.
- **Public notes can't point at private concepts.** The existing rule that public may not point
  at private covers `concepts:` ids once the checker reads that field.
- **Fix a gap in the leak scan.** Today `private_markers` in `site.py` uses only values of 12
  characters or more, and never aliases (F4). So a private concept named "Acme" would slip
  through. For concepts, add the `name`, `aliases` and `match` of every private concept at any
  length, matched as whole words. Expect a few false alarms on common words. That is the safe
  direction, and the fix is to rename or make the concept public.
- **Wikidata ids.** These are public identifiers and safe to keep (F1.7). Never add one that
  would identify a private person.

### Mentions that drift

A statement gets edited and a mention's `text` no longer appears in it. The checker fails
loudly, naming the claim and the missing words. It never drops the mention quietly.

## 7. Checker rules to add

All strict, all failing the build. The rule names follow the style in `docs/CATALOG.md`.

| rule | fails when |
|---|---|
| `concept-ref` | a `concepts:` id doesn't resolve, resolves to a note that is not a concept or a speaker, or a public note points at a private concept |
| `mention-text` | a mention's `text` does not appear in the note's `statement` or `question` (exact match, or match ignoring case when the concept is not case-sensitive) |
| `concept-type` | `type` is not in the fixed list |
| `concept-labels` | `name` is missing; a name, alias or match word repeats within the concept; or one appears on two concepts (the alias clash) |
| `concept-short-name` | a name of 3 letters or fewer, or mostly capitals, without `case_sensitive: true` |
| `concept-cycle` | a loop through `broader` |
| `concept-related` | `related` points at a concept already reached through `broader` (the SKOS rule, F1.4) |
| `wikidata` | the value doesn't match `^Q[0-9]+$` |
| `generated-stale` | (existing rule) now also covers the glossary page, the concept "Mentioned in" blocks and the tags derived from `type` |

Code that has to change before any of this works (F4):

- **`vault.py`.** Add `"concepts": "concept"` to `KIND_DIRS`, and `glossary.md` to `ROOT_PAGES`.
- **`check.py`.** Add a `concept` entry to the per-kind checks, and read `concepts:` from the
  frontmatter of claims and questions.

## 8. What to build first

In order, each step useful on its own:

1. **Schema and checker.**
   - Add the concept kind, the fixed type list and the rules in section 7.
   - Add three to five concept notes by hand, plus `concepts:` lists on two or three questions.
   - Write a `docs/CATALOG.md` section that describes the concept note.
   - Unit tests use made-up concepts only.
2. **Generated pages.**
   - vault-build writes the glossary page, the "Mentioned in" blocks and the tags derived from
     `type`.
   - It links the first mention in generated statement lists.
   - Obsidian shows it all with no plugin.
3. **Site look.**
   - `site.py` copies concepts into folders named after their type, and links the first
     mentions.
   - It writes the per-type CSS and adds the concept properties to the config.
   - It extends the leak scan to cover concept names.
   - Check the result in the browser at 1280 and 390 px.
4. **Pipeline.**
   - The alias matcher goes in the prepare step.
   - The concept instructions and candidates go in the read prompt.
   - The checks and the writing of proposals go in the merge step.
   - Proposed concepts get their section on the review page.
5. **Later, only if needed.** In rough order:
   - the GLiNER second opinion;
   - the phase 2 Quartz plugin (the definition-on-hover marks and the "Concepts on this page"
     panel);
   - JSON-LD on the glossary page (schema.org `DefinedTermSet` with `DefinedTerm`, F1.5);
   - marks in body prose.

## 9. Open points for the owner

- **Which notes to start with.** Start with mentions in claims and questions only, or include
  theme intros as well? This design starts narrow; body prose can follow with the same
  matcher, written as links by vault-build.
- **Type label on the site.** Show the small capitals label (closest to spaCy's look), or only
  the colour (quieter)? The CSS can do either, so this is a quick switch once seen rendered.
