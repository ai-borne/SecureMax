/**
 * Next.js instrumentation hook — runs once when the server process boots.
 * Validates the server environment so misconfiguration fails loud before any
 * request is served (production only; no-op in dev/test), then starts error
 * reporting (off unless SENTRY_DSN is set).
 */

import * as Sentry from '@sentry/nextjs';

export async function register() {
  if (process.env.NEXT_RUNTIME === 'nodejs') {
    const { validateServerEnv } = await import('@/lib/env');
    validateServerEnv();
    const { initSentry } = await import('@/lib/monitoring/sentry');
    initSentry();
  }
}

/** Uncaught errors in server components, route handlers and actions. No-op when Sentry is off. */
export const onRequestError = Sentry.captureRequestError;
