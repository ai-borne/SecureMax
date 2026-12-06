-- S12: a plain UNIQUE (provider, status) allowed only ONE rotated and ONE revoked key per
-- provider, so the second rotation/revocation failed. Only ACTIVE needs to be unique.
DROP INDEX IF EXISTS "api_keys_provider_status_key";
CREATE UNIQUE INDEX "api_keys_one_active_per_provider" ON "api_keys"("provider") WHERE "status" = 'active';
