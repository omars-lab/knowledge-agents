#!/usr/bin/env bash
# Print a service's recent log lines, wherever they went.
#
# Services on the loki log driver (see x-logging in docker-compose.yml) send nothing to
# `docker compose logs`, so a crash looks silent. This asks Loki first and falls back to
# `docker compose logs` for services on the local driver.
#
# Usage: .claude/skills/deploy/scripts/service_logs.sh <service> [lines, default 60] [since, default 30m]
set -uo pipefail

svc="${1:?usage: service_logs.sh <service> [lines] [since]}"
lines="${2:-60}"
since="${3:-30m}"
LOKI="${LOKI_URL:-http://localhost:3100}"

out="$(curl -sG --max-time 20 "$LOKI/loki/api/v1/query_range" \
  --data-urlencode "query={compose_service=\"$svc\"}" \
  --data-urlencode "limit=$lines" \
  --data-urlencode "since=$since" 2>/dev/null)"

if [ -n "$out" ] && printf '%s' "$out" | python3 -c '
import json, sys
raw = sys.stdin.read()
try:
    d = json.loads(raw)
except ValueError:
    print(f"ev=loki_bad_reply msg=\"Loki answered with something that is not JSON: {raw[:120]!r}\"", file=sys.stderr)
    sys.exit(1)
rows = sorted(v for s in d.get("data", {}).get("result", []) for v in s["values"])
if not rows:
    sys.exit(1)
for _, line in rows:
    print(line)
'; then
  exit 0
fi

echo "ev=loki_empty service=$svc loki=$LOKI msg=\"Loki has no lines for $svc in the last $since (or is down); trying docker compose logs\"" >&2
perl -e 'alarm shift; exec @ARGV' 30 docker compose logs --no-log-prefix --tail "$lines" "$svc"
