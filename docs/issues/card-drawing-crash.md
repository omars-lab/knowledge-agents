# Drawing every card: one Chrome crash threw away the whole set

## What happened (2026-12-02)

`make cards` drew each card at three sizes with one headless Chrome run per picture, one after
another, and deleted everything it had drawn if any picture failed. With 288 claims that is 864
Chrome runs, about 9 seconds each: over two hours.

Six minutes in, Chrome exited with code 2 on `v-36OBX5lQjGc-05` at 1600x900. Its error was about
Chrome itself, not the card: it tried to install its default Gmail web app, failed, and its
"teardown watchdog" killed it while closing. The cards before it had drawn fine. The script then
deleted all of them.

## What changed

- **A failed draw is tried once more** (`ev=draw_retry`). Only a second failure stops the run.
- **A failure deletes only that card**, plus the manifest, so a half run never reads as a full
  set. Cards already drawn stay.
- **Unchanged cards are not drawn again.** A size whose saved page matches the page it would
  draw now, and whose PNG is there at the right size, is reused (`ev=card_reused`). After the
  first full run only new or changed cards cost Chrome time. The page is saved only after its PNG
  is drawn and checked, so a reused PNG always matches its page.
- **Four cards are drawn at a time** (`CARD_WORKERS`, default 4).
- Folders of cards no longer in the set are deleted, so a removed claim's card does not linger.

The privacy check on each card's text still runs every time, before anything of that card is
written, reused or not.
