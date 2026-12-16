# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Raivan Global (raivanglobal.com) — a physical security audit SaaS for HNIs and enterprises.
Users complete an AI-driven, flowchart-based questionnaire grounded in "CPP Seven Precis" (7 proprietary security PDFs), then receive a PDF audit report that surfaces loopholes and funnels them toward a physical on-site audit.
Admins run a web scraper that enriches the knowledge base and auto-posts to LinkedIn.

## Tech Stack

- **Frontend + API routes**: Next.js 16 (App Router), PWA-compliant
- **AI/LLM microservice**: Python FastAPI — handles Gemini API calls and pgvector similarity search
- **Database**: PostgreSQL + pgvector (embeddings of CPP Seven Precis)
- **Auth**: NextAuth.js v5 with Google OAuth (primary) and Microsoft Entra ID (enterprise SSO)
- **Report generation**: react-pdf
- **Web crawler**: Playwright (security news ingestion)
- **Social posting**: LinkedIn API (admin panel)
- **Payments**: Razorpay (report unlock)
- **AI models**: Gemini Flash (questionnaire speed), Gemini Pro (deep audit analysis)

## Development Commands

### Next.js Frontend

```bash
npm run dev          # start dev server (localhost:3000)
npm run build        # production build
npm run lint         # ESLint (0 warnings allowed)
npm run type-check   # tsc --noEmit
npm test             # Jest unit tests
npm run test:ci      # Jest with coverage (used in CI)
npm run format       # Prettier write
```

### Python FastAPI (AI service)

```bash
cd ai-service
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000   # dev server (localhost:8000)
ruff check .                             # lint (configured in pyproject.toml)
pytest                                   # run all tests
pytest tests/test_questionnaire.py -k "test_branch"   # run a single test
```

### Database

```bash
npx prisma migrate dev
npx prisma generate
```

Migration folder names sort lexicographically (not numerically) to determine apply order on a from-scratch bootstrap — always let `prisma migrate dev --name X` generate its default `YYYYMMDDHHMMSS_name` prefix. Never hand-roll a bare/zero-padded integer prefix.

```bash

# Seed CPP Seven Precis embeddings (run once after DB setup)
cd ai-service && python scripts/seed_cpp_embeddings.py

# Seed question graph from YAML into question_nodes table (idempotent)
cd ai-service && python scripts/seed_question_graph.py

# Validate question graph YAML without hitting the DB
python question-graph/validate.py
```

## Architecture

### Two-Service Design

The app is intentionally split. Next.js handles all user-facing concerns (auth, UI, API routes, PDF generation). The FastAPI service is isolated for anything touching Gemini or pgvector — this keeps AI logic testable independently and keeps the Node runtime lean.

```
User → Next.js (port 3000)
         ↓ internal HTTP (signed Ed25519 token, Authorization header)
       FastAPI AI service (port 8000)
         ↓ pgvector queries
       PostgreSQL
```

All Next.js → FastAPI calls go through `src/lib/ai-service.ts` (`aiServiceFetch`) or `serviceAuthHeaders` (`src/lib/service-token.ts`), which sign a 30-second Ed25519 token (user id, role, method, path, one-time id) with `SERVICE_TOKEN_PRIVATE_KEY`. FastAPI (`ServiceAuthMiddleware` + `service_token.py`) holds only the public keys (`SERVICE_TOKEN_PUBLIC_KEYS`), so it can verify but never mint a token. The token's signed `sub` becomes the only user id the routes see, and its role limits the routes it can reach (`user`: questionnaire/report/assistant; `admin`: admin, scraper, linkedin, newsletter, admin-regenerate, minted only after `verifyAdmin()`; `system`: scraper health). The shared `X-Service-Key` is accepted only with `ALLOW_INSECURE_LOCAL=true` (local development). The one reverse call, FastAPI → Next.js `report-notify`, is signed with its own HMAC secret (`INTERNAL_CALLBACK_SECRET`, `src/lib/internal-callback.ts`, 60 s window) and can only trigger the report-ready email. The replay cache is per process, so FastAPI refuses to start with `WEB_CONCURRENCY` > 1; move it to a shared store before adding workers. Key setup and rotation: `DEPLOY.md`, "service tokens (S8)".

### Questionnaire Engine (Core)

The questionnaire is a directed graph. The SSOT is `question-graph/hni.yaml` and `question-graph/enterprise.yaml` — **edit YAML, then reseed; never edit the DB directly.** The seed script validates the graph before writing.

Each node defines `edges` with optional `condition` fields. The AI service (`questionnaire.py`) drives branching: deterministic for `condition: any`, Gemini-assisted for answer-dependent forks. Graph state is persisted to `AuditSession.currentNodeId` after every answer; each answer is written as an immutable `SessionEvent` row with the answer and AI reasoning both AES-encrypted at rest.

