/**
 * POST /api/internal/report-notify — called by the FastAPI service when a report
 * job finishes. Authenticated by the shared service key, not a user session.
 */

import { timingSafeEqual } from 'crypto';
import { NextRequest } from 'next/server';
import { apiError, apiSuccess, validateCuid } from '@/lib/api';
import { env } from '@/lib/env';
import { logger } from '@/lib/logger';
import { notifyReportFinished } from '@/lib/report/notify-service';

function hasServiceKey(provided: string | null): boolean {
  const expected = Buffer.from(env.AI_SERVICE_KEY);
  const actual = Buffer.from(provided ?? '');
  // An unconfigured key must never match an empty header.
  if (expected.length === 0 || actual.length !== expected.length) return false;
  return timingSafeEqual(actual, expected);
}

export async function POST(request: NextRequest) {
  if (!hasServiceKey(request.headers.get('x-service-key'))) {
    return apiError('Unauthorized', 401);
  }

  const body = (await request.json().catch(() => null)) as { job_id?: unknown } | null;
  const jobId = body?.job_id;
  if (typeof jobId !== 'string' || !validateCuid(jobId)) {
    return apiError('Invalid job_id', 400);
  }

  try {
    const result = await notifyReportFinished(jobId);
    // Non-2xx makes the caller retry.
    if (result === 'failed') return apiError('Email delivery failed', 502);
    return apiSuccess({ result });
  } catch (err) {
    logger.error('Report notification errored', 'report-notify', { detail: String(err) });
    return apiError('Internal server error', 500);
  }
}
