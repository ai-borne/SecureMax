-- RLS Step 2 of 2: enforce per-tenant isolation for the application roles.
--
-- Step 1 (20261124120000_least_privilege_db_roles) added a temporary
-- permissive policy so web_app/app_user kept full visibility while no code set
-- a tenant context. All tenant-table access now runs inside:
--   Next.js  — withUserContext(userId, …) / withRlsBypass(…)   (src/lib/db/with-user-context.ts)
--   FastAPI  — get_user_db / get_bypass_db / acquire_for_tenant (ai-service/db.py)
-- so the only remaining policies are the tenant-isolation ones from migration 006.
-- A query without context now sees zero tenant rows (fail closed).

DROP POLICY IF EXISTS step1_app_roles_full_access ON audit_sessions;
DROP POLICY IF EXISTS step1_app_roles_full_access ON session_events;
DROP POLICY IF EXISTS step1_app_roles_full_access ON report_artifacts;