Two user tracks: `hni` (high net worth individuals, entry `hni_q1_property_type`) and `enterprise` (entry node in `enterprise.yaml`). Track is set on the `User` row at onboarding.

CPP Seven Precis domains (source of all questions):

- CPP-01: Physical Security (ESRM, 4 Ds: Deter/Detect/Delay/Deny, access control, perimeter)
- CPP-02: Business Principles (risk categories, leadership, decision-making)
- CPP-03: Crisis Management (BIA, BCM, emergency response, CMT)
- CPP-04: Investigations (objectivity, thoroughness, accuracy, timeliness)
- CPP-05: Information Security (IAP, threat categories, layered defence, OPSEC)
- CPP-06: Personnel Security (officer ops, patrol, access control, weapons policy)
- CPP-07: Security Management (ESRM cycle, stakeholders, operating environment)

### Audit Report Generation

After the questionnaire ends, `ai-service/report/` assembles findings ranked by severity (critical → high → medium → low). Each finding cites its CPP domain. The AI augments findings with current threat intelligence from the `threat_intel` table. The PDF bytes are AES-encrypted before being stored in `ReportArtifact.pdfEncrypted`. Next.js decrypts and streams the PDF to the user after Razorpay payment confirmation.

### Admin Panel

Separate Next.js route group `src/app/admin/` protected by role check in middleware. Admin triggers the Playwright scraper (`ai-service/routers/scraper.py`), reviews synthesized security briefings, and posts to LinkedIn. Every LinkedIn post is logged in `LinkedinPost` with status, timestamp, and platform.

### LinkedIn Direct Posting

Direct posting (`src/lib/admin/linkedin-post-service.ts`) targets the **company page** via the versioned Posts API (`POST https://api.linkedin.com/rest/posts` with `LinkedIn-Version` header). Never use the deprecated `v2/ugcPosts` endpoint. Requires env vars `LINKEDIN_ACCESS_TOKEN` (scope `w_organization_social`) and `LINKEDIN_ORG_ID` (numeric organization id). Both are server-side only — never serialized to the client.

**Known debt**: LinkedIn access tokens expire (~60 days) and there is no refresh flow. When posting starts failing with 401, generate a new token in the LinkedIn developer portal and update `LINKEDIN_ACCESS_TOKEN`.

### Admin Session Idle Timeout

The admin panel auto-signs-out after 30 minutes of inactivity via a client-side idle detector (`src/app/admin/_components/IdleLogout.tsx`, constants in `ADMIN_IDLE`). A warning appears 2 minutes before sign-out.

**Known debt (P4)**: this idle guard is client-side only (JavaScript can be bypassed). On the server, `verifyAdmin()` (`src/lib/admin/auth.ts`) re-reads the role from the DB on every admin request and ends admin access 8h after sign-in (`ADMIN_SESSION`, S3); the general session still uses the global 24h maxAge.

### Other Known Debt (P4)

- **Admin checklist view**: the admin Reports table intentionally has no checklist link. `/checklist/[sessionId]` is owner-scoped (FastAPI rejects non-owners) and progress lives in the client's localStorage, so an admin link always shows a broken/empty page. Needs server-persisted checklist progress + an admin-scoped endpoint before it can be surfaced (see `ReportsTable.tsx` TODO).
- **Landing page social proof**: the homepage shows `ENGAGEMENTS` (`landing-strings.ts`): real RAIVAN engagements, anonymised, written in RAIVAN's own voice. Never put invented or unconsented client quotes on the site; a client quote needs the client's written consent. (The WhatsApp contact number is real.)
- **Scraper failure alert latency**: scraper failures surface via the daily digest sweep (first admin visit to follow-up per UTC day), not at run time — DB-flag design, no FastAPI → Next.js callback. Add an immediate alert path only if a same-day signal becomes necessary.

### Key DB Tables

- `AuditSession` — one per questionnaire run; tracks `status`, `domainScores`, `moduleScores`, `paid`, `reportReady`
- `SessionEvent` — append-only audit trail; `answerEncrypted` + `aiReasoningEncrypted` columns; unique on `(sessionId, questionNodeId)`
- `CppChunk` — pgvector embeddings (`vector(3072)`) of CPP Seven Precis text, seeded from PDFs in `cpp-pdfs/`
- `ApiKey` — encrypted storage for third-party API keys; one active key per provider enforced by DB unique constraint

---

## Master Tracker

`MASTER.md` is the SSOT for pending tasks, launch blockers, tech debt, parked items, decisions and notes. Read it at the start of planning work. When a task finishes, a decision is made, or something is deliberately postponed, update it in the same change (move items to **Done** with date + PR; add dated rows to **Decisions** / **Parked**). Don't duplicate its content elsewhere.

## Rules

These rules apply to every task unless explicitly overridden.
Bias: caution over speed on non-trivial work.

### Rule 1 — Think Before Coding

