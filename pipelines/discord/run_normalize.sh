#!/usr/bin/env bash
# Normalize the Discord raw export into de-identified JSONL.
#
# The pseudonym salt is generated ONCE and stored at ~/.tec_pseudonym_salt
# (outside the repo, so it is never committed). Re-running this script reuses
# the same salt, so author anon_ids stay stable across re-runs of the Discord
# dataset. Keep that file safe and private.
#
# Usage:
#   bash pipelines/discord/run_normalize.sh
set -euo pipefail

SALT_FILE="$HOME/.tec_pseudonym_salt"

if [ ! -f "$SALT_FILE" ]; then
  openssl rand -hex 16 > "$SALT_FILE"
  chmod 600 "$SALT_FILE"
  echo "Generated a new pseudonym salt and saved it to $SALT_FILE"
  echo "Keep this file private. Back it up if you want stable anon_ids in future re-runs."
fi

SALT="$(cat "$SALT_FILE")"
HERE="$(cd "$(dirname "$0")" && pwd)"

if [ -z "$(ls -A "$HERE/../../raw/discord" 2>/dev/null)" ]; then
  echo "raw/discord is empty. Run the export first:"
  echo "  export DISCORD_BOT_TOKEN=... ; python3 pipelines/discord/export_discord.py --guild-id ..."
  exit 1
fi

ROSTER="$HERE/../../meta/redaction_roster.txt"
ROSTER_ARG=""
if [ -f "$ROSTER" ]; then
  ROSTER_ARG="--roster $ROSTER"
else
  echo "WARNING: meta/redaction_roster.txt not found — names in message bodies will NOT be redacted."
fi

# --channel-map defaults to meta/channel_map.json (adds channel name, section, scope).
TEC_PSEUDONYM_SALT="$SALT" python3 "$HERE/normalize_discord.py" --authors hash $ROSTER_ARG
echo "Done. De-identified output written to normalized/. Salt is safe in $SALT_FILE"
