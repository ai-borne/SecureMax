#!/bin/bash
# Ship the committed tree (HEAD) from your Mac to the VPS, and delete on the
# server the files that were removed from git since the last ship.
#
#   deploy/ship.sh deploy@<VPS_IP> --dry-run      # show what would be removed
#   deploy/ship.sh deploy@<VPS_IP>                # ship
#   deploy/ship.sh deploy@<VPS_IP> --previous <commit now live>   # first ship only
#
# Why: `git archive | tar -x` over the old tree never deletes anything, so a
# file deleted in git stays on the server (and a stale .tsx breaks the
# type-checked build). Each ship records the exact file list it shipped in
# ~/app/.shipped-files; the next ship removes only files on that list that
# are no longer in git. Files git never shipped (.env.docker, secrets/,
# cpp-pdfs/, backups) are never touched. Uncommitted work never leaves the Mac.

set -euo pipefail

usage() {
  echo "usage: deploy/ship.sh <ssh-host> [--previous <commit>] [--dry-run]" >&2
  exit 1
}

HOST=""
PREVIOUS=""
DRY_RUN=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --previous) PREVIOUS="${2:-}"; [[ -n $PREVIOUS ]] || usage; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    -*) usage ;;
    *) [[ -z $HOST ]] || usage; HOST="$1"; shift ;;
  esac
done
[[ -n $HOST ]] || usage

cd "$(git rev-parse --show-toplevel)"
if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then
  echo "NOTE: you have uncommitted changes; only the committed HEAD is shipped." >&2
fi

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

# NUL-separated, sorted list of the files (not directories) in a tar archive.
list_files() {
  python3 -I -c '
import sys, tarfile
names = sorted(m.name for m in tarfile.open(sys.argv[1]) if not m.isdir())
sys.stdout.write("".join(n + "\0" for n in names))' "$1"
}

git archive --format=tar -o "$WORK/app.tar" HEAD
git rev-parse HEAD > "$WORK/revision"
cp deploy/apply-ship.sh "$WORK/apply-ship.sh"
list_files "$WORK/app.tar" > "$WORK/manifest"

if [[ -n $PREVIOUS ]]; then
  git archive --format=tar -o "$WORK/previous.tar" "$PREVIOUS"
  list_files "$WORK/previous.tar" > "$WORK/previous"
  rm "$WORK/previous.tar"
elif ! ssh "$HOST" 'cat ~/app/.shipped-files' > "$WORK/previous" 2>/dev/null; then
  if ssh "$HOST" 'test -e ~/app'; then
    echo "ERROR: the server has no ~/app/.shipped-files yet. For the first ship, pass" >&2
    echo "       --previous <commit that is live now> (see MASTER.md, Done)." >&2
    exit 1
  fi
  echo "No ~/app on the server yet: fresh install, nothing to remove."
  : > "$WORK/previous"
fi

# Removed = shipped last time but not in HEAD.
python3 -I -c '
import sys
read = lambda p: set(open(p, "rb").read().split(b"\0")) - {b""}
gone = sorted(read(sys.argv[1]) - read(sys.argv[2]))
sys.stdout.buffer.write(b"".join(p + b"\0" for p in gone))' "$WORK/previous" "$WORK/manifest" > "$WORK/remove"

COUNT="$(tr -cd '\0' < "$WORK/remove" | wc -c | tr -d ' ')"
echo "Shipping $(git rev-parse --short HEAD) to $HOST"
echo "Files removed from git since the last ship: $COUNT"
tr '\0' '\n' < "$WORK/remove" | sed 's/^/  - /'

if [[ $DRY_RUN -eq 1 ]]; then
  echo "Dry run: nothing was sent."
  exit 0
fi

tar -czf "$WORK/bundle.tgz" -C "$WORK" app.tar manifest remove revision apply-ship.sh
# One connection: the bundle goes over stdin, the server unpacks and applies it.
# shellcheck disable=SC2016  # $d and $HOME expand on the server, by design
ssh "$HOST" 'set -e; d="$(mktemp -d)"; trap "rm -rf \"$d\"" EXIT
  tar -xzf - -C "$d"; bash "$d/apply-ship.sh" "$d" "$HOME/app"' < "$WORK/bundle.tgz"
