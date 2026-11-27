#!/bin/bash
# Give the application roles LOGIN + passwords. Run once per environment,
# AFTER `prisma migrate deploy` (the migration creates the roles and grants).
# Re-running rotates the passwords.
#
# Usage: export these, then run ./scripts/provision-db-roles.sh
#   MIGRATE_DATABASE_URL   owner connection URL
#   WEB_APP_DB_PASSWORD, APP_USER_DB_PASSWORD,
#   SCRAPER_USER_DB_PASSWORD, AI_READONLY_DB_PASSWORD,
#   WEB_ADMIN_DB_PASSWORD, APP_ADMIN_DB_PASSWORD   (cross-tenant admin roles)
#
# Generate URL-safe passwords with: openssl rand -hex 32

set -euo pipefail

: "${MIGRATE_DATABASE_URL:?MIGRATE_DATABASE_URL (owner connection) is required}"
: "${WEB_APP_DB_PASSWORD:?WEB_APP_DB_PASSWORD is required}"
: "${APP_USER_DB_PASSWORD:?APP_USER_DB_PASSWORD is required}"
: "${SCRAPER_USER_DB_PASSWORD:?SCRAPER_USER_DB_PASSWORD is required}"
: "${AI_READONLY_DB_PASSWORD:?AI_READONLY_DB_PASSWORD is required}"
: "${WEB_ADMIN_DB_PASSWORD:?WEB_ADMIN_DB_PASSWORD is required}"
: "${APP_ADMIN_DB_PASSWORD:?APP_ADMIN_DB_PASSWORD is required}"

# psql rejects Prisma's `schema=` query param.
DB_URL="$(printf '%s' "$MIGRATE_DATABASE_URL" | sed -E 's/[?&]schema=[^&]*//; s/^([^?]*)&/\1?/')"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Passwords go in as psql variables (:'var' quotes them safely) — never
# string-interpolated into SQL, never echoed.
psql "$DB_URL" -v ON_ERROR_STOP=1 -q \
  -v web_app_pw="$WEB_APP_DB_PASSWORD" \
  -v app_user_pw="$APP_USER_DB_PASSWORD" \
  -v scraper_pw="$SCRAPER_USER_DB_PASSWORD" \
  -v readonly_pw="$AI_READONLY_DB_PASSWORD" \
  -v web_admin_pw="$WEB_ADMIN_DB_PASSWORD" \
  -v app_admin_pw="$APP_ADMIN_DB_PASSWORD" <<'SQL'
ALTER ROLE web_app      WITH LOGIN PASSWORD :'web_app_pw';
ALTER ROLE app_user     WITH LOGIN PASSWORD :'app_user_pw';
ALTER ROLE scraper_user WITH LOGIN PASSWORD :'scraper_pw';
ALTER ROLE ai_readonly  WITH LOGIN PASSWORD :'readonly_pw';
ALTER ROLE web_admin    WITH LOGIN PASSWORD :'web_admin_pw';
ALTER ROLE app_admin    WITH LOGIN PASSWORD :'app_admin_pw';
SQL

psql "$DB_URL" -v ON_ERROR_STOP=1 -q -f "$SCRIPT_DIR/verify-db-roles.sql"
echo "Application roles provisioned (web_app, app_user, scraper_user, ai_readonly, web_admin, app_admin)."
