/**
 * RLS Step 2 intent tests: user paths bind the *authenticated* user's tenant
 * context; admin paths explicitly bypass; nothing queries tenant tables on the
 * bare client. With the step-1 permissive policy dropped, a missed wrapper means
 * "zero rows" in production — these tests catch it before then.
 */

import { readdirSync, readFileSync, statSync } from 'fs';
import { join } from 'path';

const withUserContext = jest.fn((_userId: string, fn: (tx: unknown) => unknown) => fn(prismaMock));
const withRlsBypass = jest.fn((fn: (tx: unknown) => unknown) => fn(prismaMock));
jest.mock('@/lib/db/with-user-context', () => ({
  withUserContext: (u: string, fn: (tx: unknown) => unknown) => withUserContext(u, fn),
  withRlsBypass: (fn: (tx: unknown) => unknown) => withRlsBypass(fn),
}));

// Any model / any method → a mock resolving to an empty-but-valid shape.
const EMPTY: Record<string, unknown> = {
  count: 0,
  findMany: [],
  groupBy: [],
  findFirst: null,
  findUnique: null,
  updateMany: { count: 0 },
};
const prismaMock: unknown = new Proxy(
  {},
  {
    get: () =>
      new Proxy(
        {},
        { get: (_m, method: string) => jest.fn().mockResolvedValue(EMPTY[method] ?? {}) },
      ),
  },
);
jest.mock('@/lib/prisma', () => ({ prisma: prismaMock }));

const mockAuth = jest.fn();
jest.mock('@/lib/auth', () => ({ auth: () => mockAuth() }));

const USER = 'user-authenticated';

beforeEach(() => {
  withUserContext.mockClear();
  withRlsBypass.mockClear();
  mockAuth.mockResolvedValue({ user: { id: USER, role: 'user', track: 'hni', consentAt: 'x' } });
});

function expectUserScoped() {
  expect(withUserContext).toHaveBeenCalled();
  for (const [userId] of withUserContext.mock.calls) expect(userId).toBe(USER);
  expect(withRlsBypass).not.toHaveBeenCalled();
}

function expectAdminBypass() {
  expect(withRlsBypass).toHaveBeenCalled();
  expect(withUserContext).not.toHaveBeenCalled();
}

describe('user paths bind the authenticated tenant', () => {
  it('dashboard session list', async () => {
    const { GET } = await import('@/app/api/dashboard/sessions/route');
    await GET();
    expectUserScoped();
  });

  it('DPDPA erasure', async () => {
    const { POST } = await import('@/app/api/user/erasure/route');
    await POST();
    expectUserScoped();
  });

  it('payment unlock is scoped to the payer (order id alone cannot unlock)', async () => {
    const { persistPaymentUnlock } = await import('@/lib/payment/payment-service');
    await persistPaymentUnlock('order_1', USER);
    expectUserScoped();
  });

  it('coupon redemption is a user path, not an admin bypass', async () => {
    const { redeemCoupon } = await import('@/lib/admin/coupon-service');
    await redeemCoupon('CODE', USER, 'sess-1');
    expectUserScoped();
  });
});

describe('admin paths explicitly bypass', () => {
  it.each([
    ['stats', async () => (await import('@/lib/admin/stats-service')).getDashboardStats()],
    ['sessions', async () => (await import('@/lib/admin/sessions-service')).getSessions()],
    ['reports', async () => (await import('@/lib/admin/reports-service')).getReports()],
    ['followups', async () => (await import('@/lib/admin/followup-service')).getFollowUpList()],
    ['funnel', async () => (await import('@/lib/admin/analytics-service')).getFunnelMetrics()],
    [
      'users',
      async () => (await import('@/lib/admin/users-service')).getUsers({ page: 1, limit: 10 }),
    ],
  ])('%s', async (_name, run) => {
    await run();
    expectAdminBypass();
  });
});

describe('static guard: no tenant-table query on the bare client', () => {
  const ROOT = join(process.cwd(), 'src');
  const SKIP = new Set(['generated', '__tests__', '__mocks__']);

  function sourceFiles(dir: string): string[] {
    return readdirSync(dir).flatMap((name) => {
      const p = join(dir, name);
      if (statSync(p).isDirectory()) return SKIP.has(name) ? [] : sourceFiles(p);
      return /\.(ts|tsx)$/.test(name) && !/\.test\./.test(name) ? [p] : [];
    });
  }

  it('prisma.auditSession / sessionEvent / reportArtifact are never used directly', () => {
    const offenders = sourceFiles(ROOT).filter((f) =>
      /\bprisma\.(auditSession|sessionEvent|reportArtifact)\./.test(readFileSync(f, 'utf-8')),
    );
    expect(offenders).toEqual([]);
  });

  it('files reading tenant tables via relations import the RLS helpers', () => {
    const offenders = sourceFiles(ROOT).filter((f) => {
      const src = readFileSync(f, 'utf-8');
      const touchesRelation = /\bauditSessions\s*:|_count:\s*\{\s*select:\s*\{\s*events/.test(src);
      return touchesRelation && !src.includes('@/lib/db/with-user-context');
    });
    expect(offenders).toEqual([]);
  });
});
