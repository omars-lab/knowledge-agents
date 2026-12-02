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

## The crash came back, and what it really was

With those changes the next full run still stopped: four cards of one video failed twice in a
row, each with exit 2. Their output showed the PNG **was** written ("105346 bytes written to
file ...") and the page's fit mark was printed; Chrome then hung while closing and its own
watchdog killed it. Turning off Chrome's background work (first-run setup, component updates,
sync, extensions; `QUIET_FLAGS` in `cards.py`) did not stop it on Chrome 158.

So a draw now counts when Chrome exits non-zero **only if** all of these hold: Chrome says the
bytes were written, the page's fit mark came back, and the PNG on disk is exactly the size asked
for. Each such draw logs `ev=draw_teardown_crash`, so the count stays visible
(`grep -c ev=draw_teardown_crash`). A crash with a missing or wrong-size PNG is still a failure.
Each draw also gets its own throwaway Chrome profile, so parallel runs don't share one.

## A failed card left the whole run waiting forever

On 2026-12-02 one draw (`v-T9Y5-rngOLg-03`) ran past the 60-second limit and failed. The run then
printed nothing for 40 minutes at 0% CPU. A stack sample showed the main thread waiting on a lock.

The cause: on the first failure the loop called `pool.shutdown(cancel_futures=True)` while still
inside `as_completed`. Cards dropped from the queue that way never report back to
`as_completed`, so it waits for them forever. Now the loop just stops (`break`) and the pool is
shut down in `finally`: cards already drawing finish, the rest never start, and the run fails
at once with no manifest. `test_a_failed_card_with_cards_still_queued_ends_the_run` hangs on the
old code and passes on the new.
