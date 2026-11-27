\set ON_ERROR_STOP on

-- Minimal stand-ins for the three tenant tables.
CREATE TABLE "audit_sessions" (id text PRIMARY KEY, user_id text NOT NULL);
CREATE TABLE "session_events" (id text PRIMARY KEY, session_id text NOT NULL);
CREATE TABLE "report_artifacts" (id text PRIMARY KEY, session_id text NOT NULL);

-- ----- policies (identical to migration 20261127120000_rls_admin_roles) -----
ALTER TABLE "audit_sessions" ENABLE ROW LEVEL SECURITY;
ALTER TABLE "session_events" ENABLE ROW LEVEL SECURITY;
ALTER TABLE "report_artifacts" ENABLE ROW LEVEL SECURITY;

CREATE POLICY audit_sessions_tenant_isolation ON "audit_sessions"
  USING ("user_id" = current_setting('app.current_user_id', true))
  WITH CHECK ("user_id" = current_setting('app.current_user_id', true));

CREATE POLICY session_events_tenant_isolation ON "session_events"
  USING (EXISTS (SELECT 1 FROM "audit_sessions" s
    WHERE s.id = "session_events".session_id
      AND s.user_id = current_setting('app.current_user_id', true)));

CREATE POLICY report_artifacts_tenant_isolation ON "report_artifacts"
  USING (EXISTS (SELECT 1 FROM "audit_sessions" s
    WHERE s.id = "report_artifacts".session_id
      AND s.user_id = current_setting('app.current_user_id', true)));

-- ----- seed two tenants -----
INSERT INTO "audit_sessions"(id, user_id) VALUES ('sA','userA'), ('sB','userB');
INSERT INTO "session_events"(id, session_id) VALUES ('eA','sA'), ('eB','sB');
INSERT INTO "report_artifacts"(id, session_id) VALUES ('rA','sA'), ('rB','sB');

-- ----- a non-owner role that is subject to RLS -----
DROP ROLE IF EXISTS rls_admin;
DROP ROLE IF EXISTS rls_app;
CREATE ROLE rls_app NOLOGIN;
GRANT SELECT, INSERT, UPDATE, DELETE ON "audit_sessions","session_events","report_artifacts" TO rls_app;

-- ----- the admin role: inherits rls_app, plus full-access policies -----
CREATE ROLE rls_admin NOLOGIN;
GRANT rls_app TO rls_admin;
CREATE POLICY audit_sessions_admin_access ON "audit_sessions" TO rls_admin USING (true) WITH CHECK (true);
CREATE POLICY session_events_admin_access ON "session_events" TO rls_admin USING (true) WITH CHECK (true);
CREATE POLICY report_artifacts_admin_access ON "report_artifacts" TO rls_admin USING (true) WITH CHECK (true);

-- ========== ASSERTIONS ==========
-- (1) Owner bypasses RLS (no FORCE): sees both rows.
DO $$ BEGIN
  IF (SELECT count(*) FROM "audit_sessions") <> 2 THEN
    RAISE EXCEPTION 'FAIL owner-bypass: expected 2 sessions, got %', (SELECT count(*) FROM "audit_sessions");
  END IF;
END $$;

SET ROLE rls_app;

-- (2) No context set -> deny by default (0 rows).
DO $$ BEGIN
  IF (SELECT count(*) FROM "audit_sessions") <> 0 THEN
    RAISE EXCEPTION 'FAIL no-context: expected 0 sessions, got %', (SELECT count(*) FROM "audit_sessions");
  END IF;
END $$;

-- (3) userA context -> sees only its own session/event/artifact.
SET app.current_user_id = 'userA';
DO $$ BEGIN
  IF (SELECT count(*) FROM "audit_sessions") <> 1
     OR (SELECT min(id) FROM "audit_sessions") <> 'sA' THEN
    RAISE EXCEPTION 'FAIL userA sessions isolation';
  END IF;
  IF (SELECT count(*) FROM "session_events") <> 1
     OR (SELECT min(id) FROM "session_events") <> 'eA' THEN
    RAISE EXCEPTION 'FAIL userA events isolation';
  END IF;
  IF (SELECT count(*) FROM "report_artifacts") <> 1
     OR (SELECT min(id) FROM "report_artifacts") <> 'rA' THEN
    RAISE EXCEPTION 'FAIL userA artifacts isolation';
  END IF;
END $$;

-- (4) userA cannot write a row owned by userB (WITH CHECK).
DO $$ BEGIN
  BEGIN
    INSERT INTO "audit_sessions"(id, user_id) VALUES ('sX','userB');
    RAISE EXCEPTION 'FAIL with-check: cross-tenant insert was allowed';
  EXCEPTION WHEN insufficient_privilege THEN
    NULL; -- expected: RLS WITH CHECK violation
  END;
END $$;

-- (5) The old escape hatch is dead: setting app.bypass_rls changes nothing.
SET app.bypass_rls = 'on';
DO $$ BEGIN
  IF (SELECT count(*) FROM "audit_sessions") <> 1 THEN
    RAISE EXCEPTION 'FAIL forged-bypass: app role saw % sessions', (SELECT count(*) FROM "audit_sessions");
  END IF;
END $$;
RESET app.bypass_rls;
RESET app.current_user_id;

-- (6) The app role cannot become the admin role. (SET ROLE is checked against
--     the session's login user — a superuser here — so check membership.)
RESET ROLE;
DO $$ BEGIN
  IF pg_has_role('rls_app', 'rls_admin', 'MEMBER') THEN
    RAISE EXCEPTION 'FAIL set-role: rls_app can switch to rls_admin';
  END IF;
END $$;

-- (7) Admin role sees and writes every tenant (admin/service path).
SET ROLE rls_admin;
DO $$ BEGIN
  IF (SELECT count(*) FROM "audit_sessions") <> 2
     OR (SELECT count(*) FROM "session_events") <> 2
     OR (SELECT count(*) FROM "report_artifacts") <> 2 THEN
    RAISE EXCEPTION 'FAIL admin: expected 2 rows per table';
  END IF;
  UPDATE "audit_sessions" SET user_id = user_id WHERE id = 'sB';
END $$;
RESET ROLE;
DROP OWNED BY rls_admin;
DROP ROLE rls_admin;

SELECT 'ALL RLS ASSERTIONS PASSED' AS result;
