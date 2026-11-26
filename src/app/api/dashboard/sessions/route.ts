/**
 * Dashboard sessions endpoint — returns all audit sessions for the current user.
 */

import { requireAuth, unauthorizedResponse, apiSuccess, apiError } from '@/lib/api';
import { withUserContext } from '@/lib/db/with-user-context';

export async function GET() {
  const session = await requireAuth();
  if (!session) return unauthorizedResponse();

  try {
    const userId = session.user.id;
    const raw = await withUserContext(userId, (tx) =>
      tx.auditSession.findMany({
        where: { userId },
        orderBy: { createdAt: 'desc' },
        select: {
          id: true,
          status: true,
          track: true,
          paid: true,
          reportReady: true,
          createdAt: true,
          _count: { select: { events: true } },
          reportJob: { select: { id: true, status: true } },
        },
      }),
    );

    const sessions = raw.map((s) => ({
      id: s.id,
      status: s.status,
      track: s.track,
      paid: s.paid,
      reportReady: s.reportReady,
      questionsAnswered: s._count.events,
      createdAt: s.createdAt.toISOString(),
      reportJobId: s.reportJob?.id ?? null,
      reportStatus: s.reportJob?.status ?? null,
    }));

    return apiSuccess({ sessions });
  } catch {
    return apiError('Failed to load sessions', 500);
  }
}
