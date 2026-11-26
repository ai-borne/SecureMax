#!/bin/bash
# Generate the self-signed TLS certificate Postgres uses for in-transit
# encryption on the internal Docker network (clients use sslmode=require).
# Run once on the server from the repo root, BEFORE the first `compose up`.
#
# Usage: sudo ./deploy/gen-db-cert.sh

set -euo pipefail

TLS_DIR="secrets/pg-tls"
PG_UID=999 # uid of the postgres user inside the pgvector/pgvector image

if [[ -f "$TLS_DIR/server.key" ]]; then
  echo "ERROR: $TLS_DIR/server.key already exists — refusing to overwrite." >&2
  exit 1
fi

mkdir -p "$TLS_DIR"
openssl req -new -x509 -nodes -days 3650 \
  -subj "/CN=postgres" \
  -newkey rsa:4096 \
  -keyout "$TLS_DIR/server.key" \
  -out "$TLS_DIR/server.crt"

# Postgres refuses a key that is group/world readable or not owned by it.
chown "$PG_UID:$PG_UID" "$TLS_DIR/server.key" "$TLS_DIR/server.crt"
chmod 600 "$TLS_DIR/server.key"
chmod 644 "$TLS_DIR/server.crt"

echo "Postgres TLS certificate written to $TLS_DIR (valid 10 years)."
