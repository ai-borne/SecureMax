/**
 * Emails a report's owner once it has finished (ready or failed).
 * The email carries no findings — only a link that requires sign-in.
 */

import 'server-only';

import { sendLeadEmail } from '@/lib/admin/email';
import { withRlsBypass } from '@/lib/db/with-user-context';
import { env } from '@/lib/env';
import { logger } from '@/lib/logger';
import { REPORT_EMAIL } from '@/config/report-strings';
import { APP } from '@/config/strings';

export type NotifyResult = 'sent' | 'skipped' | 'failed';

function buildEmail(status: string, jobId: string) {
  const ready = status === 'completed';
  const copy = ready ? REPORT_EMAIL.READY : REPORT_EMAIL.FAILED;
  const link = `${env.NEXTAUTH_URL || APP.URL}/report/${jobId}/${ready ? 'summary' : 'status'}`;
  return { subject: copy.SUBJECT, body: `${copy.INTRO}\n\n${link}\n\n${REPORT_EMAIL.SIGN_OFF}` };
}

/** RLS bypass: a service-to-service call with no signed-in user. */
export async function notifyReportFinished(jobId: string): Promise<NotifyResult> {
  const claimed = await withRlsBypass(async (tx) => {
    const job = await tx.reportJob.findUnique({
      where: { id: jobId },
      select: {
        status: true,
        notifiedAt: true,
        session: { select: { user: { select: { email: true, anonymisedAt: true } } } },
      },
    });
    if (!job || job.notifiedAt || job.session.user.anonymisedAt) return null;
    if (job.status !== 'completed' && job.status !== 'failed') return null;

    // Claim before sending so concurrent calls cannot send twice.
    const claim = await tx.reportJob.updateMany({
      where: { id: jobId, notifiedAt: null, status: job.status },
      data: { notifiedAt: new Date() },
    });
    return claim.count === 1 ? { status: job.status, to: job.session.user.email } : null;
  });
  if (!claimed) return 'skipped';

  const result = await sendLeadEmail({ to: claimed.to, ...buildEmail(claimed.status, jobId) });
  if (result.success) return 'sent';

  await withRlsBypass((tx) =>
    tx.reportJob.updateMany({ where: { id: jobId }, data: { notifiedAt: null } }),
  );
  logger.error('Report notification not delivered', 'report-notify', { jobId });
  return 'failed';
}
