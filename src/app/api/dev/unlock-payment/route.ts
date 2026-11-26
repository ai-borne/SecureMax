/**
 * DEV-ONLY: Bypass Razorpay and mark an audit session as paid.
 *
 * This endpoint is a hard 404 in production — it only exists to speed up
 * local development of the report download flow without a real Razorpay key.
 *
 * POST /api/dev/unlock-payment  { session_id: string }
 */

import { NextRequest } from 'next/server';
import { requireAuth, unauthorizedResponse, apiSuccess, apiError } from '@/lib/api';
import { withUserContext } from '@/lib/db/with-user-context';

export async function POST(request: NextRequest) {
  if (process.env.NODE_ENV === 'production') {
    return apiError('Not found', 404);
  }

  const session = await requireAuth();
  if (!session) return unauthorizedResponse();

  let body: { session_id?: string };
  try {
    body = await request.json();
  } catch {
    return apiError('Invalid JSON body');
  }

  const { session_id } = body;
  if (!session_id || typeof session_id !== 'string') {
    return apiError('session_id is required');
  }

  const reportJob = await withUserContext(session.user.id, async (tx) => {
    const auditSession = await tx.auditSession.findFirst({
      where: { id: session_id, userId: session.user.id },
    });
    if (!auditSession) return undefined;

    await tx.auditSession.update({ where: { id: session_id }, data: { paid: true } });

    // Return the report job ID so the client can redirect to /report/[jobId]/download
    return tx.reportJob.findUnique({ where: { sessionId: session_id }, select: { id: true } });
  });

  if (reportJob === undefined) {
    return apiError('Session not found', 404);
  }

  return apiSuccess({ unlocked: true, session_id, report_job_id: reportJob?.id ?? null });
}
