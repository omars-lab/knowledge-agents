# Concept tagging: check of the two research passes

Two researchers worked on the same question without seeing each other's work:

- **Researcher A:** `concepts-A-findings.md` and `concepts-A-design.md`, on branch `worktree-agent-adef8311dfee223a1`.
- **Researcher B:** `concepts-B-findings.md` and `concepts-B-design.md`, on branch `worktree-agent-a83aa97f06b793c0a`.

The question was how to mark key concepts in the catalog's question and claim text, the way
spaCy marks named entities. Each mark should link to a glossary entry, carry a type, and show on
the Quartz site and in Obsidian. This file sets the two passes side by side. It gives each row a
verdict and the evidence behind it. The design to build from is
[`concepts-design.md`](concepts-design.md).

**How each claim was checked.** I re-opened the sources behind the claims that decide things:

- **Web pages:** the SKOS reference, schema.org DefinedTerm, the SciERC paper (arXiv 1808.09602,
  ar5iv HTML) and Obsidian's Properties help page. All four were fetched on 2026-11-28.
- **Quartz:** the v5.3.1 checkout under `build/quartz` (git-ignored) and the built site under
  `build/site/public`.
- **Catalog code:** read from branch `phase1/vault` (`vault.py`, `check.py`, `generate.py`,
  `derive.py`, `site.py`, `quartz.config.yaml`, `docs/CATALOG.md`).

Verdict words:

- **confirmed:** I re-read the source and it says this.
- **confirmed in source:** the code says it, but no build has shown it working yet.
- **A** / **B:** the source supports that side.
- **flagged:** it rests on a search snippet, on memory, or on one researcher alone, and I could
  not settle it. It is kept, marked, and listed in the design's open guesses.

