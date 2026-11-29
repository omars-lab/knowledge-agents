# The catalog vault

Open this folder in Obsidian as a vault. Every note is markdown with YAML frontmatter; the
frontmatter is the data and the body is written for a reader.

| Folder | One note per |
|---|---|
| `questions/` | key question (the index of the catalog) |
| `themes/` | group of questions, with a reading order |
| `claims/` | piece of knowledge from a source, answering one or more questions |
| `sources/videos/` | YouTube video |
| `sources/notes/` | NotePlan note cleared for sharing |
| `speakers/` | person who speaks in a source |
| `private/` | anything not yet cleared to publish; same layout, never committed, never on the site |

Sections between the `catalog:generated` markers are written by `make vault-build`. Don't edit them.
`make vault-check` checks every rule. The formats and rules are in `docs/CATALOG.md` in the repo.
