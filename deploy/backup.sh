#!/bin/bash
# Encrypted Postgres backup. Run hourly from cron as the `deploy` user:
#   0 * * * * cd /home/deploy/app && ./deploy/backup.sh >> /home/deploy/backup.log 2>&1
#
# - pg_dump (custom format) from the running postgres container
# - encrypted with GPG AES-256 using the passphrase in BACKUP_PASSPHRASE_FILE
# - kept locally for KEEP_DAYS, copied off-site if BACKUP_RCLONE_REMOTE is set
# Restore: see DEPLOY.md → "Restore a backup".

set -euo pipefail

cd "$(dirname "$0")/.."
set -a
# shellcheck disable=SC1091
source .env.docker
set +a

# Heartbeat (Better Stack): pinged after a successful off-site copy, /fail on any
# error. A missing ping also alerts, so a cron that stops running is caught too.
# The URL holds a secret token: curl -s keeps it out of the log.
heartbeat() {
  [[ -n "${BACKUP_HEARTBEAT_URL:-}" ]] || return 0
  curl -fsS -m 10 --retry 3 -o /dev/null "${BACKUP_HEARTBEAT_URL%/}$1" 2>/dev/null \
    || echo "$(date -Is) WARNING: heartbeat not delivered" >&2
}
trap 'rc=$?; if [[ $rc -ne 0 ]]; then heartbeat /fail; fi; exit $rc' EXIT

BACKUP_DIR="${BACKUP_DIR:-backups}"
KEEP_DAYS="${KEEP_DAYS:-7}"
: "${BACKUP_PASSPHRASE_FILE:?BACKUP_PASSPHRASE_FILE must be set in .env.docker}"

if [[ ! -s "$BACKUP_PASSPHRASE_FILE" ]]; then
  echo "$(date -Is) ERROR: passphrase file $BACKUP_PASSPHRASE_FILE missing or empty" >&2
  exit 1
fi

COMPOSE=(docker compose --env-file .env.docker -f docker-compose.yml -f docker-compose.prod.yml)
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
OUT="$BACKUP_DIR/${POSTGRES_DB}_${STAMP}.dump.gpg"

mkdir -p "$BACKUP_DIR"
chmod 700 "$BACKUP_DIR"

# Stream dump straight into gpg — the plaintext dump never touches disk.
"${COMPOSE[@]}" exec -T postgres \
  pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" --format=custom \
  | gpg --batch --yes --symmetric --cipher-algo AES256 \
      --passphrase-file "$BACKUP_PASSPHRASE_FILE" -o "$OUT"

SIZE=$(stat -c %s "$OUT")
if [[ "$SIZE" -lt 1024 ]]; then
  echo "$(date -Is) ERROR: backup $OUT is only $SIZE bytes — dump probably failed" >&2
  exit 1
fi
echo "$(date -Is) OK: $OUT ($SIZE bytes)"

# Prune old local copies (backup files only — never touches the database)
find "$BACKUP_DIR" -name '*.dump.gpg' -mtime +"$KEEP_DAYS" -print -delete

if [[ -n "${BACKUP_RCLONE_REMOTE:-}" ]]; then
  rclone copy "$OUT" "$BACKUP_RCLONE_REMOTE"
  echo "$(date -Is) OK: copied off-site to $BACKUP_RCLONE_REMOTE"
  heartbeat ""
else
  echo "$(date -Is) WARNING: BACKUP_RCLONE_REMOTE not set — backup exists ONLY on this server" >&2
  heartbeat /fail
fi
