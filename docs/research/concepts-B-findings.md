# Concept tagging: raw findings (researcher B)

The question: how to mark key concepts (models, labs, people, methods, benchmarks, metrics…)
inline in question and claim text, link each one to a glossary entry in the vault, tag it, and
show it on the Quartz site and in Obsidian. The design built from these findings is
[`concepts-B-design.md`](concepts-B-design.md).

**How each source was read.** Every finding says one of:

- **fetched**: the page was opened and read;
- **fetched, part**: the page was opened, but only the first part was read (long page);
- **snippet**: only seen in a search result summary, not opened;
- **local**: read from a file in this repo or the Quartz checkout.

A point a page did *not* state is marked as such, so it is never cited to that page.

**What repo state was read.** The `phase1/vault` branch in the main checkout, plus files there
not yet committed: `catalog/flow.py` and the `publish-hub` skill (`site.py`,
`quartz.config.yaml`). Also a built site under `build/site/public`. The vault holds 12
questions and 4 themes. There are **no claim, source or speaker notes yet**, so every example
in the design is made up.

---

## 1. Tagging model and standards

### 1.1 OntoNotes 5 entity labels (the spaCy default set)

- **Source:** spaCy's `glossary.py`
  (https://raw.githubusercontent.com/explosion/spaCy/master/spacy/glossary.py). **Fetched.**
  (The OntoNotes release PDF was downloaded but could not be read as text, so the list below
  comes from spaCy's glossary, not from the PDF.)
- **The 18 labels:** PERSON, NORP, FAC, ORG, GPE, LOC, PRODUCT, EVENT, WORK_OF_ART, LAW,
  LANGUAGE, DATE, TIME, PERCENT, MONEY, QUANTITY, ORDINAL, CARDINAL.
  - e.g. PRODUCT is "Objects, vehicles, foods, etc. (not services)";
  - ORG is "Companies, agencies, institutions, etc.".
- **What it means for us:** only PERSON, ORG and (loosely) PRODUCT map onto AI concepts. The set
  has no label for a model, a method, a benchmark or a metric. The numeric and date labels
  are not concepts at all. A stock spaCy model trained on OntoNotes therefore can't find most
  of what we want.

### 1.2 SciERC: a scientific entity set

- **Source:** Luan et al. 2018, "Multi-Task Identification of Entities, Relations, and
  Coreference…", Appendix A.1 (https://ar5iv.arxiv.org/html/1808.09602). **Fetched.**
- **The six types:**
  - Task: "Applications, problems to solve, systems to construct";
  - Method: "Methods, models, systems to use, or tools, components of a system, frameworks";
  - Metric: "Metrics, measures, or entities that can express quality of a system/method";
  - Material: "Data, datasets, resources, Corpus, Knowledge base";
  - Generic;
  - OtherScientificTerm.
- **Not on that page:** a definition of OtherScientificTerm. The examples ("tree kernel",
  "noise") come from a **snippet**
  (https://arxiv.org/pdf/2406.07835, SciRIFF).
- **Seven relations:** Used-for, Feature-of, Hyponym-of, Part-of, Compare, Conjunction,
  Evaluate-for. **Snippet** (search summary of the same paper).
- **What it means for us:** this is the closest published set to "AI concepts". It puts models
  and methods together under Method, which is too coarse for a catalog that compares named
  models. Material ≈ our benchmark/dataset, and Metric maps one to one.

### 1.3 TDMSci (Task, Dataset, Metric)

- **Source:** https://ar5iv.arxiv.org/html/2101.10273. **Snippet.**
- **What it shows:** a corpus that tags Task, Dataset and Metric in NLP papers. It supports
  benchmark and metric as separate first-class types.

### 1.4 SKOS (W3C Simple Knowledge Organization System)

- **Source:** https://www.w3.org/TR/skos-reference/. **Fetched, part** (first 100k characters).
- **Labels:** `prefLabel`, `altLabel` and `hiddenLabel`. They are pairwise disjoint, and a
  concept has "no more than one value of skos:prefLabel per language tag" (S14).
- **Relations:**
  - `broader` and `narrower` are inverses;
  - `related` is symmetric and not transitive;
  - `related` must not join two concepts that are already linked through broader (S27).
- **Notes:** `definition`, `scopeNote` and `example`.
- **Schemes:** `ConceptScheme`, `inScheme` and `topConceptOf`.
- **Mapping:** `exactMatch` (transitive) and `closeMatch` (deliberately not transitive).
- **What it means for us:** SKOS is the standard shape for a glossary entry. A concept note
  maps onto it directly:

  | Concept note field | SKOS |
  |---|---|
  | `name` | `prefLabel` |
  | `aliases` | `altLabel` |
  | `match` | `hiddenLabel` (matched, never shown) |
  | `broader` / `related` | `broader` / `related` |
  | `wikidata` | `exactMatch` |
  | `definition` | `definition` |

  The integrity rules turn into checker rules: one name, labels unique, no loop through
  `broader`.

### 1.5 schema.org DefinedTerm / DefinedTermSet

- **Source:** https://schema.org/DefinedTerm. **Fetched.**
- **DefinedTerm properties:** `termCode`, `inDefinedTermSet`, `name`, `description`,
  `alternateName`, `sameAs` ("a reference page that unambiguously indicates the item's
  identity, such as a Wikipedia or Wikidata entry") and `url`.
- **DefinedTermSet:** holds its terms through `hasDefinedTerm`.
- **What it means for us:** this is the web-facing twin of SKOS. It is what a glossary page
  would emit as JSON-LD for search engines: concept id → `termCode`, aliases →
  `alternateName`, Wikidata → `sameAs`. It is optional and can come later.

### 1.6 W3C Web Annotation Data Model

- **Source:** https://www.w3.org/TR/annotation-model/. **Fetched, part.**
- **Shape:** an annotation joins a body to a target.
- **Two ways to point at a span of text:**
  - `TextQuoteSelector` gives the `exact` text, with optional `prefix` and `suffix` to tell
    repeats apart;
  - `TextPositionSelector` gives `start`/`end` offsets. It is brittle when the text changes.
- **Motivations:** `identifying` (link a mention to its identity), `tagging` and `classifying`.
- **What it means for us:** this is the standard way to keep annotations *beside* the text
  ("stand-off") instead of inside it. A mention written as `{concept, text}` is a cut-down
  TextQuoteSelector with the identifying motivation. It survives a light edit of the sentence
  better than character offsets do.

### 1.7 Wikidata ids (QIDs) for linking out

- **Source:** https://www.wikidata.org/wiki/Wikidata:Identifiers. **Fetched.**
- **Form:** items are "a number prefixed by a letter", `Q` for items. Each id also works as a
  URI, `https://www.wikidata.org/entity/<ID>`.
- **Licence:** structured data is CC0.
- **Not on that page:** whether QIDs are permanent.
- **What it means for us:** an optional `wikidata: Q…` field gives each concept a
  machine-readable identity outside our vault (SKOS `exactMatch`, schema.org `sameAs`). Many
  new AI models and benchmarks won't have one yet, so the field must stay optional.

### 1.8 AI-specific taxonomies and ontologies

- **Computer Science Ontology (CSO)** v3.4.1 added about 100 AI topics (LLMs, RAG,
  neurosymbolic AI). https://skm.kmi.open.ac.uk/computer-science-ontology-v3-4-1/. **Snippet.**
- **AI-KG** (ISWC 2020) is a knowledge graph made automatically from about 820k AI papers. It
  has 5 entity types and 27 relations, and was built with DyGIE++ and the CSO classifier.
  https://scholkg.kmi.open.ac.uk/downloads/ISWC_2020_AIKG.pdf. **Snippet.**
  Its successor CS-KG 2.0 has about 25M entities. **Snippet.**
- **Artificial Intelligence Ontology (AIO):**
  - **Fetched** (arXiv abstract page, https://arxiv.org/abs/2404.03044): six top branches
    (Networks, Layers, Functions, LLMs, Preprocessing, Bias), kept on GitHub
    (berkeleybop/artificial-intelligence-ontology) and BioPortal.
  - **Not on that page:** its size, the licence of the ontology itself, or its format.
- **Papers with Code** (tasks, methods, datasets, benchmarks): `paperswithcode.com/about` now
  redirects (HTTP 302) to `huggingface.co/papers/trending`. **Fetched, redirect only.** The
  target page was not opened. So it is no longer a live taxonomy to lean on.
- **What it means for us:** no AI taxonomy is both current and the right size for a
  catalog of talk-level claims. CSO and AIO are topic or architecture trees, and AI-KG's types
  follow SciERC. Borrow the *type names* from SciERC and TDMSci, and keep an optional
  `wikidata` field for identity. Don't import any of these ontologies.

---

## 2. Extraction

### 2.1 spaCy EntityRuler: glossary and alias matching

- **Source:** https://spacy.io/api/entityruler. **Fetched.**
- **Patterns:** each pattern is `{"label", "pattern"}`.
  - A phrase pattern is a string, matched exactly;
  - a token pattern is a list of token attributes;
  - a pattern can carry an `id`, listed through `ent_ids`.
- **Matching:** `phrase_matcher_attr: "LOWER"` matches without regard to case.
- **Overlaps:** "longer patterns take priority"; on equal length the earlier one wins.
- **Overriding the model:** `overwrite_ents` (default `False`) lets rule matches replace
  entities the model found.
- It "can be combined with the statistical EntityRecognizer to boost accuracy".
- **Not on that page:** whether the ruler should run before or after `ner`.
- **What it means for us:** the alias-to-id matching with "longest match wins" is exactly what
  we need. We don't need the rest of spaCy for it.

### 2.2 FlashText

- **Source:** https://github.com/vi3k6i5/flashtext. **Fetched.**
- **How it works:** "a custom algorithm based on Aho-Corasick algorithm and Trie Dictionary".
  `add_keyword(alias, clean_name)` maps each alias to one name.
- **Spans:** `extract_keywords(..., span_info=True)` returns `(name, start, end)`.
- **Case:** case-insensitive by default; `case_sensitive=True` turns that off.
- **Not on that page:** a release date or whether it is still maintained. The Releases section
  is empty and there are 59 open issues.
- **What it means for us:** a trie over aliases is the standard fast method. For a few hundred
  concepts over short claim sentences, a plain regex alternation (longest alias first, with
  word boundaries) in our own Python is just as good. It adds no dependency, which matters
  because the checker needs only `pyyaml`.

### 2.3 GLiNER: small zero-shot NER with labels we choose

- **Source:** https://github.com/urchade/GLiNER. **Fetched.**
- **How it works:** labels are given as plain strings when you call it, e.g.
  `predict_entities(text, labels, threshold=0.5)`.
- **Scale:** the bi-encoder variant handles "100+" types, the uni-encoder about 50.
- **Hardware:** it runs on a CPU, with INT8 and ONNX export.
- **Licences** (https://huggingface.co/urchade/gliner_medium-v2.1, **fetched**): the v2 and
  v2.1 models are Apache-2.0. The v0 and v1 models (e.g. `gliner_base`, `gliner_small-v1`) are
  CC-BY-NC-4.0, i.e. non-commercial.
- **What it means for us:** a cheap local second opinion that can find *new* concepts without a
  glossary. Use only v2.x models.

### 2.4 spaCy statistical NER and EntityLinker

- **Source:** https://spacy.io/api/entitylinker. **Fetched.**
- **What it does:** links mentions to knowledge-base ids (`ent_kb_id_`).
  - **Candidates:** `get_candidates` looks up exact, case-dependent aliases.
  - **Choosing among them:** a trained model picks the right candidate from the local context,
    and `NIL` means no candidate fits.
  - **Training:** it needs it (`initialize` needs at least one `Example`).
- **What it means for us:** the "aliases give candidates, context picks one" split is the
  standard entity-linking shape. Training our own linker is not worth it at our size.

### 2.5 LLM extraction with a fixed label set (spacy-llm)

- **Source:** https://spacy.io/api/large-language-models. **Fetched.**
- **`spacy.NER.v3`:**
  - takes a fixed `labels` list plus `label_definitions`, a description of what counts, and
    few-shot `examples` that include negative ones (`is_entity`, `reason`);
  - the LLM returns strings, not offsets, so the strings are matched back to the text
    (`alignment_mode` strict/contract/expand, `case_sensitive_matching` default false).
- **`spacy.EntityLinker.v1`:**
  - entities must already be found;
  - a `CandidateSelector` puts the `top_n` (default 5) candidates from a knowledge base, with
    their descriptions, into the prompt, and the LLM picks one.
- **What it means for us:** two practices to copy.
  1. The model returns the exact surface text and a script locates it. Never trust offsets
     from a model.
  2. Linking goes as "here are the five candidates from our glossary; pick one or say none".

### 2.6 LLM entity linking in research

- **Sources:** EntGPT (https://arxiv.org/pdf/2402.06738), ChatEL
  (https://arxiv.org/html/2402.14858v1) and LELA (https://arxiv.org/html/2601.05192).
  **Snippet** only for all three.
- **The shared pattern:** make candidates from the knowledge base, then have the LLM choose
  among them, multiple-choice style.
  - ChatEL reports a mean F1 of 0.795 over ten datasets, against 0.773 for the previous best
    (snippet).
  - LELA targets domain-specific knowledge bases with no fine-tuning (snippet).
- **What it means for us:** agrees with 2.5. Glossary candidates (alias hits plus
  nearest-by-embedding) go into the read step, and the model chooses.

### 2.7 What practitioners combine (synthesis, not one source)

- **The pattern across 2.1–2.6:**
  1. a cheap exact matcher over a curated list of aliases, for precision and repeatable runs;
  2. a model for what the list misses (statistical, zero-shot or LLM);
  3. a linking step that chooses among candidates from the list.
- **New concepts:** in the spacy-llm and EntityLinker designs, a mention with no matching
  candidate comes out as NIL. A person then decides whether it is a new entry.
- **For us:** that is the existing `state: proposed` → accepted flow the catalog already uses
  for questions.

---

## 3. Display

### 3.1 displaCy's entity markup

- **Source:** spaCy's `displacy/templates.py`
  (https://raw.githubusercontent.com/explosion/spaCy/master/spacy/displacy/templates.py).
  **Fetched.**
- **Markup:** each entity is a `<mark class="entity" style="background: {bg}; …">` that holds
  the text and then a `<span>` with the `{label}` and an optional knowledge-base link
  (`TPL_KB_LINK`, `<a … href="{kb_url}">{kb_id}</a>`).
- **Options** (https://spacy.io/usage/visualizers, **fetched**): `colors` (a colour per label)
  and `ents` (which labels to show). Custom labels need their own colour.
- **What it means for us:** the look the owner means is a tinted background plus a small
  uppercase type label after the text, with one colour per type. In our case the link is the
  mark itself.

### 3.2 Link the first mention, not every one

- **Source:** Wikipedia Manual of Style, Linking
  (https://en.wikipedia.org/wiki/Wikipedia:Manual_of_Style/Linking). **Fetched, part.**
- **The rule:** "Link a term at most once per major section, at first occurrence". Overlinking
  is "an excessive number of links, making it difficult to identify those likely to aid a
  reader's understanding".
- **What it means for us:** mark and link the first mention per page or section. Leave later
  ones plain, or mark them without a link.

### 3.3 Quartz v5.3.1: plugins and components

- **Source:** the Quartz checkout at tag v5.3.1 (`build/quartz/docs/advanced/making plugins.md`,
  `creating components.md`, `plugin manifest.md`, `docs/cli/plugin.md`, `docs/features/*`).
  **Local.** `creating components.md` was read in part (lines 20 to 159), and
  `plugin manifest.md` was searched, not read in full.
- **One package can hold several plugin kinds.** The manifest's `category` can be an array, for
  example `["transformer", "component"]`. Components are imported from the package's
  `./components` export. A transformer that reads `file.data.links` must use `htmlPlugins`
  with an order above 60.
- **Plugins are separate packages.**
  - Each is its own repository with a prebuilt `dist/` and a `quartz` manifest in
    `package.json`.
  - A local folder can be added with `npx quartz plugin add ./path`; it is symlinked into
    `.quartz/plugins/` and built on install when it has no `dist/`.
  - Imports come only from `@quartz-community/types` / `utils`, never from Quartz itself.
- **A transformer has several hooks:** `textTransform` (text before parsing),
  `markdownPlugins` (remark), `htmlPlugins` (rehype), `renderTransforms` (5.2+: `before` /
  `after` transforms at render time, when `allFiles` is known) and `externalResources`
  (CSS/JS).
  - Built-in frontmatter parsing runs at order 0, and link processing (which sets
    `file.data.links`) at order 60.
- **The Obsidian parser takes over Markdown.** From the Obsidian compatibility page: the
  default `preset: "legacy"` of ObsidianFlavoredMarkdown "parses with Obsidian's own parser.
  This replaces the Markdown parser, so other plugins' syntax extensions are not used".
  - **What follows:** a custom inline syntax such as `{GPT-4|model}` handled by a remark
    extension would not be parsed under our current config. Plain `[[wikilinks]]` are safe.
- **Components:** a component is a constructor that returns a Preact `QuartzComponent`.
  - **Props:** `fileData`, `allFiles`, `cfg`, `tree` and more.
  - **Behaviour:** `.css` sits in the `quartz-base` cascade layer, and the site's `custom.scss`
    overrides it. Browser code goes in `.beforeDOMLoaded` / `.afterDOMLoaded`, listening for
    the `nav` event.
- **Popovers are hover cards already.** "When you hover over a link in Quartz, there is a popup
  of a page preview", for `a.internal` links. A link to an alias page shows the page it
  redirects to (`docs/features/popover previews.md`).
- **Tags:**
  - tag pages are made per tag, *and per level* of a nested tag (`plugin/emitter`), plus a
    `/tags` index (`docs/features/folder and tag listings.md`);
  - folder pages are made for every folder and subfolder.
- **Aliases** (`docs/plugins/AliasRedirects.md`):
  - frontmatter `aliases` become redirect pages;
  - "An alias that is another page's address (or the page's own) is skipped with a warning".
- **Styles:** a site's own stylesheet is `quartz/styles/custom.scss`, unlayered, so it wins
  over plugin CSS.

### 3.4 What Quartz writes for an internal link (checked in our built site)

- **Source:** `build/site/public/index.html`. **Local.**
- **What it writes:**
  `<a href="./questions/q-what-counts-as-eval" class="internal internal-link" data-slug="questions/q-what-counts-as-eval">`.
- **What it means for us:** the target's whole path is on every link as `data-slug`. So CSS
  can style links by the folder they point into: `a.internal[data-slug^="concepts/model/"]`.
  It needs no plugin.
- **Where links appear (checked on `questions/q-what-counts-as-eval.html`):**
  - links in the page body carry `class="internal internal-link"` inside
    `<article class="popover-hint">`;
  - backlinks links carry only `class="internal"`;
  - the explorer and graph sit outside the article.
- **So:** a selector scoped as `article a.internal-link` styles only links in the body.

### 3.5 Obsidian

- **Properties** (https://obsidian.md/help/Editing+and+formatting/Properties, **fetched**):
  - `tags`, `aliases` and `cssclasses` are the default list properties;
  - the singular forms are deprecated (1.4) and dropped as defaults in 1.9;
  - **not on that page:** how aliases behave when linking (it points to a separate Aliases
    page).
- **Link attributes:** internal links in reading view carry `data-href` with the link target,
  and editing view uses `.cm-hmd-internal-link`. **Snippet** (forum posts, e.g.
  https://forum.obsidian.md/t/styling-internal-links-with-css/26796). A CSS selector built on
  them must be tried in the real vault before it is relied on.
- **Supercharged Links** (https://github.com/mdelobelle/obsidian_supercharged_links,
  **fetched**):
  - adds `data-link-*` attributes from the *target* note's frontmatter and tags, so a CSS
    snippet can colour links by the target's `type`;
  - works in live preview, source view, reading mode and the file browser;
  - its demos are marked "somewhat outdated".
- **Virtual Linker** (https://github.com/vschroeter/obsidian-virtual-linker, **fetched**):
  - shows links wherever text matches another note's title or alias, *without changing the
    file*;
  - case-insensitive by default, but words that are 75% or more capitals match by case;
  - can be limited to one folder;
  - works "in edit mode and read mode";
  - these links don't show in the graph or in backlinks.
- **What it means for us:** with no plugins, the reader sees plain internal links (and
  Obsidian's Page Preview on hover). Both plugins are optional extras for the owner's own
  Obsidian. The repo must not depend on them.

---

## 4. Risks (sources and checks)

- **Short and ambiguous aliases.** Virtual Linker handles them with case-sensitive matching for
  mostly-capital words (fetched, 3.5). EntityRuler handles them with longest-match-wins
  (fetched, 2.1). spacy-llm uses negative few-shot examples (fetched, 2.5). Our own examples of
  the risk: "o1", "R1", "Go", "Claude" (a model, or a person's first name), "Gemini",
  "Llama", "agent", "AI".
- **Leak scan gap (local, `site.py`).**
  - `private_markers` only uses a private note's id and its
    `question`/`title`/`statement`/`name`, and only when that value is at least 12 characters.
  - A private concept named "Acme" (4 characters), or any alias, would not be in the scan.
- **Links in frontmatter are not checked (local, `check.py`).**
  - The checker's `wikilinks` rule reads only the note *body*, so a `[[link]]` inside frontmatter
    is never checked.
  - `question` and `statement` are frontmatter. `generate.py` copies them into generated lists
    (`[[claim-id]] {statement}`, the theme reading order, the index table). `site.py` turns them
    into the page `title`.
  - So link markup written inside those fields would show raw in page titles, the search index,
    mermaid labels and cards, and would escape the link check.
- **The vault reader refuses new folders (local, `vault.py`).**
  - `KIND_DIRS` has no `concepts`, and `kind_for` rejects any folder not listed.
  - `ROOT_PAGES` is a fixed set.
  - A `concepts/` folder and a `glossary.md` page both need code changes before the checker
    accepts them.
