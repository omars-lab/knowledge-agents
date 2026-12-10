---
name: research-questions
description: Find how much each public catalog question is asked, discussed and answered on the open web (Hacker News, arXiv, YouTube), store the links in vault/research/, and put the counts on the question pages and into the rank. Use when asked how often a question comes up online, who is discussing it, to research or refresh one question or all of them, or to update the "At a glance" box.
user_invocable: true
---

# Research how much a question is discussed

`/research-questions <question id>` or `/research-questions all`.

The goal this serves is `.claude/goals/question-pages.md`: a question page shows at a glance how
much the question matters, who discusses it and where, and the rank uses those numbers.

Scripts fetch, count and write. The `discussion-judge` agent only labels each search result:
asks, discusses, answers or unrelated. Numbers never come from a model.

## Scripts — when to use each

| Script | What it does | When to reach for it | Command |
|---|---|---|---|
| `scripts/research.py fetch` | Searches each site with the question's `search_terms`, keeps the raw answers in `~/Library/Caches/knowledge-agents/research/<id>/raw/<date>/`, writes `batch.json` there. Refuses a private question | Step 2, for each question | `make research-fetch Q=<id>` (or `ALL=1`) |
| `scripts/research.py merge` | Reads `batch.json` and the judge's `answers.json`, refuses unknown or unlabelled candidates, writes `vault/research/<id>.yaml`, keeping the run it replaces (date, terms, each site's match count) under `runs` when that run is from an earlier day, so the page can say rising or falling | Step 4, after the judge | `make research-merge Q=<id>` (or `ALL=1`) |
| `catalog/discussion.py` | Reads and checks research files; used by `vault-check`, the rank and the page | Change the file's shape or rules | edit `src/knowledge_agents/catalog/discussion.py` |
| `catalog/generate.py` (`glance_block`, `web_block`) | Writes "At a glance" and "Where it's discussed on the web" on each question | Change what the page shows | edit, then `make vault-build` |

## Steps

1. **Search terms.** Each question needs `search_terms:` in its front matter: 2 to 4 short phrases
   people would actually type ("llm evals", "benchmark contamination"), not the question's full
   sentence. If missing, write them on the question note; Omar can correct them there.
2. **Fetch.** `make research-fetch Q=<id>`. Read the `ev=site_done` lines. A site that failed
   is stored as `couldnt_check` with its reason, never as 0. Reddit and X are not searched
   and show under "Not searched": Reddit refuses anonymous search and its API needs a registered
   app, which Omar chose not to set up (2026-12-10; the API version is in PR #82); X has no open
   search.
3. **Judge.** Start one `discussion-judge` agent per question with the batch path
   (`~/Library/Caches/knowledge-agents/research/<id>/batch.json`). Several questions can run in
   parallel.
4. **Merge.** `make research-merge Q=<id>`. It refuses answers that name a link not in the
   batch, or leave one unlabelled.
5. **Look before running them all.** On the first question of a run, read the kept links in
   `vault/research/<id>.yaml`. If most are off-topic, fix the search terms and go back to step 2.
6. **Build and check.** `make vault-build`, `make vault-check`, then `make site-build` and look
   at the question page.
7. **Commit** the research files and the question notes by name.

## Rules

- Only public questions are ever searched. A private id is refused by the script and by the checker.
- The User-Agent is generic: no name, email or repo goes out.
- Store little of other people's text: the link, the site, the date, the counts and a short title.
- The rank's web factor is `log2(1 + relevant links)`, capped at 4, plus 1 if a link is from the
  year before the research date. It is measured from the research date, so rebuilding never
  changes a rank by itself. See `src/knowledge_agents/catalog/rank.py`.

## Gotchas

- arXiv answers only over https and redirects; the script uses `https://export.arxiv.org`.
- arXiv puts the machine on a cooldown after a burst: new searches get HTTP 429 while searches
  it already answered still return 200. The script waits 3.5 s between arXiv calls so a run never
  starts one, but waiting cannot end a cooldown already running. Judge what came back whole, fetch
  the refused questions again once a new search returns 200, and judge those again (a fetch
  renumbers the candidates). See `docs/issues/arxiv-cooldown.md`.
- YouTube search through `yt-dlp --flat-playlist` gives views and channel but no upload date, so
  YouTube links have no date and don't count toward "first seen" and "last seen".
- Hacker News counts are stories only (`tags=story`); `found` is Algolia's total match count for
  the best term, which is a rough size of the conversation, not the relevant count.
