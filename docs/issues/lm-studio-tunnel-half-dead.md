# The LM Studio tunnel can go half-dead and hang `batch-prepare`

## What happened (2026-12-01)

`make batch-prepare` hung for over ten minutes on its second embedding call. The ssh process
behind `make lm-studio-tunnel` was still running, so nothing looked wrong. `curl localhost:1234`
from the laptop timed out, while the same curl on the Studio answered at once: the connection had
died under ssh (a network change or a sleep), and ssh had not noticed.

## Why

The tunnel's ssh had no keepalive. Without one, ssh only finds out the link is gone when TCP gives
up, which can take many minutes. Meanwhile the forwarded port accepts connections and sends them
nowhere.

## What changed

`make lm-studio-tunnel` now passes `-o ServerAliveInterval=15 -o ServerAliveCountMax=3`. ssh sends
a check every 15 seconds and exits after three go unanswered, so a dead tunnel ends within about
45 seconds. Since the target runs in the background, its exit shows up as the task ending, and the
fix is to run it again.
