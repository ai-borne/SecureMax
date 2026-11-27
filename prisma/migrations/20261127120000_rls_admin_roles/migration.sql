-- Cross-tenant (admin) access moves from a session setting to separate login roles.
--
-- Before: every tenant policy had `current_setting('app.bypass_rls') = 'on' OR …`.
-- Any connection could run set_config('app.bypass_rls', 'on'), so a SQL injection
-- or a code bug in a user path could read every user's audit data.
--
-- After: the tenant policies key on app.current_user_id ONLY. Cross-tenant
-- reads/writes need a connection authenticated as one of these roles, which
-- have their own passwords (scripts/provision-db-roles.sh):
--
--   web_admin  Next.js admin + service paths (withRlsBypass). Inherits web_app grants.
--   app_admin  FastAPI admin-regenerate + startup recovery. Inherits app_user grants.
--
-- web_app / app_user are NOT members of the admin roles, so they cannot
-- SET ROLE into them. Verified by scripts/verify-db-roles.sql.

-- ----- roles (NOLOGIN here; passwords are never set in migrations) ------------
DO $$
DECLARE r text;
BEGIN
  FOREACH r IN ARRAY ARRAY['web_admin', 'app_admin'] LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
      EXECUTE format('CREATE ROLE %I NOLOGIN', r);
    END IF;
    EXECUTE format('ALTER ROLE %I NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS NOREPLICATION', r);
  END LOOP;
END $$;

-- Same table privileges as the base role, via inheritance (no grants of their own).
GRANT web_app TO web_admin;
GRANT app_user TO app_admin;

-- ----- tenant policies: no session-setting escape hatch ----------------------
DROP POLICY IF EXISTS audit_sessions_tenant_isolation ON "audit_sessions";
CREATE POLICY audit_sessions_tenant_isolation ON "audit_sessions"
  USING ("user_id" = current_setting('app.current_user_id', true))
  WITH CHECK ("user_id" = current_setting('app.current_user_id', true));

DROP POLICY IF EXISTS session_events_tenant_isolation ON "session_events";
CREATE POLICY session_events_tenant_isolation ON "session_events"
  USING (EXISTS (
    SELECT 1 FROM "audit_sessions" s
    WHERE s.id = "session_events".session_id
      AND s.user_id = current_setting('app.current_user_id', true)))
  WITH CHECK (EXISTS (
    SELECT 1 FROM "audit_sessions" s
    WHERE s.id = "session_events".session_id
      AND s.user_id = current_setting('app.current_user_id', true)));

DROP POLICY IF EXISTS report_artifacts_tenant_isolation ON "report_artifacts";
CREATE POLICY report_artifacts_tenant_isolation ON "report_artifacts"
  USING (EXISTS (
    SELECT 1 FROM "audit_sessions" s
    WHERE s.id = "report_artifacts".session_id
      AND s.user_id = current_setting('app.current_user_id', true)))
  WITH CHECK (EXISTS (
    SELECT 1 FROM "audit_sessions" s
    WHERE s.id = "report_artifacts".session_id
      AND s.user_id = current_setting('app.current_user_id', true)));

-- ----- admin policies: full access, only for the admin login roles ------------
DROP POLICY IF EXISTS audit_sessions_admin_access ON "audit_sessions";
CREATE POLICY audit_sessions_admin_access ON "audit_sessions"
  TO web_admin, app_admin USING (true) WITH CHECK (true);

DROP POLICY IF EXISTS session_events_admin_access ON "session_events";
CREATE POLICY session_events_admin_access ON "session_events"
  TO web_admin, app_admin USING (true) WITH CHECK (true);

DROP POLICY IF EXISTS report_artifacts_admin_access ON "report_artifacts";
CREATE POLICY report_artifacts_admin_access ON "report_artifacts"
  TO web_admin, app_admin USING (true) WITH CHECK (true);
