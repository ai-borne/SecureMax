#!/bin/bash
# Server side of deploy/ship.sh. Sent inside every ship bundle (so it is never
# stale on the server); you don't run it by hand.
#
#   apply-ship.sh <bundle-dir> <app-dir>
#
# Unpacks the shipped tree into the app dir, deletes only the files listed in
# the bundle's `remove` list (files git removed since the last ship), then
# records what was shipped (.shipped-files, .shipped-rev). Anything git never
# shipped (.env.docker, secrets/, cpp-pdfs/, backups) is never touched.

set -euo pipefail

BUNDLE="${1:?usage: apply-ship.sh <bundle-dir> <app-dir>}"
APP="${2:?usage: apply-ship.sh <bundle-dir> <app-dir>}"

# Refuse the whole ship if any path could escape the app dir.
while IFS= read -r -d '' f; do
  if [[ -z $f || $f == /* || $f == .. || $f == ../* || $f == */../* || $f == */.. ]]; then
    echo "ERROR: unsafe path in removal list, nothing changed: $f" >&2
    exit 1
  fi
done < "$BUNDLE/remove"

mkdir -p "$APP"
tar -xf "$BUNDLE/app.tar" -C "$APP"

removed=0
while IFS= read -r -d '' f; do
  target="$APP/$f"
  if [[ -f $target || -L $target ]]; then
    rm -f -- "$target"
    removed=$((removed + 1))
    echo "removed $f"
    # Drop directories the removal left empty, up to (not including) the app dir.
    dir="$(dirname "$target")"
    while [[ $dir != "$APP" ]] && rmdir -- "$dir" 2>/dev/null; do
      dir="$(dirname "$dir")"
    done
  fi
done < "$BUNDLE/remove"

cp "$BUNDLE/manifest" "$APP/.shipped-files"
cp "$BUNDLE/revision" "$APP/.shipped-rev"
echo "Shipped $(cut -c1-7 "$BUNDLE/revision") into $APP; removed $removed stale file(s)."
