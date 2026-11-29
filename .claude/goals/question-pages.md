# Goal: a question page tells you how much the question matters

Written 2026-11-28 from what Omar asked for. Check each new piece of work against this list.

## What a reader should get from one question page, in a few seconds

- **How important it is.** The page opens with a short "at a glance" box. It shows the rank
  score and its reasons: how many questions depend on it, how many separate people answer it,
  how contested it is, and how much it is discussed.
- **Who is discussing it.** Two groups:
  - the speakers in our own sources who raise or answer it;
  - where it comes up on the open web: which sites (Hacker News, Reddit, arXiv, YouTube), which
    channels, forums or subreddits, and a handful of the strongest links.
- **How much, and how recent.** The number of times it was raised or discussed on each site, the
  first and the last time it was seen, and the date we last checked.
- **Where it was asked, as opposed to discussed or answered.** A link is labelled by what it
  does: asks the question, discusses it, or answers it.
- **What is not known.** A site we could not search says "couldn't check", never 0. A question
  nobody has researched yet says so.

## The numbers shape the whole experience

- The rank uses the discussion numbers, so the home page's top list, each theme's reading order
  and anything else sorted by rank put the most discussed questions higher.
- The connections page (`/flow`) stays sorted by how many questions depend on each one, because
  that is what Omar asked for there.
- Every number shown can be traced to a stored link and the date it was fetched. Numbers come from
  the search results, never from a model's guess.

## Researching a question is a repeatable skill

- One command researches one question or all of them, and can be re-run to refresh the numbers.
- The search terms for each question are written down on the question, so they can be read and
  corrected.
- A model only judges whether each search result is really about the question, and whether it
  asks, discusses or answers it. Scripts fetch, count and write.
- Only public questions are ever sent to outside sites.

## Not yet covered (later)

- X (Twitter) has no open search, so it is left out and the page says so.
- Trends over time (rising or falling) need several research runs stored side by side.
