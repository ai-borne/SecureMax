# AI Service — FastAPI Application & Database Safety

This document details app architecture, service design patterns, database access control, and operational safeguards.

## Architecture & Service Design

FastAPI app entry: `main.py` (app factory, mounts routers, initializes Gemini client, APScheduler).

**Configuration SSOT** (`config.py`): Pydantic Settings class — all env vars live here. Never use `os.environ` directly anywhere else.

**SSOT Locations**:

- Prompts → `prompts.py` (`string.Template` objects; never f-strings for security)
- Constants → `constants.py` (string constants, session statuses, HTTP messages)
- Answer keywords → `answer_keywords.py` (negative/moderate keyword sets for scoring)

**Pure Modules** (no I/O — keep them that way):

- `chunker.py` — semantic chunking of CPP PDFs/Markdown
- `scoring.py` — radar score calculation from answer penalties
- `answer_keywords.py` — keyword classification constants
- `report/findings.py` — finding extraction and severity classification

**Gemini Integration** (`gemini_client.py`): Single module owning all Gemini calls. Never import `google.genai` directly in other modules. Wrapper includes retry logic and exponential backoff.

**Encryption & key rotation** (`crypto.py`, `rotation.py`): `KeyRing` encrypts with `ENCRYPTION_KEY` and also reads `ENCRYPTION_KEY_PREVIOUS`; every new ciphertext names its key. Pass a `KeyRing` (never a raw key) to `encrypt`/`decrypt`/`encrypt_bytes`/`decrypt_bytes`. `rotation.py` + `scripts/reencrypt.py` move all data to the current key (db_admin, by hand: Rule 15 exception, runbook in `DEPLOY.md`). `api_key_crypto.py` mirrors the Next.js `api_keys` format for that job only.

---

## Database Safety & Operations

## Database Architecture

Single PostgreSQL database (`security_crawler`) with role-based access control (RBAC).

**Database**: `postgresql://localhost:5432/security_crawler`

### Tables Overview

| Table                | Purpose                                      | Read By      | Written By         |
| -------------------- | -------------------------------------------- | ------------ | ------------------ |
| **cpp_chunks**       | CPP Seven Precis embeddings (knowledge base) | all roles    | app_user (seeding) |
| **threat_intel**     | Security threats from scraper                | all roles    | scraper_user       |
| **audit_sessions**   | Questionnaire sessions                       | all roles    | app_user           |
| **session_events**   | Encrypted answers + AI reasoning             | all roles    | app_user           |
| **report_artifacts** | Generated PDF reports (encrypted)            | app_user     | app_user           |
| **linkedin_posts**   | Admin social media log                       | all roles    | app_user           |
| **api_keys**         | Encrypted third-party credentials            | web_app only | web_app            |

---

## Role-Based Access Control

**SSOT**: `prisma/migrations/20261124120000_least_privilege_db_roles/migration.sql`.
Verified in CI by `scripts/verify-db-roles.sql`. Passwords are set per environment by
`scripts/provision-db-roles.sh` — never written in code, docs, or migrations.

| Role           | Used by                                    | Env var                              | Can write                                                                                                                                            | Cannot                                                                  |
| -------------- | ------------------------------------------ | ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| `web_app`      | Next.js (Prisma)                           | `DATABASE_URL` (root `.env`)         | App tables (CRUD); `admin_actions` insert-only; `session_events` only the 3 DPDPA erasure columns                                                    | DDL, TRUNCATE, DELETE outside auth tables + `report_artifacts`          |
| `app_user`     | FastAPI main pool                          | `DATABASE_URL`                       | `audit_sessions`, `report_*`, `cpp_chunks`, `question_nodes`, `newsletter*` (I/U); `session_events`, `linkedin_posts` (insert); `users.city/country` | DELETE anything; UPDATE `session_events`; read auth tokens / `api_keys` |
| `scraper_user` | FastAPI scraper pool                       | `SCRAPER_DATABASE_URL`               | `threat_intel`, `scraper_runs` (I/U)                                                                                                                 | Read or write any other table; DELETE                                   |
| `ai_readonly`  | Analytics, Claude queries (no app pool)    | `DATABASE_READ_URL`                  | Nothing (SELECT only)                                                                                                                                | Read auth tokens / `api_keys`                                           |
| `web_admin`    | Next.js `withRlsBypass` (admin pages)      | `ADMIN_DATABASE_URL` (root `.env`)   | Same as `web_app` (inherits it), across all tenants                                                                                                  | Same as `web_app`                                                       |
| `app_admin`    | FastAPI admin pool                         | `ADMIN_DATABASE_URL`                 | Same as `app_user` (inherits it), across all tenants                                                                                                 | Same as `app_user`                                                      |
| owner          | `prisma migrate deploy`, provisioning only | `MIGRATE_DATABASE_URL` (root `.env`) | Everything                                                                                                                                           | — never given to a running service                                      |