State assumptions explicitly. If uncertain, ask rather than guess. Stop when confused — name what's unclear.

### Rule 2 — Simplicity First

Minimum code that solves the problem. No features beyond what was asked. No abstractions for single-use code.

### Rule 3 — Surgical Changes

Touch only what you must. Don't "improve" adjacent code. Match existing style.

### Rule 4 — Goal-Driven Execution

Define success criteria before writing a line. Loop until verified. Don't follow steps blindly.

### Rule 5 — Use Gemini for Judgment, Code for Determinism

Use Gemini for: question flow decisions, audit finding classification, report narrative, security briefing synthesis.
Do NOT use it for: routing logic, retries, PDF layout, CRUD, data transforms. If code can answer, code answers.

### Rule 6 — Token Budgets Are Not Advisory

Per-task: 4,000 tokens. Surface the breach. Do not silently overrun.

### Rule 7 — Surface Conflicts, Don't Average Them

If CPP Seven Precis and AI inference contradict, the PDF wins. Flag the conflict in the audit report. Never blend contradicting sources into a vague finding.

### Rule 8 — Read Before You Write

Before adding a question, read the existing question schema and flow graph. Before adding a scraper source, check what the crawler already ingests.

### Rule 9 — Tests Verify Intent, Not Just Behavior

Questionnaire tests must assert that a specific answer causes the correct branch — not just that the function returns. A test that cannot fail when branching logic changes is wrong.

### Rule 10 — Checkpoint Every Significant Step

After each feature: state what was built, what was verified, what is next. If you lose track, stop and restate.

### Rule 11 — Match Codebase Conventions

Next.js follows App Router conventions. Python follows FastAPI patterns. Conformance > taste. Surface harmful conventions — don't fork silently.

### Rule 12 — Fail Loud

"Completed" is wrong if anything was skipped silently. If the scraper finds 0 results, log it — don't silently pass.

### Rule 13 — CPP Seven Precis Is the Knowledge Authority

Every questionnaire question and audit finding must be grounded in one of the 7 CPP domains before AI augmentation is added. Audit reports must cite source domain (e.g., "CPP-01: Physical Security"). AI can extend — not replace.

### Rule 14 — Security by Design Is Non-Negotiable

This product audits others' security — our own must be exemplary.

- Data encrypted at rest (AES-256) and in transit (TLS 1.3)
- OWASP Top 10 addressed before any feature ships
- No PII in logs; no secrets in code or git
- Google OAuth (primary) and Microsoft Entra ID (enterprise SSO) — no custom password auth, ever
- Audit session data is per-user isolated; no cross-tenant leakage
- Web crawler must not scrape behind authentication

### Rule 15 — The Audit Trail Is Sacred

Every session — questions asked, answers given, AI reasoning, findings generated — must be immutably logged with timestamps. The PDF is a summary; the DB log is the truth. Never delete or overwrite session data. Admin social posts must log what was posted, when, and to which platform.

**Exception — DPDP erasure** (the only permitted overwrite): when a user exercises their right to erasure, their answer and AI-reasoning content is overwritten and stamped with `anonymised_at`, their sessions' scores and property/facility type are cleared (status `erased`), their name and email are replaced with placeholders, and their report PDFs are deleted. Question IDs, timestamps, domain citations and the erasure record itself are kept. Implemented in `src/app/api/user/erasure/route.ts`; the DB grants allow exactly these columns (`scripts/verify-db-roles.sql`). Retention period for the anonymised record: to be confirmed with legal before pilot clients.

**Exception — key rotation** (the second permitted overwrite, decided 2026-12-09): `ai-service/scripts/reencrypt.py` replaces the ciphertext in `session_events.answer_encrypted` / `ai_reasoning_encrypted` (and in `report_artifacts.pdf_encrypted` and `api_keys`) with the same plaintext encrypted under the current `ENCRYPTION_KEY`. It is run by hand as db_admin only; the app's DB grants do not change (`app_user` still cannot update `session_events`). It first checks that every value decrypts, verifies each new value before writing, never overwrites a value or an erasure that changed since it was read, skips DPDP-erased rows, and logs counts and row ids only. Runbook: `DEPLOY.md`, "Rotating ENCRYPTION_KEY".

### Rule 16 — Database Safety: Role-Based Access Control

Database is split by role to prevent accidental deletion or unauthorized writes:

- **ai_readonly** (SELECT only): Claude AI queries, analytics, read-only operations
- **app_user** (read + audit writes): FastAPI app, inserts/updates audit sessions, session events, reports
- **scraper_user** (threat_intel writes): Playwright scraper, updates threat intelligence only
- **db_admin** (full access): Emergencies, migrations, schema changes only

Never run `DELETE`, `DROP`, or `TRUNCATE` commands via shell. Backups run hourly to `/backups/`. See `ai-service/CLAUDE.md` for full role permissions.
