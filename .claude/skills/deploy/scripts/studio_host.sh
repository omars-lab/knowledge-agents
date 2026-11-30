#!/usr/bin/env bash
# Print the address to reach the Mac Studio at, from wherever this machine is.
#
#   STUDIO_HOST set      -> that, unchanged (an override always wins)
#   home network         -> mac-studio.local, when it answers ssh's port within 1 s
#   away from home       -> the Studio's tailscale_ip from hosts.yml (git-ignored)
#
# mac-studio.local is mDNS: off the home network it does not fail fast, it hangs ~5 s per
# connection, so it is probed once here under a 1 s limit instead of being tried by every call.
# One ev= line goes to stderr so the choice shows in logs; stdout is only the address.
# Exit 1, with what to fix, when neither answers.
set -uo pipefail

repo_root="$(cd "$(dirname "$0")/../../../.." && pwd)"
hosts_file="${HOSTS_FILE:-$repo_root/hosts.yml}"
lan_name="${STUDIO_LAN_HOST:-mac-studio.local}"
ts() { date -u +%Y-%m-%dT%H:%M:%SZ; }

if [ -n "${STUDIO_HOST:-}" ]; then
  echo "$(ts) pid=$$ ev=studio_host via=override host=$STUDIO_HOST" >&2
  echo "$STUDIO_HOST"
  exit 0
fi

answers() {  # $1 host: does its ssh port open within 1 s?
  perl -MIO::Socket::INET -e '$SIG{ALRM} = sub { exit 1 }; alarm 1; exit(IO::Socket::INET->new(PeerAddr=>$ARGV[0], PeerPort=>22, Timeout=>1) ? 0 : 1)' "$1" 2>/dev/null
}

if answers "$lan_name"; then
  echo "$(ts) pid=$$ ev=studio_host via=lan host=$lan_name" >&2
  echo "$lan_name"
  exit 0
fi

ts_ip=""
if [ -f "$hosts_file" ]; then
  ts_ip="$(awk '/role: prod/{p=1} p && /tailscale_ip:/{print $2; exit}' "$hosts_file")"
fi
if [ -z "$ts_ip" ]; then
  echo "$(ts) pid=$$ ev=studio_host_failed reason=no_tailscale_ip file=$hosts_file msg=\"$lan_name did not answer and hosts.yml has no tailscale_ip under the role: prod host; add it, or set STUDIO_HOST\"" >&2
  exit 1
fi
if ! answers "$ts_ip"; then
  echo "$(ts) pid=$$ ev=studio_host_failed reason=unreachable lan=$lan_name tailscale=$ts_ip msg=\"neither answers on port 22; check Tailscale is up on both Macs (tailscale status)\"" >&2
  exit 1
fi
echo "$(ts) pid=$$ ev=studio_host via=tailscale host=$ts_ip" >&2
echo "$ts_ip"
