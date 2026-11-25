/**
 * Dashboard stats aggregation — all KPI queries in one place.
 * MVVM service layer: route delegates here, never queries Prisma directly.
 */

import { withRlsBypass } from '@/lib/db/with-user-context';
import { LEAD_STATUS, SCRAPER_RUN_STATUS } from '@/config/admin-strings';
import { SESSION_STATUS } from '@/config/strings';

export interface DashboardStats {
  activeSessions: number;
  completedSessions: number;
  pendingLeads: number;
  totalLeads: number;
  reportsGenerated: number;
  totalArticles: number;
  scraperHealthy: boolean;
}

export async function getDashboardStats(): Promise<DashboardStats> {
  // RLS bypass: admin KPIs aggregate across all tenants.
  const [
    activeSessions,
    completedSessions,
    pendingLeads,
    totalLeads,
    reportsGenerated,
    totalArticles,
    latestScraperRun,
  ] = await withRlsBypass((tx) =>
    Promise.all([
      tx.auditSession.count({ where: { status: SESSION_STATUS.IN_PROGRESS } }),
      tx.auditSession.count({ where: { status: SESSION_STATUS.COMPLETED } }),
      tx.enterpriseLead.count({ where: { status: LEAD_STATUS.NEW } }),
      tx.enterpriseLead.count(),
      tx.reportArtifact.count(),
      tx.threatIntel.count({ where: { softDeleted: false } }),
      tx.scraperRun.findFirst({ orderBy: { startedAt: 'desc' } }),
    ]),
  );

  const scraperHealthy = latestScraperRun
    ? latestScraperRun.status === SCRAPER_RUN_STATUS.COMPLETED
    : true;

  return {
    activeSessions,
    completedSessions,
    pendingLeads,
    totalLeads,
    reportsGenerated,
    totalArticles,
    scraperHealthy,
  };
}
