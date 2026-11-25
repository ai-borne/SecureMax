/**
 * Session management business logic — list, filter, force-close.
 */

import { withRlsBypass } from '@/lib/db/with-user-context';
import { logAdminAction } from './actions';
import { ADMIN_ACTION_TYPE, ADMIN_ENTITY_TYPE, ADMIN_ERR } from '@/config/admin-strings';
import { SESSION_STATUS } from '@/config/strings';

export interface SessionFilters {
  status?: string;
  track?: string;
  userId?: string;
  page?: number;
  limit?: number;
}

export async function getSessions(filters: SessionFilters = {}) {
  const { status, track, userId, page = 1, limit = 50 } = filters;

  const where: Record<string, unknown> = {};
  if (status) where.status = status;
  if (track) where.track = track;
  if (userId) where.userId = userId;

  // RLS bypass: admin session list spans all tenants.
  const [sessions, total] = await withRlsBypass((tx) =>
    Promise.all([
      tx.auditSession.findMany({
        where,
        orderBy: { createdAt: 'desc' },
        skip: (page - 1) * limit,
        take: limit,
        include: {
          user: { select: { email: true, name: true } },
        },
      }),
      tx.auditSession.count({ where }),
    ]),
  );

  return {
    sessions: sessions.map((s) => ({
      id: s.id,
      track: s.track,
      status: s.status,
      paid: s.paid,
      reportReady: s.reportReady,
      userEmail: s.user?.email ?? null,
      userName: s.user?.name ?? null,
      createdAt: s.createdAt.toISOString(),
      updatedAt: s.updatedAt.toISOString(),
    })),
    total,
    page,
    limit,
  };
}

export interface ForceCloseResult {
  success: boolean;
  error?: string;
}

export async function forceCloseSession(
  sessionId: string,
  adminId: string,
): Promise<ForceCloseResult> {
  // RLS bypass: admin force-closes another user's session.
  const error = await withRlsBypass(async (tx) => {
    const session = await tx.auditSession.findUnique({ where: { id: sessionId } });
    if (!session) return ADMIN_ERR.SESSION_NOT_FOUND;
    if (
      session.status === SESSION_STATUS.COMPLETED ||
      session.status === SESSION_STATUS.ABANDONED
    ) {
      return ADMIN_ERR.SESSION_ALREADY_CLOSED;
    }
    await tx.auditSession.update({
      where: { id: sessionId },
      data: { status: SESSION_STATUS.ABANDONED },
    });
    return null;
  });
  if (error) return { success: false, error };

  await logAdminAction({
    adminId,
    actionType: ADMIN_ACTION_TYPE.SESSION_KILLED,
    entityType: ADMIN_ENTITY_TYPE.SESSION,
    entityId: sessionId,
  });

  return { success: true };
}
