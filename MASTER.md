# SecureMax — Master Tracker

The one place for what's pending, what we decided, and what we should remember.
Code-level rules live in `CLAUDE.md`; deploy steps live in `DEPLOY.md`. This file links to them
instead of repeating them.

**How to use**

- Pick work from **Now**. When something is done, move it to **Done** with the date and PR.
- Every decision goes in **Decisions** with the date and the reason, so we never re-argue it.
- Things we chose to postpone go in **Parked**, with what would bring them back.
- Dates are IST. Owner: **You** = Sunil / team, **Claude** = can be done in a session.

Last updated: 2026-11-27

---

## Now

| #   | Task                                                                                                                                                                                      | Owner        | Notes                                                                                                    |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | -------------------------------------------------------------------------------------------------------- |
| N1  | Open the production admin pages once, signed in, and check the 3 test sessions show                                                                                                       | You          | Last check of the PR #9 deploy (admin pages now use the `web_admin` DB role)                             |
| N2  | Threat intel in reports: pick _relevant_ incidents, not just the newest ones in the same CPP domain                                                                                       | Claude       | Needs an agreed approach before building. See `ai-service/report/enrichment.py`                          |
| N3  | Fix `DEPLOY.md` where it disagrees with reality: §8 says `git pull` (server has no GitHub access, we ship with `git archive`); §2 describes Cloudflare DNS (DNS is actually at Hostinger) | Claude       | Docs only                                                                                                |
| N4  | CI "Deploy to Production" job only prints a message. Remove it, or make it real                                                                                                           | You → Claude | Decide which; real deploys are the manual `DEPLOY.md` steps today                                        |
| N5  | Delete merged branches: `fix/rls-admin-roles`, `feat/admin-audit-limit-exempt`, `chore/vps-deploy`                                                                                        | Claude       | Housekeeping, needs your OK                                                                              |
| N6  | Re-check `ai-borne.in` MX status in Google Admin (Account → Domains → Manage domains) from 2026-11-28                                                                                     | You          | Showed "Incorrect" on 2026-11-27 although the record is right. See Notes                                 |
| N7  | Gemini billing failures: don't retry permanent errors (402/403), only 429/5xx; alert when credits run out                                                                                 | Claude       | 2026-11-27: credits ran out, every answer was slow and the report used fallback text; nobody was alerted |

## Before pilot clients (launch blockers)

| #   | Task                                                                                                           | Owner        | Notes                                                                      |
| --- | -------------------------------------------------------------------------------------------------------------- | ------------ | -------------------------------------------------------------------------- |
| L1  | Razorpay: live keys in `.env.docker` and webhook pointing at production                                        | You          | Test mode until then                                                       |
| L3  | Microsoft Entra ID (enterprise SSO): app registration and production redirect URL                              | You          | Not set up yet (2026-11-27). Enterprise users can't use SSO until then     |
| L6  | Replace placeholder testimonials in `landing-strings.ts` (`TODO(launch-blocker)`) with real, consented quotes  | You → Claude | You supply quotes; Claude wires them in                                    |
| L8  | LinkedIn: company page token (`LINKEDIN_ACCESS_TOKEN`, `LINKEDIN_ORG_ID`), or posting switched off for testing | You          | Not done yet (2026-11-27). Token expires every ~60 days (see Tech debt T2) |

## Tech debt (known, accepted for now)

