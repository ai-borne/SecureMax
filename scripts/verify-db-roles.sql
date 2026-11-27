-- Least-privilege role verification (Rule 16). Read-only catalog checks.
-- Run against a fully migrated database as the owner:
--   psql "<owner-url>" -v ON_ERROR_STOP=1 -f scripts/verify-db-roles.sql
-- Any violation raises and exits non-zero.

\set ON_ERROR_STOP on

DO $$
DECLARE
  app_roles text[] := ARRAY['web_app', 'app_user', 'scraper_user', 'ai_readonly'];
  secret_tables text[] := ARRAY['accounts', 'sessions', 'verification_tokens', 'api_keys', 'api_key_audits'];
  web_app_delete_ok text[] := ARRAY['accounts', 'sessions', 'verification_tokens', 'report_artifacts'];
  r text;
  t text;
  bad text[] := ARRAY[]::text[];
BEGIN
  -- (1) No app role has elevated attributes or owns a table.
  FOREACH r IN ARRAY app_roles LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
      bad := bad || format('%s: role missing', r);
      CONTINUE;
    END IF;
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r
               AND (rolsuper OR rolbypassrls OR rolcreaterole OR rolcreatedb)) THEN
      bad := bad || format('%s: has elevated attribute', r);
    END IF;
    IF EXISTS (SELECT 1 FROM pg_tables WHERE schemaname = 'public' AND tableowner = r) THEN
      bad := bad || format('%s: owns a table (would bypass RLS)', r);
    END IF;
    IF has_schema_privilege(r, 'public', 'CREATE') THEN
      bad := bad || format('%s: can CREATE in schema public', r);
    END IF;
  END LOOP;

  FOR t IN SELECT tablename FROM pg_tables WHERE schemaname = 'public' LOOP
    FOREACH r IN ARRAY app_roles LOOP
      -- (2) Nobody may TRUNCATE / add triggers / reference.
      IF has_table_privilege(r, format('public.%I', t), 'TRUNCATE')
         OR has_table_privilege(r, format('public.%I', t), 'TRIGGER')
         OR has_table_privilege(r, format('public.%I', t), 'REFERENCES') THEN
        bad := bad || format('%s: TRUNCATE/TRIGGER/REFERENCES on %s', r, t);
      END IF;
      -- (3) DELETE only where explicitly allowed.
      IF has_table_privilege(r, format('public.%I', t), 'DELETE')
         AND NOT (r = 'web_app' AND t = ANY (web_app_delete_ok)) THEN
        bad := bad || format('%s: unexpected DELETE on %s', r, t);
      END IF;
      -- (4) Only web_app may touch auth tokens / API keys.
      IF r <> 'web_app' AND t = ANY (secret_tables)
         AND has_table_privilege(r, format('public.%I', t), 'SELECT') THEN
        bad := bad || format('%s: can read secret table %s', r, t);
      END IF;
    END LOOP;
    -- (5) Every table except migration bookkeeping is readable by web_app
    --     (catches a new migration that forgot to grant web_app).
    IF t <> '_prisma_migrations'
       AND NOT has_table_privilege('web_app', format('public.%I', t), 'SELECT') THEN
      bad := bad || format('web_app: missing SELECT on %s', t);
    END IF;
  END LOOP;

  -- (6) Append-only audit trails (Rule 15).
  FOREACH r IN ARRAY app_roles LOOP
    IF has_table_privilege(r, 'public.admin_actions', 'UPDATE') THEN
      bad := bad || format('%s: can UPDATE admin_actions', r);
    END IF;
    IF has_column_privilege(r, 'public.session_events', 'question_node_id', 'UPDATE')
       OR has_column_privilege(r, 'public.session_events', 'session_id', 'UPDATE')
       OR has_column_privilege(r, 'public.session_events', 'created_at', 'UPDATE') THEN
      bad := bad || format('%s: can rewrite session_events history', r);
    END IF;
  END LOOP;
  -- DPDPA erasure columns stay writable for web_app only.
  IF NOT has_column_privilege('web_app', 'public.session_events', 'answer_encrypted', 'UPDATE') THEN
    bad := bad || 'web_app: erasure cannot anonymise session_events.answer_encrypted'::text;
  END IF;

  -- (7) Read-only role is read-only; scraper is confined.
  FOR t IN SELECT tablename FROM pg_tables WHERE schemaname = 'public' LOOP
    IF has_table_privilege('ai_readonly', format('public.%I', t), 'INSERT,UPDATE') THEN
      bad := bad || format('ai_readonly: can write %s', t);
    END IF;
    IF t NOT IN ('threat_intel', 'scraper_runs')
       AND has_table_privilege('scraper_user', format('public.%I', t), 'SELECT,INSERT,UPDATE') THEN
      bad := bad || format('scraper_user: has access to %s', t);
    END IF;
  END LOOP;

  -- (8) Writes the code actually performs still work (guards over-tightening).
  IF NOT has_table_privilege('app_user', 'public.session_events', 'INSERT')
     OR NOT has_table_privilege('app_user', 'public.audit_sessions', 'INSERT,UPDATE')
     OR NOT has_column_privilege('app_user', 'public.users', 'city', 'UPDATE')
     OR NOT has_table_privilege('scraper_user', 'public.threat_intel', 'INSERT')
     OR NOT has_table_privilege('web_app', 'public.admin_actions', 'INSERT')
     OR NOT has_table_privilege('web_app', 'public.audit_sessions', 'UPDATE') THEN
    bad := bad || 'required write privilege missing'::text;
  END IF;

  -- (9) Admin roles (cross-tenant RLS access) — 20261127120000_rls_admin_roles.
  --     Each inherits exactly one base role and has no grants of its own.
  FOREACH r IN ARRAY ARRAY['web_admin', 'app_admin'] LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
      bad := bad || format('%s: role missing', r);
      CONTINUE;
    END IF;
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r
               AND (rolsuper OR rolbypassrls OR rolcreaterole OR rolcreatedb)) THEN
      bad := bad || format('%s: has elevated attribute', r);
    END IF;
    IF EXISTS (SELECT 1 FROM information_schema.role_table_grants WHERE grantee = r)
       OR EXISTS (SELECT 1 FROM information_schema.role_column_grants WHERE grantee = r) THEN
      bad := bad || format('%s: has direct grants (must only inherit its base role)', r);
    END IF;
  END LOOP;
  IF NOT pg_has_role('web_admin', 'web_app', 'USAGE')
     OR NOT pg_has_role('app_admin', 'app_user', 'USAGE') THEN
    bad := bad || 'admin role does not inherit its base role'::text;
  END IF;
  -- No ordinary app role may reach an admin role (it could SET ROLE into it).
  FOREACH r IN ARRAY app_roles LOOP
    IF pg_has_role(r, 'web_admin', 'MEMBER') OR pg_has_role(r, 'app_admin', 'MEMBER') THEN
      bad := bad || format('%s: is a member of an admin role', r);
    END IF;
  END LOOP;
  -- No policy may honour a session setting as an escape hatch.
  IF EXISTS (SELECT 1 FROM pg_policies WHERE schemaname = 'public'
             AND (coalesce(qual, '') LIKE '%bypass_rls%' OR coalesce(with_check, '') LIKE '%bypass_rls%')) THEN
    bad := bad || 'a policy still honours app.bypass_rls'::text;
  END IF;
  FOREACH t IN ARRAY ARRAY['audit_sessions', 'session_events', 'report_artifacts'] LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_policies WHERE schemaname = 'public' AND tablename = t
                   AND policyname = t || '_admin_access'
                   AND roles @> ARRAY['web_admin', 'app_admin']::name[]
                   AND roles <@ ARRAY['web_admin', 'app_admin']::name[]) THEN
      bad := bad || format('%s: admin policy missing or granted to the wrong roles', t);
    END IF;
  END LOOP;

  IF array_length(bad, 1) > 0 THEN
    RAISE EXCEPTION E'DB role verification FAILED (% issue(s)):\n  %',
      array_length(bad, 1), array_to_string(bad, E'\n  ');
  END IF;
  RAISE NOTICE 'DB role verification passed.';
END $$;
