/**
 * Server-side error reporting to Sentry, with audit content kept on the server
 * (Rule 14). Only the error type, a PII-scrubbed message, the stack and the
 * request method + path leave: no user, bodies, headers, cookies, query
 * strings, local variables, extra context or breadcrumbs. No browser SDK and
 * no session replay. Off when SENTRY_DSN is unset (local dev, CI, tests).
 */

import 'server-only';

import * as Sentry from '@sentry/nextjs';
import type { ErrorEvent } from '@sentry/nextjs';
import { env } from '@/lib/env';
import { setErrorReporter, sanitize } from '@/lib/logger';

type InitOverrides = {
  dsn?: string;
  /** Tests only: capture envelopes instead of sending them. */
  transport?: Sentry.NodeOptions['transport'];
};

export function scrubEvent(event: ErrorEvent): ErrorEvent {
  delete event.user;
  delete event.extra;
  delete event.breadcrumbs;
  delete event.server_name;
  if (event.request) {
    const { method, url } = event.request;
    event.request = { method, url: url?.split('?')[0] };
  }
  for (const exc of event.exception?.values ?? []) {
    if (exc.value) exc.value = sanitize(exc.value);
    for (const frame of exc.stacktrace?.frames ?? []) delete frame.vars;
  }
  if (event.message) event.message = sanitize(event.message);
  if (event.logentry?.message) event.logentry.message = sanitize(event.logentry.message);
  delete event.logentry?.params;
  return event;
}

/** Starts Sentry if a DSN is configured. Returns whether it started. */
export function initSentry(overrides: InitOverrides = {}): boolean {
  const dsn = overrides.dsn ?? env.SENTRY_DSN;
  if (!dsn) return false;

  Sentry.init({
    dsn,
    environment: env.SENTRY_ENVIRONMENT || 'production',
    dataCollection: {
      userInfo: false,
      cookies: false,
      httpHeaders: false,
      httpBodies: [],
      urlQueryParams: false,
      genAI: { inputs: false, outputs: false },
      databaseQueryData: false,
      stackFrameVariables: false,
      frameContextLines: 0,
    },
    maxBreadcrumbs: 0,
    tracesSampleRate: 0,
    beforeSend: scrubEvent,
    ...(overrides.transport ? { transport: overrides.transport } : {}),
  });

  // Errors that routes catch and log never reach onRequestError; send them too.
  setErrorReporter((message, context) => {
    Sentry.captureMessage(message, { level: 'error', tags: { context: context ?? 'app' } });
  });
  return true;
}
