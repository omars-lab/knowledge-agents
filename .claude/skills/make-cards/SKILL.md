---
name: make-cards
description: Draw one shareable card per public claim in the question catalog (the question, the paraphrased answer and its stance, who said it, and the moment in the video) as PNGs at 1080x1350, 1200x1200 and 1600x900 with alt text, and add a Cards page to the catalog site. Use when asked for cards, images, or something to post for a claim or question, or before a site build that should show the cards.
user_invocable: true
---

# Make cards

`/make-cards` turns claims into pictures someone can post, each pointing back to the second of
the video it comes from. This is step 5 of `docs/plans/question-catalog.md`.

Cards are built from **public notes only**: a private claim, or one that answers only private
questions, gets no card (logged as `ev=card_skipped`). The PNGs are build output in
`build/cards/` and are never committed.

## Scripts — when to use each

| Script | What it does | When to reach for it | Command |
|---|---|---|---|
| `scripts/cards.py build` | For each card and size writes `build/cards/<claim>/<W>x<H>.html` and `.png` with headless Chrome, then `build/cards/manifest.json` (id, question, alt text, link, files). Draws 4 cards at a time (`CARD_WORKERS`), reuses a size whose page is unchanged (`ev=card_reused`), and tries a failed Chrome draw once more (`ev=draw_retry`). Stops if a card holds private text, its text does not fit even at the smallest type, a PNG is not the exact size, or Chrome fails twice or hangs past 60 s; it deletes that card and the manifest, and keeps the cards already drawn for the next run. See `docs/issues/card-drawing-crash.md` | After claims change, before a site build that should show the cards | `make cards` (`ONLY="v-abc-01 v-abc-02"` for some) |
| `catalog/cards.py` | Which claims get a card and what it says (`card_for`), the HTML for one size (`card_html`), the alt text, and the site's Cards page (`gallery_markdown`) | Change the card's look, wording or fields | edit, with `tst/unit/catalog/test_cards.py` |
| `catalog/leaks.py` | The private-text scan shared with the site build: each private note's id and title, home paths, personal emails, NotePlan paths | Change what counts as private | edit; both the cards and the site use it |
| `publish-hub/scripts/site.py` (`copy_cards`) | When `build/cards/manifest.json` exists, copies the square PNGs of still-public claims into the site and writes the `cards` page | Runs inside `make site-build` | `make site-build` |

## Steps

1. `make vault-check` must be clean.
2. `make cards`. Read the last line, `ev=cards_built cards=N pngs=M skipped=K`, and every
   `ev=card_skipped` line.
3. Look at a few PNGs (Read them) at each size: the text fits, nothing private shows, the
   speaker line is right.
4. `make site-build` to put the Cards page on the site; it says `ev=site_cards cards=N`.

## What a card shows

- The question (public only), and the stance as a chip: Agrees, Disagrees, Adds nuance.
- The claim's statement, in our words. Never a transcript line.
- The speaker's name and one-line role, or "Speaker not named"; the channel.
- "At m:ss in “video title”" and the short video link at that second.

The type shrinks to fit, down to 60% of its starting size; a statement that still does not fit
stops the build and names the claim, so shorten that claim rather than the card.
Alt text says the same in one sentence, for the site and for posting.