RLS: tenant tables (`audit_sessions`, `session_events`, `report_artifacts`) are isolated per user.
A query without tenant context sees **zero rows** (fail closed). Only the `web_admin` / `app_admin`
login roles see every tenant (`20261127120000_rls_admin_roles`); there is no session setting
that switches RLS off. In FastAPI:

- User routes: `Depends(get_user_db)` — binds `X-User-Id` as the tenant
- Admin routes: `Depends(get_bypass_db)` — a connection from the `app_admin` pool; document why in the docstring
- Background jobs: `acquire_for_tenant(pool, session_owner_id)`
- Plain `get_db` only for routes that never touch tenant tables

`tests/test_rls_tenant_context.py` fails if a questionnaire/report route uses anything else.

---

## Configuration

### Environment Variables (`.env`)

```bash
DATABASE_URL="postgresql://app_user:<APP_USER_DB_PASSWORD>@localhost:5432/raivan_global"
ADMIN_DATABASE_URL="postgresql://app_admin:<APP_ADMIN_DB_PASSWORD>@localhost:5432/raivan_global"
SCRAPER_DATABASE_URL="postgresql://scraper_user:<SCRAPER_USER_DB_PASSWORD>@localhost:5432/raivan_global"
DATABASE_READ_URL="postgresql://ai_readonly:<AI_READONLY_DB_PASSWORD>@localhost:5432/raivan_global"
```

### Python Configuration (`config.py`)

```python
from config import get_settings

settings = get_settings()

# Main pool (app.state.pool): DATABASE_WRITE_URL, else DATABASE_URL
write_url = settings.get_write_url()

# Admin pool (app.state.admin_pool): ADMIN_DATABASE_URL, required in production
admin_url = settings.get_admin_url()

# Scraper pool (app.state.scraper_pool)
scraper_url = settings.get_scraper_url()

# ai_readonly — for manual/analytics use only; no app pool connects with it
read_url = settings.get_read_url()
```

---

## Operational Safeguards

### 1. Accidental Deletion Prevention

**All database deletion operations are prohibited for AI (Claude Code)**:

- Cannot run `DELETE FROM ...` via shell
- Cannot run `DROP TABLE`, `TRUNCATE`
- Cannot run `git reset --hard`, `rm -rf`

These are blocked by `.claude/settings.json` permission rules.

### 2. Audit Logging

PostgreSQL audit logging enabled (`pgaudit` extension):

- All DDL (CREATE, ALTER, DROP) logged
- All DML (INSERT, UPDATE, DELETE) logged
- Failed queries logged

View logs:

```bash
psql -d security_crawler -c "SELECT * FROM pg_catalog.pg_logging_log ORDER BY logged DESC LIMIT 50;"
```

### 3. Automated Backups

Hourly backups to `/backups/`:

```bash
pg_dump security_crawler | gzip > /backups/security_crawler_$(date +%Y%m%d_%H%M%S).sql.gz
```

Restore from backup:

```bash
gunzip < /backups/security_crawler_20260604_120000.sql.gz | psql security_crawler
```

### 4. Data Immutability

Session events (`session_events` table) are append-only:

- Answers and AI reasoning AES-encrypted before insertion
- No UPDATE or DELETE allowed on existing events
- Timestamp recorded at insert time
- Provides audit trail for compliance

