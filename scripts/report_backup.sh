#!/usr/bin/env bash
# Tells Mission Control how the monthly backup went. Usage: report_backup.sh ok FILE.zip | report_backup.sh fail
# The GitHub key comes from this Mac's Keychain (item "grifftunes-status", saved by install_mac_backup.sh). No key: does nothing.
set -uo pipefail
KEY="$(security find-generic-password -a grifftunes -s grifftunes-status -w 2>/dev/null)" || KEY=""
[ -n "$KEY" ] || { echo "No GitHub key in the Keychain, so Mission Control wasn't told."; exit 0; }
if [ "${1:-}" = ok ] && [ -f "${2:-}" ]; then
  MB=$(( $(wc -c < "$2") / 1000000 )); BODY="{\"event_type\":\"backup-report\",\"client_payload\":{\"ok\":true,\"mb\":$MB}}"
else BODY='{"event_type":"backup-report","client_payload":{"ok":false}}'; fi
# the key goes in through stdin, so it never shows in the list of running programs
CODE="$(printf 'header = "Authorization: Bearer %s"\n' "$KEY" | curl -sS -m 30 -o /dev/null -w '%{http_code}' -K - \
  -H 'Accept: application/vnd.github+json' -d "$BODY" https://api.github.com/repos/jgriffin187/grifftunes/dispatches)"
if [ "$CODE" = 204 ]; then echo "Told Mission Control."; else echo "Mission Control couldn't be told (GitHub said $CODE; check the key)."; fi