## 1. Where they agree

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 1.1 | spaCy's default labels (OntoNotes 5, 18 labels) do not fit AI concepts. They have no label for a model, method, benchmark or metric. | confirmed (both fetched spaCy `glossary.py`) | Both list the same 18 labels from the same file. |
| 1.2 | No standard set of AI entity labels exists, so we keep a short list of our own, mapped to OntoNotes and SciERC. | confirmed as far as both looked | Neither found one. AIO, Papers with Code and CSO are topic trees, not labels for spans of text. |
| 1.3 | SKOS gives the shape of a concept: one preferred label, other labels, hidden labels, a definition, and broader and related links. | confirmed | SKOS reference, fetched: S13 "prefLabel, altLabel and hiddenLabel are pairwise disjoint"; S14 "no more than one value of skos:prefLabel per language tag"; hiddenLabel is "used for text-based search but not displayed". |
| 1.4 | schema.org `DefinedTerm` / `DefinedTermSet` is the web version, for JSON-LD later. The mapping is name, alternateName, description, sameAs and termCode. | confirmed | schema.org/DefinedTerm, fetched: "A word, name, acronym, phrase, etc. with a formal definition". `sameAs` is a URL "that unambiguously indicates the item's identity". `termCode` and `inDefinedTermSet` are its own properties. |
| 1.5 | Wikidata ids are optional, and a person picks one. Many AI names have no id or several. | confirmed | A fetched a Wikidata search that returned three different items for "GPT-4". B fetched the Wikidata identifiers page (CC0, Q-numbers). |
| 1.6 | No link markup inside `question:` or `statement:`. Those strings feed page titles, generated lists, the index table, mermaid labels and the leak scan. | confirmed | `site.py` `site_text` makes the question or statement the page `title`. `generate.py` writes `[[claim-id]] {statement}` and `| [[q]] {question} |` rows. `check.py` `wikilinks` reads only `n.body`, so a link in frontmatter would never be checked. |
| 1.7 | Use exact words, never character offsets. This is the W3C TextQuoteSelector idea. | confirmed (both fetched the annotation model) | The Web Annotation model warns that position selectors break when the text changes. |
| 1.8 | A plain Python matcher over names, longest first, whole words only. No spaCy and no FlashText, since the checker needs only `pyyaml`. | confirmed | Both read the EntityRuler docs ("longer patterns take priority") and FlashText. `docs/CATALOG.md`: the vault commands "need only Python 3.11 and `pyyaml`". |
| 1.9 | The model already reading each passage confirms matches and proposes new concepts from the fixed type list. Proposals wait as `state: proposed`. | agreed shape (both fetched spacy-llm NER.v3 / EntityLinker.v1) | spacy-llm: the model returns strings that a script aligns to the text, and the linker picks from the top N candidates. **Caveat:** the ingest step and the review page do not exist on `phase1/vault` yet (see 4.3). |
| 1.10 | GLiNER is an optional extra, v2.x models only (Apache-2.0); v0 and v1 are non-commercial. | confirmed (each fetched a different v2.1 model card) | `gliner_multi-v2.1` (A) and `gliner_medium-v2.1` (B) both show Apache-2.0. |
| 1.11 | displaCy look: a tinted background per type plus a small upper-case label after the word. | confirmed (both fetched `displacy/templates.py` and the visualizers page) | `<mark class="entity" style="background: …">` then a label `<span>`. |
| 1.12 | Mark the first mention per page only. | confirmed | The Wikipedia linking guide says "at most once per major section". Our pages are one question or one claim, so once per page is the stricter version. |
| 1.13 | Phase 1 needs no Quartz plugin. Wikilinks get popovers, backlinks, the graph and tag pages for free. A plugin comes in phase 2. | confirmed | `enablePopovers: true`, `tag-page` and `alias-redirects` are all on in our `quartz.config.yaml`. |
| 1.14 | `data-slug` on every body link holds the target's full slug, folder included. | **confirmed in source and in the built site** | `links.ts` sets `node.properties["data-slug"] = full` (canonical slug). The built `questions/q-what-counts-as-eval.html` has `data-slug="questions/q-agent-reliability"` for a short `[[q-agent-reliability]]` link. |
| 1.15 | A custom stylesheet copied into `quartz/styles/custom.scss` is picked up. | **confirmed in source, not yet in a build** | `quartz/plugins/emitters/componentResources.ts` imports `../../styles/custom.scss` and appends it after the `quartz-base` layer. `quartz/cli/handlers.js` re-bundles with esbuild and the sass plugin on every `npx quartz build`, so a changed file is compiled each run. One gap: no build with a changed file has been run. |
| 1.16 | Obsidian needs no plugin for the basics: real links, backlinks, the graph, hover preview, alias suggestions. Plugins are optional extras only. | confirmed | Obsidian aliases help (A fetched). Virtual Linker and Supercharged Links READMEs (fetched). |
| 1.17 | The leak scan has a gap. `private_markers` skips values under 12 characters and never looks at aliases, so a short private concept name would slip through. | confirmed | `site.py`: `if len(value) >= 12:  # short titles would match ordinary words`. The keys read are only `question`, `title`, `statement` and `name`. |
| 1.18 | Concept aliases become public redirect pages. | confirmed (both read `AliasRedirects.md`) | "An alias that is another page's address … is skipped with a warning." |
| 1.19 | New code is needed in `vault.py` before any of this works. | confirmed | `KIND_DIRS` has no `concepts`, and `kind_for` reports any unknown folder as unreadable. `ROOT_PAGES` is a fixed set. |
| 1.20 | Speakers are not concepts. A speaker mention links to the speaker note. | confirmed (design agreement) | Both say so. They split on people who are *not* speakers (see 2.6). |

## 2. Where they differ

