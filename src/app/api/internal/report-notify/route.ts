/**
 * POST /api/internal/report-notify — called by the FastAPI service when a report
 * job finishes. Authenticated by an HMAC signature made with INTERNAL_CALLBACK_SECRET
 * (src/lib/internal-callback.ts), not by a user session or the shared service key.
 */

import { NextRequest } from 'next/server';
import { apiError, apiSuccess, validateCuid } from '@/lib/api';
import { env } from '@/lib/env';
import { verifyInternalCallback } from '@/lib/internal-callback';
import { logger } from '@/lib/logger';
import { notifyReportFinished } from '@/lib/report/notify-service';

export async function POST(request: NextRequest) {
  const rawBody = await request.text();
  const signed = verifyInternalCallback({
    secret: env.INTERNAL_CALLBACK_SECRET,
    timestamp: request.headers.get('x-callback-timestamp'),
    signature: request.headers.get('x-callback-signature'),
    rawBody,
  });
  if (!signed) {
    return apiError('Unauthorized', 401);
  }

  let body: { job_id?: unknown } | null = null;
  try {
    body = JSON.parse(rawBody) as { job_id?: unknown };
  } catch {
    body = null;
  }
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
