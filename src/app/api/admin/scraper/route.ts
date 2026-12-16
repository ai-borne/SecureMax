/**
 * Admin scraper API -- triggers scraper and returns health.
 * POST = run scraper, GET?action=health = source health
 */

import { NextRequest, NextResponse } from 'next/server';
import { apiSuccess, apiError } from '@/lib/api';
import { verifyAdmin, forbiddenResponse } from '@/lib/admin/auth';
import { aiServiceFetch, AIServiceError } from '@/lib/ai-service';
import { logger } from '@/lib/logger';

function handleServiceError(error: unknown, fallbackMessage: string): NextResponse {
  if (error instanceof AIServiceError) {
    logger.error('AI service error', 'scraper-route', {
      status: error.statusCode,
    });
    const clientStatus = error.statusCode >= 500 ? 503 : error.statusCode;
    return apiError(fallbackMessage, clientStatus);
  }
  logger.error('Unexpected error', 'scraper-route');
  return apiError(fallbackMessage, 503);
}

export async function POST() {
  const admin = await verifyAdmin();
  if (!admin) {
    return forbiddenResponse();
  }
  try {
    // Pipeline runs as a background task in FastAPI; this POST returns in <1 s.
    const result = await aiServiceFetch('/scraper/run', {
      body: {},
      userId: admin.user.id,
      role: 'admin',
    });
    return apiSuccess(result);
  } catch (error) {
    return handleServiceError(error, 'Scraper unavailable — check service logs');
  }
}

export async function GET(request: NextRequest) {
  const admin = await verifyAdmin();
  if (!admin) {
    return forbiddenResponse();
  }
  const asAdmin = { userId: admin.user.id, role: 'admin' } as const;
  const action = request.nextUrl.searchParams.get('action');
  try {
    if (action === 'health') {
      const result = await aiServiceFetch('/scraper/health', { method: 'GET', ...asAdmin });
      return apiSuccess(result);
    }
    const result = await aiServiceFetch('/scraper/articles', { method: 'GET', ...asAdmin });
    return apiSuccess(result);
  } catch (error) {
    return handleServiceError(error, 'Service unavailable — check service logs');
  }
}
