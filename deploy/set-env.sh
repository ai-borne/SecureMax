#!/bin/bash
# Set one key in .env.docker without the value touching shell history, logs or chat.
#   ssh -t deploy@<VPS_IP> '~/app/deploy/set-env.sh GEMINI_API_KEY'
# Prompts with hidden input. Only keys already present in .env.docker can be set.

set -euo pipefail

KEY="${1:?usage: set-env.sh KEY}"
FILE="$(dirname "$0")/../.env.docker"

if ! grep -q "^${KEY}=" "$FILE"; then
  echo "ERROR: ${KEY} is not a key in .env.docker" >&2
  exit 1
fi

# `read` returns non-zero at EOF without a trailing newline; keep the value.
read -rsp "${KEY}: " VALUE || true
echo
if [[ -z "$VALUE" || "$VALUE" == *$'\n'* ]]; then
  echo "ERROR: empty or multi-line value; nothing changed." >&2
  exit 1
fi

TMP="$(mktemp "${FILE}.XXXXXX")"
# Pass the value via ENVIRON: `awk -v` would mangle backslashes.
V="$VALUE" awk -v k="$KEY" 'BEGIN{FS="="} $1==k {print k "=" ENVIRON["V"]; next} {print}' "$FILE" > "$TMP"
chmod 600 "$TMP"
mv "$TMP" "$FILE"
echo "${KEY} updated (${#VALUE} chars)."
