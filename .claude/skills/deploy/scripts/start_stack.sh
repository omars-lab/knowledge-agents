#!/usr/bin/env bash
# Start the compose stack one service at a time, each under a time limit, and log every step.
#
# Why: one `docker compose up -d` for the whole stack froze the Mac Studio's Docker daemon twice
# (2026-11-29 and 2026-11-30) with containers stuck at "Created" and no error. Started one by one,
# the service that hangs is named in the log and the run stops there instead of waiting forever.
#
# Usage (from the repo root; `make start` and `make deploy` call it):
#   .claude/skills/deploy/scripts/start_stack.sh
#   ONLY="postgres neo4j qdrant claude-agent" .claude/skills/deploy/scripts/start_stack.sh
#   SKIP="tidy-mcp" .claude/skills/deploy/scripts/start_stack.sh
#
# Settings (env): ONLY, SKIP (space-separated service names), UP_TIMEOUT (seconds for one
# `up`, default 90), READY_TIMEOUT (seconds to wait for running/healthy, default 240),
# PROBE=0 to skip the throwaway-container check.
# Log: build/logs/start-stack.log, one `ev=` line per step.
# Exit: 0 all up; 2 Docker not answering; 3 a start hung; 4 a service never got ready.
set -uo pipefail

UP_TIMEOUT="${UP_TIMEOUT:-90}"
READY_TIMEOUT="${READY_TIMEOUT:-240}"
PROBE="${PROBE:-1}"
LOG_DIR="build/logs"
LOG="$LOG_DIR/start-stack.log"
mkdir -p "$LOG_DIR"

# Order: what the agent and its evals need first, observability next, the services that were
# stuck in both incidents last. Anything compose has that is not listed runs after these.
ORDER="loki postgres neo4j qdrant claude-agent chat
langfuse-clickhouse langfuse-redis langfuse-minio langfuse-create-bucket langfuse-worker langfuse
prometheus grafana neo4j-graph-builder tidy-mcp"
# One-shot test runner: never part of a stack start.
ALWAYS_SKIP="test"

log() {
  local line
  line="$(date -u +%Y-%m-%dT%H:%M:%SZ) pid=$$ $*"
  echo "$line" | tee -a "$LOG"
}

# Run a command, killing it after N seconds (macOS has no `timeout`). Exit 142 means it timed out.
limit() {
  local secs=$1
  shift
  perl -e 'alarm shift; exec @ARGV or die "exec: $!"' "$secs" "$@"
}

contains() {
  local word=$1 list=$2 x
  for x in $list; do [ "$x" = "$word" ] && return 0; done
  return 1
}

log "ev=start_stack_begin up_timeout=$UP_TIMEOUT ready_timeout=$READY_TIMEOUT only=\"${ONLY:-}\" skip=\"${SKIP:-}\""

# 1. Is the daemon answering at all?
if ! limit 20 docker info >/dev/null 2>&1; then
  log "ev=daemon_unreachable msg=\"docker info did not answer in 20s. Start or restart Docker Desktop on this Mac, look for a Docker or macOS permission dialog on its screen, then run this again.\""
  exit 2
fi
log "ev=daemon_ok"

# 2. Can it start any container? A wedged daemon answers `docker info` but hangs every start.
if [ "$PROBE" = "1" ]; then
  log "ev=probe_begin"
  if limit 45 docker run --rm --log-driver local alpine:3 true >/dev/null 2>&1; then
    log "ev=probe_ok"
  else
    log "ev=probe_timeout msg=\"A throwaway alpine container did not start in 45s, so the daemon is wedged before any of our services. Restart Docker Desktop (check its screen for a dialog first), then run this again.\""
    exit 2
  fi
fi

# 3. Work out the list.
ALL="$(limit 30 docker compose config --services 2>/dev/null)" || {
  log "ev=compose_config_failed msg=\"docker compose config failed; run it by hand to see why.\""
  exit 2
}
SERVICES=""
for s in $ORDER; do contains "$s" "$ALL" && SERVICES="$SERVICES $s"; done
for s in $ALL; do contains "$s" "$ORDER" || SERVICES="$SERVICES $s"; done
PLAN=""
for s in $SERVICES; do
  contains "$s" "$ALWAYS_SKIP" && continue
  [ -n "${SKIP:-}" ] && contains "$s" "$SKIP" && continue
  [ -n "${ONLY:-}" ] && ! contains "$s" "$ONLY" && continue
  PLAN="$PLAN $s"
done
log "ev=plan services=\"$(echo $PLAN)\""

# 4. One at a time.
for s in $PLAN; do
  log "ev=up_begin service=$s"
  t0=$(date +%s)
  limit "$UP_TIMEOUT" docker compose up -d --no-deps --no-build "$s" >>"$LOG" 2>&1
  rc=$?
  if [ $rc -eq 142 ]; then
    log "ev=up_timeout service=$s secs=$UP_TIMEOUT msg=\"Starting $s hung. The daemon is likely wedged now: restart Docker Desktop, then run this again with SKIP=\\\"$s\\\" to start the rest, and look into $s on its own.\""
    exit 3
  elif [ $rc -ne 0 ]; then
    log "ev=up_failed service=$s rc=$rc msg=\"docker compose up failed for $s; its output is above in this log.\""
    exit 3
  fi

  cid="$(limit 20 docker compose ps -aq "$s" 2>/dev/null | head -1)"
  oneshot="$(limit 20 docker inspect -f '{{.HostConfig.RestartPolicy.Name}}' "$cid" 2>/dev/null)"
  state=""
  while :; do
    state="$(limit 20 docker inspect -f '{{.State.Status}} {{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}} {{.State.ExitCode}}' "$cid" 2>/dev/null)"
    set -- $state
    status="${1:-unknown}" health="${2:-none}" code="${3:-}"
    if [ "$status" = "running" ] && { [ "$health" = "healthy" ] || [ "$health" = "none" ]; }; then break; fi
    if [ "$status" = "exited" ] && [ "$code" = "0" ] && [ "$oneshot" = "no" ]; then break; fi
    if [ "$status" = "exited" ] || [ "$status" = "dead" ] || [ "$status" = "restarting" ]; then
      log "ev=service_crashed service=$s status=$status code=$code msg=\"$s stopped or is crash-looping. Read why: .claude/skills/deploy/scripts/service_logs.sh $s\""
      exit 4
    fi
    if [ $(( $(date +%s) - t0 )) -ge "$READY_TIMEOUT" ]; then
      log "ev=ready_timeout service=$s status=$status health=$health secs=$READY_TIMEOUT msg=\"$s did not get ready. Read why: .claude/skills/deploy/scripts/service_logs.sh $s\""
      exit 4
    fi
    sleep 3
  done
  log "ev=up_ok service=$s status=$status health=$health secs=$(( $(date +%s) - t0 ))"
done

log "ev=start_stack_done services=\"$(echo $PLAN)\""
