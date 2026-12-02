# Saying yes or no on a page, not in the chat

## What happened

The question organizer leaves suggestions (new questions, "answer this first" links, theme moves)
that wait for Omar's yes or no. Until now they sat as lines on `vault/review.md`, and the only way
to answer was to type each id into the chat. On 2026-12-02 eleven were waiting, and Omar asked
why there was no proper way to review them in the app: "this should be part of our user journey".

## What was tried and what the evidence showed

- **The chat.** It works, but each suggestion needs its id typed back, and the reasons and the
  effect of a yes are on another page. Eleven at once is a wall of text.
- **Quartz pages.** The site is built by Quartz, which swaps pages without a reload. A script inside
  a Quartz page runs once and stops working after the first click to another page. Writing the page
  as plain HTML after Quartz finishes avoids that, and the private-text scan still covers it, since
  it runs on the built output.
- **Page comments are already the way Omar talks to a page.** The comment server keeps each thread
  in the repo, and the watcher hands each new one to the session. So a button only has to leave a
  comment: no new server, no new storage, and the same path Claude already answers.
- **Script order.** The comment server adds its own script tag (the one carrying the token) at the
  end of the page, after the page's own script. Run at once, the page found no token and switched
  the buttons off. It now waits for `DOMContentLoaded`.

## What replaced it

`catalog/review_page.py` writes `decide.html`, served at `/decide`, into the **local** build only
(`site.py: add_local_pages`). The published site has no comment server, so the buttons could not
work there. The page lists every open suggestion and every proposed question or concept as a card:
what it is, why, what a yes does, what a no does, a note box, and Yes and No buttons. A click posts
a comment anchored on the card (`data-comment-id="suggestion-s-006"`). On reload, a card that has
an open answer shows "You said yes. Waiting for Claude", or Claude's reply.

Claude then runs `make organize-accept` or `organize-decline` for that id, rebuilds, replies on the
card with the commit, and closes the thread. The rule stays the same: nothing is accepted without
Omar's yes for that one id.

Checked on 2026-12-02: 11 cards, at desktop and narrow widths with no sideways scroll, and one test
post (marked `[enable check]`, then dismissed) went from the page to the comment server, to the
watcher, and back to the card.
