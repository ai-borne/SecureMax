/**
 * Monthly audit limit: customers are capped in production; admins are not,
 * so the owner can test the live flow. The role comes from the signed session.
 */

jest.mock('@/lib/auth', () => ({ auth: jest.fn() }));
jest.mock('@/lib/ai-service', () => ({
  aiServiceFetch: jest.fn(),
  AIServiceError: class AIServiceError extends Error {},
}));
jest.mock('@/lib/prisma', () => ({ prisma: { auditSession: { count: jest.fn() } } }));
jest.mock('@/lib/security/turnstile', () => ({ verifyTurnstile: jest.fn() }));

import type { NextRequest } from 'next/server';
import { POST } from '@/app/api/questionnaire/route';
import { auth } from '@/lib/auth';
import { aiServiceFetch } from '@/lib/ai-service';
import { prisma } from '@/lib/prisma';
import { verifyTurnstile } from '@/lib/security/turnstile';
import { LIMITS, LIMITS_ERR, USER_ROLE } from '@/config/strings';

const mockAuth = auth as unknown as jest.Mock;
const mockAiFetch = aiServiceFetch as unknown as jest.Mock;
const mockCount = prisma.auditSession.count as unknown as jest.Mock;
const mockVerify = verifyTurnstile as unknown as jest.Mock;

const start = (body: Record<string, unknown> = {}) =>
  POST({
    nextUrl: { searchParams: new URLSearchParams('action=start') },
    json: async () => ({ track: 'hni', captcha_token: 't', ...body }),
  } as unknown as NextRequest);

const signInAs = (role: string) =>
  mockAuth.mockResolvedValue({ user: { id: 'user-1', email: 'u@test.com', role } });

let env: { restore: () => void };

beforeEach(() => {
  jest.clearAllMocks();
  env = jest.replaceProperty(process.env, 'NODE_ENV', 'production');
  mockVerify.mockResolvedValue(true);
  mockAiFetch.mockResolvedValue({ session_id: 's1' });
  mockCount.mockResolvedValue(LIMITS.MAX_SESSIONS_PER_USER_PER_MONTH);
});

afterEach(() => env.restore());

describe('monthly audit limit', () => {
  it('blocks a customer who has used the limit', async () => {
    signInAs(USER_ROLE.USER);
    const res = await start();
    expect(res.status).toBe(429);
    expect((await res.json()).error).toBe(LIMITS_ERR.SESSION_CAP_REACHED);
    expect(mockAiFetch).not.toHaveBeenCalled();
  });

  it('lets an admin start past the limit', async () => {
    signInAs(USER_ROLE.ADMIN);
    expect((await start()).status).toBe(200);
    expect(mockAiFetch).toHaveBeenCalled();
  });

  it('ignores a role supplied by the client', async () => {
    signInAs(USER_ROLE.USER);
    expect((await start({ role: USER_ROLE.ADMIN })).status).toBe(429);
  });

  it('still requires admins to pass the bot check', async () => {
    signInAs(USER_ROLE.ADMIN);
    mockVerify.mockResolvedValue(false);
    expect((await start()).status).toBe(403);
    expect(mockAiFetch).not.toHaveBeenCalled();
  });
});