| #   | Item                                                                                         | Why it matters                                               |
| --- | -------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| T1  | Admin idle sign-out is browser-only; the server session still lasts 24h                      | A scripted client can skip the 30-min timeout                |
| T2  | No LinkedIn token refresh                                                                    | Posting breaks with 401 roughly every 60 days                |
| T3  | Admin Reports table has no checklist link (checklist progress is only in the user's browser) | Needs server-side checklist progress first                   |
| T4  | Scraper failures surface in the next day's digest, not immediately                           | Fine unless same-day alerts become necessary                 |
| T5  | `cpp_chunks` / `threat_intel` embeddings (`vector(3072)`) have no index                      | Similarity search slows as data grows; `halfvec` index later |
| T6  | `src/app/api/admin/analytics/route.ts` queries the DB directly instead of via a service      | Breaks the services-only convention                          |
| T7  | Pre-commit hook skips ruff/mypy (not on its PATH); run them from `ai-service/.venv` by hand  | Python lint is only enforced by CI                           |
| T8  | `report_jobs` is not under row-level security (holds session id + status only)               | Low sensitivity; revisit if columns are added                |
| T9  | Single VPS, hourly backups, no point-in-time recovery                                        | Up to 1 hour of data loss; managed Postgres later            |
| T10 | `INDEX.md` is a May 2026 phase snapshot and out of date                                      | Don't plan from it; delete or archive                        |

## Parked (deliberately postponed)

| #   | Item                                                                                                  | Comes back when             |
| --- | ----------------------------------------------------------------------------------------------------- | --------------------------- |
| P1  | How long to keep anonymised session records after a DPDP erasure, and whether that meets DPDP (legal) | Preparing for pilot clients |

## Decisions

| Date       | Decision                                                                                                                                           | Why                                                                                                                                     |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-11-27 | Error reporting: Sentry (US region), server-side only, no browser SDK or session replay; bodies, headers, user data and local variables never sent | Crashlytics is mobile-only. DPDP allows transfer to the US; audit answers are decrypted in memory, so nothing that can hold them leaves |
| 2026-11-27 | DPDP erasure = anonymise in place (option A). Written into CLAUDE.md Rule 15 as the only permitted overwrite                                       | Keeps the audit trail's outline and proof of erasure while removing personal content                                                    |
| 2026-11-27 | Cross-tenant DB access only through the `web_admin` / `app_admin` login roles; the `app.bypass_rls` setting is gone (PR #9)                        | Any connection could switch the old setting on                                                                                          |
| 2026-11-27 | `.env.docker.example` committed; the secrets scan skips it like the other `.env` templates                                                         | Fresh server setup copies it; it holds placeholders only                                                                                |
| 2026-11-27 | Admins are exempt from the monthly audit limit (PR #8)                                                                                             | Admins need to test the live flow                                                                                                       |
| 2026-11-26 | Host on a Hostinger KVM 2 VPS in India with Docker Compose; Postgres + pgvector stays                                                              | Latency and Indian data residency; SQLite / Cloudflare D1 don't fit the data model                                                      |
| 2026-11-26 | Repo `ai-borne/SecureMax` made private                                                                                                             | CPP Seven Precis files are in its history                                                                                               |
| 2026-11-24 | Each service connects with its own least-privilege DB role; no superuser at runtime                                                                | Rule 16; a bug or injection can only do what that role allows                                                                           |

## Notes worth remembering

- **Repo must stay private.** CPP files and old dev DB passwords (`secure_*_2024`) are in git history. The old passwords were never used on production.
- **Local Postgres accepts any password** (Homebrew "trust" mode, localhost only). Production does check passwords.
- **Local dev uses the same roles as production** since 2026-11-27: `web_app` / `web_admin` for Next.js, `app_user` / `app_admin` / `scraper_user` for FastAPI. Restart dev servers after DB credential changes; Next.js keeps its DB client between reloads.
- **Backups:** hourly, encrypted, copied to Cloudflare R2. rclone logs a harmless `501` on the first upload attempt; the retry succeeds.
- **No real users yet** (as of 2026-11-27); production holds test data only.
- **Monitoring (free plans):** alerts are e-mail only to founder@ai-borne.in. Better Stack free has no phone/SMS/push and no SSL or domain expiry checks (Caddy renews certs; an expired cert also fails the health check). Monitor alerts on the first failed check, so a deploy that lands on a check can raise a short incident.
- **Production deploys** follow `DEPLOY.md`: backup → `git archive` from `main` → migrate → provision → `up -d --build`.
- **`ai-borne.in` Workspace email setup (2026-11-27):** added root SPF `v=spf1 include:_spf.google.com ~all` in Cloudflare and ran Activate Gmail. SPF and DKIM show Complete; MX still shows "Incorrect" with `1 SMTP.GOOGLE.COM` (status may lag, up to 72h). If it persists, try retyping the value in lowercase (unproven; edits live mail). Any new service sending as `@ai-borne.in` must be added to SPF.

## Done (recent)

| Date       | What                                                                                                                                                                                                                                                                                                         | Ref    |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ |
| 2026-11-27 | L7: monitoring live. Sentry `securemax-web` / `securemax-ai` (org `ai-bornein`, US); Better Stack (free, founder@ai-borne.in) checks `/api/health` every 3 min + heartbeats for backup, scraper, newsletter, briefing. Tested: Sentry test issue, backup heartbeat Up, FastAPI stop → Down alert → recovered | PR #11 |
| 2026-11-27 | L2: Google OAuth app published (In production; no verification needed for current scopes). Razorpay is still in test mode (L1), so reports can be unlocked without real money                                                                                                                                | —      |
| 2026-11-27 | L5: inbound `support@raivanglobal.com` live as a Google Workspace alias (not forwarding), DKIM on; test mail received                                                                                                                                                                                        | —      |
| 2026-11-27 | Turnstile hostname verified: the production site key issues tokens on `raivanglobal.com` (real keys, not test keys)                                                                                                                                                                                          | —      |
| 2026-11-27 | Admin DB roles deployed to production; forged bypass verified blocked, admin roles see all sessions                                                                                                                                                                                                          | PR #9  |
| 2026-11-27 | Admin audit-limit exemption, IST times in alert email and PDF, schema test points at the right DB                                                                                                                                                                                                            | PR #8  |
| 2026-11-27 | Local DB brought in line with production (RLS on, least-privilege roles, fresh passwords)                                                                                                                                                                                                                    | —      |
| 2026-11-26 | Report ready/failed emails live via Resend                                                                                                                                                                                                                                                                   | PR #7  |
| 2026-11-26 | Production stack on the VPS: Caddy HTTPS, Postgres TLS, hourly encrypted backups to R2                                                                                                                                                                                                                       | PR #7  |
| 2026-11-24 | Least-privilege DB roles and enforced per-user isolation                                                                                                                                                                                                                                                     | —      |
