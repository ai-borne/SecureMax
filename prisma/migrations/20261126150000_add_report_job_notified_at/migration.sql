-- When the owner was emailed about this job; NULL = not yet. Table-level grants
-- from 20261124120000 already cover the new column.
ALTER TABLE "report_jobs" ADD COLUMN "notified_at" TIMESTAMP(3);