---

## Development Workflow

### Seeding CPP Chunks (Knowledge Base)

```bash
cd ai-service
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Dry run (no DB writes)
python scripts/seed_cpp_embeddings_md_sync.py --dry-run

# Full seed (embeds via Gemini, inserts to DB)
python scripts/seed_cpp_embeddings_md_sync.py
```

Uses `app_user` role (has INSERT permission on cpp_chunks).

### Seeding Question Graph

```bash
cd ai-service
python scripts/seed_question_graph.py
```

Reads from `../question-graph/*.yaml`, validates, inserts to `question_nodes`.

### Running Scraper Manually

```bash
# Runs as scraper_user, can only write to threat_intel
curl -X POST http://localhost:8000/admin/scrape \
  -H "X-Service-Key: your-key" \
  -H "Content-Type: application/json"
```

---

## Emergency Procedures

### Recover Deleted Data

If accidental deletion occurs:

```bash
# List available backups
ls -lh /backups/

# Restore entire database
gunzip < /backups/security_crawler_TIMESTAMP.sql.gz | psql security_crawler

# Or restore specific table from backup
pg_restore --table=cpp_chunks /backups/backup.dump | psql security_crawler
```

### Grant Emergency Access

Only if absolutely necessary:

```sql
-- Connect as db_admin
psql -U db_admin -d security_crawler

-- Temporarily grant DELETE to app_user (emergency only)
GRANT DELETE ON cpp_chunks TO app_user;

-- Revoke after emergency
REVOKE DELETE ON cpp_chunks FROM app_user;
```

### View Audit Log

```bash
# Show all DELETE operations
psql -d security_crawler -c \
  "SELECT usename, statement, statement_timestamp FROM pg_audit_log WHERE statement LIKE 'DELETE%' ORDER BY statement_timestamp DESC LIMIT 20;"
```

---

## Testing

### Test Database Isolation

Verify role permissions work:

```python
# Test read-only role cannot delete
import asyncpg


async def test_read_only_safety():
    settings = get_settings()
    url = settings.get_read_url()
    conn = await asyncpg.connect(url)

    try:
        # This should fail (permission denied)
        await conn.execute("DELETE FROM threat_intel WHERE id = $1", "test-id")
        assert False, "Should not reach here"
    except asyncpg.PostgresError as e:
        assert "permission denied" in str(e).lower()
    finally:
        await conn.close()
```

### Verify Scraper Can Only Write threat_intel

```python
async def test_scraper_permissions():
    settings = get_settings()
    url = settings.get_scraper_url()
    conn = await asyncpg.connect(url)

    # Should work
    await conn.execute(
        "INSERT INTO threat_intel (title, url) VALUES ($1, $2)", "Test threat", "http://example.com"
    )

    # Should fail (no INSERT on cpp_chunks)
    try:
        await conn.execute(
            "INSERT INTO cpp_chunks (domain, section, chunk_text, embedding, content_hash) VALUES ($1, $2, $3, $4, $5)",
            "CPP-01",
            "test",
            "test",
            "[0]",
            "hash",
        )
        assert False, "Should not reach here"
    except asyncpg.PostgresError as e:
        assert "permission denied" in str(e).lower()
    finally:
        await conn.close()
```

---

## Troubleshooting

### Connection Refused

```bash
# Check PostgreSQL is running
pg_isready -h localhost -p 5432

# Start if needed
brew services start postgresql@15
```

### Permission Denied (for specific table)

```bash
# Check role grants
psql -d security_crawler -c "SELECT grantee, privilege_type FROM role_table_grants WHERE table_name = 'cpp_chunks';"
```

### Role Does Not Exist

Re-create roles:

```bash
psql -d security_crawler < ai-service/scripts/setup_roles.sql
```

---

## References

- **PostgreSQL Roles**: https://www.postgresql.org/docs/current/user-manag.html
- **Row-Level Security**: https://www.postgresql.org/docs/current/ddl-rowsecurity.html
- **Audit Logging**: https://www.pgaudit.org/
- **Backup/Restore**: https://www.postgresql.org/docs/current/backup.html
