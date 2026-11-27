/**
 * Next.js Sentry setup must never send audit content or personal data (Rule 14).
 * Intent: the real SDK, fed an error with a planted answer and email in every
 * place it could travel (user, request body/headers/cookies/query, extra,
 * breadcrumbs, exception message), sends the error type but none of the
 * planted values. Also: off without a DSN, and logger.error reaches Sentry.
 */

import * as Sentry from '@sentry/nextjs';
import { createTransport } from '@sentry/core';
import { initSentry } from '@/lib/monitoring/sentry';
import { logger } from '@/lib/logger';

const SECRET_ANSWER = 'No CCTV covers the rear gate after 10pm';
const EMAIL = 'owner@example.com';
const FAKE_DSN = 'https://public@o0.ingest.example.invalid/1';

let sent: string[] = [];

function captureTransport(options: Parameters<typeof createTransport>[0]) {
  return createTransport(options, async (request) => {
    sent.push(
      typeof request.body === 'string' ? request.body : Buffer.from(request.body).toString(),
    );
    return { statusCode: 200 };
  });
}

async function payload(): Promise<string> {
  await Sentry.flush(2000);
  return sent.join('\n');
}

beforeEach(() => {
  sent = [];
});

afterAll(async () => {
  await Sentry.close();
});

describe('initSentry', () => {
  // Must run first: later tests start a client.
  it('does not start Sentry without a DSN', () => {
    expect(initSentry({ dsn: '' })).toBe(false);
    expect(Sentry.getClient()).toBeUndefined();
  });

  it('reports the error but none of the planted audit content', async () => {
    initSentry({ dsn: FAKE_DSN, transport: captureTransport });

    Sentry.withScope((scope) => {
      scope.setUser({ email: EMAIL, id: 'user-123' });
      scope.setExtra('answer', SECRET_ANSWER);
      scope.addBreadcrumb({ message: `answer: ${SECRET_ANSWER}` });
      scope.setSDKProcessingMetadata({
        normalizedRequest: {
          method: 'POST',
          url: `https://raivanglobal.com/api/questionnaire/answer?email=${EMAIL}`,
          data: JSON.stringify({ answer: SECRET_ANSWER }),
          headers: { cookie: 'authjs.session-token=sess-secret', 'x-user-email': EMAIL },
          cookies: { 'authjs.session-token': 'sess-secret' },
          query_string: `email=${EMAIL}`,
        },
      });
      Sentry.captureException(new TypeError(`cannot score answer for ${EMAIL}`));
    });

    const body = await payload();
    expect(body).toContain('TypeError');
    expect(body).toContain('/api/questionnaire/answer');
    expect(body).not.toContain(SECRET_ANSWER);
    expect(body).not.toContain(EMAIL);
    expect(body).not.toContain('sess-secret');
    expect(body).not.toContain('user-123');
  });

  it('sends logger.error messages, PII-scrubbed', async () => {
    initSentry({ dsn: FAKE_DSN, transport: captureTransport });
    logger.error(`Payment webhook failed for ${EMAIL}`, 'payment', { answer: SECRET_ANSWER });

    const body = await payload();
    expect(body).toContain('Payment webhook failed');
    expect(body).not.toContain(EMAIL);
    expect(body).not.toContain(SECRET_ANSWER);
  });
});
