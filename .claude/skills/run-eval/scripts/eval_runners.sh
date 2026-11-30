#!/usr/bin/env bash
# Run the Claude Agent eval once per runner, one after another, on this machine, and log each
# result in the ev= shape so a run can be watched and compared by grep.
#
# Meant to be started detached on the Mac Studio, so a dropped ssh or a closed laptop can't stop it:
#   ssh mac-studio "zsh -l -c 'cd ~/Workspace/git/knowledge-agents && nohup .claude/skills/run-eval/scripts/eval_runners.sh sdk cli >/dev/null 2>&1 &'"
#
# Usage: eval_runners.sh [runner ...]   (default: inprocess sdk cli)
# Env:   EVAL_RUNNER_LIMIT  seconds one runner may take before it is stopped (default 3600)
# Logs:  build/logs/eval-<runner>.log (the eval's own output)
#        build/logs/eval-runners.log  (ev=eval_start / ev=dataset / ev=eval_end / ev=eval_timeout)
set -uo pipefail

repo="$(cd "$(dirname "$0")/../../../.." && pwd)"
cd "$repo" || exit 1
mkdir -p build/logs
summary="build/logs/eval-runners.log"
limit="${EVAL_RUNNER_LIMIT:-3600}"
runners=("$@")
[ ${#runners[@]} -eq 0 ] && runners=(inprocess sdk cli)

log() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) pid=$$ $*" >>"$summary"; }

for r in "${runners[@]}"; do
  case "$r" in inprocess|sdk|cli) ;; *)
    log "ev=error runner=$r msg=\"unknown runner; use inprocess, sdk or cli\""; exit 2 ;;
  esac
done

log "ev=runs_begin runners=\"${runners[*]}\" limit_secs=$limit"
for r in "${runners[@]}"; do
  out="build/logs/eval-$r.log"
  log "ev=eval_start runner=$r out=$out"
  start=$(date +%s)
  perl -e 'alarm shift; exec @ARGV' "$limit" make claude-agent-eval RUNNER="$r" >"$out" 2>&1
  code=$?
  secs=$(( $(date +%s) - start ))
  # perl's alarm ends make with SIGALRM, exit 142
  if [ "$code" -eq 142 ]; then
    log "ev=eval_timeout runner=$r secs=$secs msg=\"stopped after $limit s; raise EVAL_RUNNER_LIMIT or look at $out\""
    docker ps --format '{{.Names}}' | grep -- '-test-run-' | xargs -r docker stop -t 5 >/dev/null 2>&1
  fi
  grep -h "Dataset '" "$out" | sed -E "s/.*Dataset '([^']+)': ([0-9]+) passed, ([0-9]+) failed, ([0-9]+) errors \(cost: \\\$([0-9.]+)\).*/ev=dataset runner=$r dataset=\1 passed=\2 failed=\3 errors=\4 cost=\5/" | while read -r line; do log "$line"; done
  errs=$(grep -c '^ERROR' "$out")
  log "ev=eval_end runner=$r exit=$code secs=$secs error_lines=$errs"
done
log "ev=runs_end"
