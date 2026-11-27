/**
 * Public health check polled by the external uptime monitor.
 * 200 only when the database and the AI service (which checks its own DB pool)
 * both answer. Unauthenticated, so the body never says which part failed —
 * the reason goes to the server log only. Rate-limited by src/proxy.ts like
 * every /api route (100/min per IP).
 */

import { apiSuccess } from '@/lib/api/response';
import { prisma } from '@/lib/prisma';
import { aiServiceFetch } from '@/lib/ai-service';
import { logger } from '@/lib/logger';

export const dynamic = 'force-dynamic';

const HEALTH_TIMEOUT_MS = 3_000;

async function check(name: string, probe: () => Promise<unknown>): Promise<boolean> {
  try {
    await probe();
    return true;
  } catch (err) {
    logger.warn(`Health check failed: ${name}`, 'health', { detail: String(err) });
    return false;
  }
}

export async function GET() {
  const results = await Promise.all([
    check('database', () => prisma.$queryRaw`SELECT 1`),
    check('ai-service', () =>
      aiServiceFetch('/health', { method: 'GET', timeoutMs: HEALTH_TIMEOUT_MS }),
    ),
  ]);
  const healthy = results.every(Boolean);
  const res = apiSuccess({ status: healthy ? 'ok' : 'unavailable' }, healthy ? 200 : 503);
  res.headers.set('Cache-Control', 'no-store');
  return res;
}
