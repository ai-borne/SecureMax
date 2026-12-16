/**
 * S8 regression: every questionnaire call must reach FastAPI as the signed-in user.
 * Runs the REAL aiServiceFetch + signer (only the network and auth are faked) so a route that
 * forgets to pass the user would be signed as `system` and refused by FastAPI (403).
 */

import { generateKeyPairSync } from 'crypto';

jest.mock('@/lib/auth', () => ({ auth: jest.fn() }));
jest.mock('@/lib/prisma', () => ({ prisma: { auditSession: { count: jest.fn() } } }));
jest.mock('@/lib/db/with-user-context', () => ({
  withUserContext: (_id: string, fn: (tx: unknown) => unknown) =>
    fn({ auditSession: { count: async () => 0 } }),
}));
jest.mock('@/lib/security/turnstile', () => ({
  verifyTurnstile: jest.fn().mockResolvedValue(true),
}));

import type { NextRequest } from 'next/server';
import { POST } from '@/app/api/questionnaire/route';
import { auth } from '@/lib/auth';

const SESSION = 'a8f2c812-daeb-43d1-ab05-dc75ab10a520';
const fetchMock = jest.fn();

const call = (action: string, body: Record<string, unknown>) =>
  POST({
    nextUrl: { searchParams: new URLSearchParams(`action=${action}`) },
    json: async () => body,
  } as unknown as NextRequest);

const claimsOf = (init: RequestInit) => {
  const bearer = (init.headers as Record<string, string>).Authorization;
  return JSON.parse(
    Buffer.from(bearer.replace('Bearer ', '').split('.')[1], 'base64url').toString(),
  );
};

beforeEach(() => {
  jest.clearAllMocks();
  const { privateKey } = generateKeyPairSync('ed25519');
  process.env.SERVICE_TOKEN_PRIVATE_KEY = privateKey
    .export({ format: 'der', type: 'pkcs8' })
    .toString('base64');
  process.env.SERVICE_TOKEN_KID = 'k1';
  (auth as unknown as jest.Mock).mockResolvedValue({
    user: { id: 'user-1', email: 'u@test.com', role: 'user' },
  });
  fetchMock.mockResolvedValue(new Response(JSON.stringify({ ok: true }), { status: 200 }));
  global.fetch = fetchMock as unknown as typeof fetch;
});

afterEach(() => {
  delete process.env.SERVICE_TOKEN_PRIVATE_KEY;
  delete process.env.SERVICE_TOKEN_KID;
});

const CASES: [string, Record<string, unknown>, string][] = [
  ['start', { track: 'hni', captcha_token: 't' }, '/questionnaire/start'],
  [
    'answer',
    { session_id: SESSION, question_id: 'hni_q1_property_type', answer: 'villa' },
    '/questionnaire/answer',
  ],
  ['resume', { session_id: SESSION }, '/questionnaire/resume'],
  ['abandon', { session_id: SESSION }, `/questionnaire/${SESSION}/abandon`],
];

describe('questionnaire calls to FastAPI', () => {
  it.each(CASES)(
    '%s is signed as the signed-in user, not as system',
    async (action, body, path) => {
      const res = await call(action, body);
      expect(res.status).toBe(200);
      const [url, init] = fetchMock.mock.calls[0];
      expect(String(url)).toContain(path);
      expect(claimsOf(init)).toMatchObject({ sub: 'user-1', role: 'user', htp: path });
    },
  );
});
