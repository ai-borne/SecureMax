-- Least-privilege application roles (CLAUDE.md Rule 16) — SSOT for all app grants.
--
-- Before this migration, most grants lived only in hand-provisioned databases,
-- so a fresh bootstrap produced roles with no access and both services fell
-- back to connecting as the `postgres` superuser (which bypasses RLS entirely).
--
-- This migration resets every application role to exactly the privileges the
-- code uses (inventoried from src/ Prisma calls and ai-service/ SQL):
--
--   web_app      Next.js (Prisma). Full app CRUD, no DDL, no superuser.
--   app_user     FastAPI main pool. Audit writes, reports, newsletters, seeds.
--   scraper_user FastAPI scraper pool. threat_intel + scraper_runs only.
--   ai_readonly  Analytics / Claude queries. SELECT only.
--
-- Roles are created NOLOGIN here. Passwords are NEVER set in migrations — run
-- scripts/provision-db-roles.sh after `prisma migrate deploy`.
--
-- Future migrations that add a table MUST grant it to web_app (and any other
-- role that needs it); scripts/verify-db-roles.sql fails CI otherwise.

-- ----- roles -----------------------------------------------------------------
DO $$
DECLARE r text;
BEGIN
  FOREACH r IN ARRAY ARRAY['web_app', 'app_user', 'scraper_user', 'ai_readonly'] LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
      EXECUTE format('CREATE ROLE %I NOLOGIN', r);
    END IF;
    -- Strip any elevated attributes a hand-provisioned DB may have granted.
    EXECUTE format('ALTER ROLE %I NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS NOREPLICATION', r);
  END LOOP;
END $$;

-- ----- reset: start every role from zero (also clears column-level grants) -----
REVOKE ALL ON ALL TABLES IN SCHEMA public FROM web_app, app_user, scraper_user, ai_readonly;
REVOKE CREATE ON SCHEMA public FROM web_app, app_user, scraper_user, ai_readonly;
GRANT USAGE ON SCHEMA public TO web_app, app_user, scraper_user, ai_readonly;

-- ----- web_app (Next.js) -------------------------------------------------------
GRANT SELECT, INSERT, UPDATE ON
  users, accounts, sessions, verification_tokens,
  audit_sessions, report_artifacts, report_jobs, question_nodes,
  cpp_chunks, threat_intel, linkedin_posts,
  newsletters, newsletter_posts, newsletter_generation_jobs,
  coupon_codes, enterprise_leads, follow_up_reminders, scraper_runs,
  webhook_logs, api_keys, api_key_audits
TO web_app;

-- NextAuth adapter rotates/deletes these.
GRANT DELETE ON accounts, sessions, verification_tokens TO web_app;
-- DPDPA erasure (src/app/api/user/erasure/route.ts) deletes report PDFs.
GRANT DELETE ON report_artifacts TO web_app;

-- Append-only audit trails (Rule 15).
GRANT SELECT, INSERT ON admin_actions TO web_app;
GRANT SELECT ON session_events TO web_app;
-- DPDPA erasure anonymises answers in place; only these three columns are
-- writable, so question ids, citations and timestamps stay immutable.
GRANT UPDATE (answer_encrypted, ai_reasoning_encrypted, anonymised_at)
  ON session_events TO web_app;

-- ----- app_user (FastAPI) ------------------------------------------------------
-- Reads everything except auth tokens and third-party API keys.
GRANT SELECT ON
  users, audit_sessions, session_events, report_artifacts, report_jobs,
  question_nodes, cpp_chunks, threat_intel, linkedin_posts,
  newsletters, newsletter_posts, newsletter_generation_jobs,
  coupon_codes, enterprise_leads, follow_up_reminders, scraper_runs,
  admin_actions, webhook_logs
TO app_user;

GRANT INSERT, UPDATE ON
  audit_sessions, report_artifacts, report_jobs, cpp_chunks, question_nodes,
  newsletters, newsletter_posts, newsletter_generation_jobs
TO app_user;
GRANT INSERT ON session_events, linkedin_posts TO app_user;
-- Questionnaire writes city/country back to the user row (was migration 015).
GRANT UPDATE (city, country) ON users TO app_user;

-- ----- scraper_user ------------------------------------------------------------
GRANT SELECT, INSERT, UPDATE ON threat_intel, scraper_runs TO scraper_user;

-- ----- ai_readonly -------------------------------------------------------------
GRANT SELECT ON
  users, audit_sessions, session_events, report_artifacts, report_jobs,
  question_nodes, cpp_chunks, threat_intel, linkedin_posts,
  newsletters, newsletter_posts, newsletter_generation_jobs,
  coupon_codes, enterprise_leads, follow_up_reminders, scraper_runs,
  admin_actions, webhook_logs
TO ai_readonly;

-- ----- RLS transition (Step 1 of 2) --------------------------------------------
-- No application code sets app.current_user_id yet, so without these policies
-- the non-owner app roles would see zero tenant rows. These permissive policies
-- keep today's behaviour while removing superuser connections.
-- TODO(rls-step-2): wire withUserContext / FastAPI tenant context, then drop
-- these three policies in a follow-up migration.
DROP POLICY IF EXISTS step1_app_roles_full_access ON audit_sessions;
CREATE POLICY step1_app_roles_full_access ON audit_sessions
  TO web_app, app_user USING (true) WITH CHECK (true);

DROP POLICY IF EXISTS step1_app_roles_full_access ON session_events;
CREATE POLICY step1_app_roles_full_access ON session_events
  TO web_app, app_user USING (true) WITH CHECK (true);

DROP POLICY IF EXISTS step1_app_roles_full_access ON report_artifacts;
CREATE POLICY step1_app_roles_full_access ON report_artifacts
  TO web_app, app_user USING (true) WITH CHECK (true);