| # | Point | A says | B says | Verdict | Evidence |
|---|---|---|---|---|---|
| 2.1 | **How mentions are kept** | Worked out at build time by matching the text. The note keeps only `concepts_add: [{id, text}]` and `concepts_skip: [id]`. A generated "Concepts" line of real links goes in the body. | Stored in frontmatter as `concepts: [{id, text}]`, written by the ingest model, which confirms each match. | **A, with B's `{id, text}` shape for the additions.** No source decides it, so this is a design call. | (1) Accepting a new concept: under A every old note picks it up on the next `vault-build`; under B every old claim needs another model pass. (2) Complete lists: under B nothing forces the list to cover what the sentence says (`mention-text` only proves each `text` is there); under A the checker recomputes the list and fails when it is stale (`generated-stale`). (3) Wrong automatic matches: A has exact case, an `ambiguous` list and `concepts_skip`; B has the model judging each hit, which is better per hit but runs only at ingest, and the 12 hand-written questions never go through ingest. (4) Both can be recomputed with only `pyyaml`. (5) Obsidian: a list of `{id, text}` objects in frontmatter is not a link (Obsidian's Properties help says links in properties must be quoted strings), so B still needs links written in the body for backlinks to work. **Cost to switch:** cheap now (12 questions, no claims yet), costly once ingest has written claims. |
| 2.2 | **Default case rule** | Exact case unless `match_case: any`. | Ignore case unless `case_sensitive: true`. Short or mostly-capital names are forced to exact case. | **A's default**, plus B's short-name rule turned around: `any` is refused for short or capitals names. No source decides it. | Sources only show that tools *default* to ignoring case (FlashText, spacy-llm, Virtual Linker), and that this causes collisions ("Gemini", "Claude", "Llama"). Exact case fails safe, missing a mention rather than marking a wrong one. |
| 2.3 | **Name field** | `label` | `name` | **B** | `site.py` `site_text` already titles a page from `question`, `name` or `statement`, and `private_markers` reads `name`. Speakers already use `name`. With `name`, both work with no code change. SKOS prefLabel and schema.org `name` map either way. |
| 2.4 | **Hidden-label field** | `hidden_aliases` | `match` | **A** (clearer word). Either maps to SKOS hiddenLabel. | SKOS: hiddenLabel is for search, not display. |
| 2.5 | **SKOS rule on `related`** | `broader` and `related` never name the same concept (direct links only). | `related` must not join concepts already linked through broader at any depth (S27). | **B** | SKOS S27, fetched: "skos:related is disjoint with the property skos:broaderTransitive". Also 8.6.4: related "is **not** a transitive property". |
| 2.6 | **Type list** | model, org, product, method, benchmark, metric, term, hardware, policy. No `person`. | model, org, person, method, benchmark, metric, task, tool, idea. | **Merged:** model, org, product, method, task, benchmark, metric, hardware, policy, term. `person` is left to the owner (see the design). | `task`: SciERC has Task (fetched, ar5iv Appendix A: "applications, problems to solve, systems to build"). TDMSci, B's second source, is **snippet only**. `product` vs `tool` name the same bucket, and A's covers apps and services too. `hardware` and `policy` are **A only**; their cost is low. `term` vs `idea` is the same catch-all (SciERC Other-ScientificTerm, which the paper does not define). |
| 2.7 | **Where the type tag lives** | Added to `tags` in the site copy only. | Written into frontmatter by vault-build. | **A** | `generate.py` only ever writes the block between the two markers (`with_block`). Writing frontmatter would be a new kind of generated write, and `stale()` would have to compare it too. `site_text` already rewrites frontmatter for the site. |
| 2.8 | **How the site colours a mark by type** | One CSS rule per concept, by exact `data-slug`. | Concepts copied to `concepts/<type>/` in the site copy, so one rule per type matches by prefix. | **B** | `data-slug` holds the folder (1.14), so a prefix selector works. `markdownLinkResolution: shortest` in our config resolves `[[c-x]]` by file name. Not yet tried with a subfolder (an open guess in the design). |
| 2.9 | **CSS selector scope** | `a.internal[data-slug^="concepts/"]` | `article a.internal-link[data-slug^=…]` | **B** (A's also works today) | Built page: body links sit inside `<article class="popover-hint">` with `class="internal internal-link"`. Backlinks sit after `</article>` with `class="internal"` and **no** `data-slug`. The explorer is outside the article. So A's selector matches only body links too, but B's will not catch a future side panel that adds `data-slug`. |
| 2.10 | **Plugin order for the phase 2 transformer** | Above 60 in the component plan. "Before order 60" in the comparison table, which contradicts it. | Above 60, in `htmlPlugins`. | **B** (A contradicts itself) | `docs/advanced/plugin manifest.md`: "A transformer that reads `file.data.links` must do so in `htmlPlugins` … and have an order above 60." |
| 2.11 | **One plugin package for transformer and component** | Plans them as parts of one plugin and does not cite the manifest. | `"category": ["transformer", "component"]` | **B** | Manifest doc, line 79: "an array for a plugin that is several things at once (e.g. `["transformer", "component"]`)". It also warns that such a plugin should have no `default` export. |
| 2.12 | **Colour in Obsidian** | A CSS snippet on `data-href` that starts with `c-` (from memory). | The Supercharged Links plugin puts the target's `type` on the link, plus a snippet. | **Both flagged.** A's rests on memory; B's selectors come from forum posts (snippet). The plugin itself was fetched. | Only `data-href` colours by "is a concept"; colouring by type needs Supercharged Links. Try in the real vault. |
| 2.13 | **Case rule for Virtual Linker** | Case-insensitive by default. | The same, except words that are 75% or more capitals match by case. | **B adds detail.** Both fetched the README. | Not decisive. Virtual Linker is optional. |

## 3. What only one found

| # | Finding | Who | Verdict | Evidence |
|---|---|---|---|---|
| 3.1 | On the site a question or claim page shows its own sentence only as the title, so with no change it would carry **no marks**. The fix is to repeat the sentence, with marks, as the first body paragraph. | B | **confirmed** | `site_text` sets `title` from `question`/`statement` and drops a first body line equal to `# <title>`. Every question note starts with that heading. |
| 3.2 | `index.md`'s generated table puts question text in table cells. A `[[c-x\|text]]` link there breaks the table, because the `\|` ends the cell. | neither (found while checking) | **flagged, likely** | `generate.py` `index_block` writes `\| [[q]] {question} \|`. Cheap test in the design. |
| 3.3 | The glossary page would not reach the site. `copy_public` copies only `SITE_PAGES = ("index.md",)`, so `glossary.md` must be added there. B's "copied as is" is wrong as written. | neither | **confirmed** | `site.py`, `SITE_PAGES` and `copy_public`. |
| 3.4 | Only public questions, themes and `index.md` get a generated block today. A Concepts block on claims, and "Mentioned in" on concepts, are new block kinds in `expected_texts`. | neither, said outright | **confirmed** | `generate.py` `expected_texts`. |
| 3.5 | The matcher must skip headings, code, links, mermaid and generated blocks. | A | **confirmed need** | Mermaid labels sit in a fenced block; the first heading repeats the title. |
| 3.6 | The `label-clash` rule must also cover speaker names, so one string never points at a concept and a speaker. | A | kept | Design call. |
| 3.7 | A list of everyday words ("agent", "model", "AI") kept out of aliases. | A (a stop list) and B (as advice) | kept as the `concept-stopword` rule | Design call. |
| 3.8 | A `catalog_concepts` Qdrant collection, for spotting near duplicates and offering candidates. | both, unchecked | **flagged** | No ingest module, and no Qdrant use, on `phase1/vault`. |
| 3.9 | Papers with Code shut down (July 2025) and redirects to Hugging Face. | A (snippet, sources of mixed quality); B (fetched the redirect only) | **flagged.** The redirect is confirmed; the date is snippet only. | Matters only for a one-off seed. |
| 3.10 | AIO branches and scope; CSO v3.4.1; AI-KG; Epoch AI fields. | A / B | **flagged** (snippets, except the AIO abstract, which B fetched) | None of them is used by the design. |
| 3.11 | SciERC's six types and 500 abstracts. | A (snippet), B (fetched) | **confirmed** | ar5iv Appendix A. Other-ScientificTerm has no definition there. |
| 3.12 | Obsidian does not render a link inside a sentence in a property. | A | **flagged, does not decide anything** | Obsidian's Properties help: links in text properties "must be surrounded with quotes" and Markdown is not rendered. It says nothing about a link inside a longer sentence. Inline markup is rejected for the reasons in 1.6 anyway. |
| 3.13 | A local plugin is added with `npx quartz plugin add ./path`, symlinked into `.quartz/plugins/` and pinned in `quartz.lock.json`. `npx quartz build` installs only missing *Git* plugins. | both read the doc; the second part is from this check | **confirmed in docs, not tried** | `docs/cli/plugin.md`, lines 10, 44-52 and 83. `site.py` overwrites the checkout's `quartz.config.yaml` each build, so the plugin entry must live in our copy, and `site.py` must run `plugin install --from-config` first. |
| 3.14 | Overwriting `custom.scss` makes the Quartz checkout dirty. `ensure_quartz` checks the tag with `git describe --tags --exact-match`, which ignores changes to the working tree. | neither | **confirmed in source** | `site.py` `ensure_quartz`. `quartz.config.yaml` is already overwritten the same way. |

## 4. Other things the check turned up

- **4.1 The vault branch as committed looks incomplete.** `derive.py` on `phase1/vault` imports
  `knowledge_agents.catalog.dates` and `.discussion` and reads `vault.research`. Neither module is
  in that branch's tree, and `vault.py` there has no `research`. `docs/CATALOG.md` describes both,
  so they probably exist uncommitted in the main checkout. The design builds on what the doc
  describes. Commit those files before the concept work starts on that branch.
- **4.2 `review.md`** is listed in `ROOT_PAGES` and in `docs/CATALOG.md`, but no such page is in
  the vault yet. Both designs put proposed concepts on it.
- **4.3 The ingest prepare, read and merge steps** that both designs extend are not on
  `phase1/vault`. Both researchers agree on how to extend them, but that agreement tells us
  nothing about code that does not exist yet. So the design puts concept extraction after ingest
  exists. Until then, concepts are written by hand.
