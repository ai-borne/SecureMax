/**
 * S3 — admin sessions can be revoked.
 * The signed session token alone must never grant admin access: every admin
 * request re-reads the role and email from the DB, and admin access ends
 * ADMIN_SESSION.MAX_AGE_SECONDS after sign-in even if the token is still valid.
 */

import fs from 'fs';
import path from 'path';

const mockFindUnique = jest.fn();
jest.mock('@/lib/prisma', () => ({ prisma: { user: { findUnique: mockFindUnique } } }));
jest.mock('@/lib/auth', () => ({ auth: jest.fn() }));

import { auth } from '@/lib/auth';
import { verifyAdmin } from '@/lib/admin/auth';
import { handleSession, hydrateSignInToken, signInRole } from '@/lib/auth/callbacks';
import { ADMIN_SESSION } from '@/config/security';
import { USER_ROLE, TRACK } from '@/config/strings';

const mockAuth = auth as unknown as jest.Mock;
const ADMIN = 'owner@example.com';
const nowSec = () => Math.floor(Date.now() / 1000);

function adminSession(authTime: number | null = nowSec() - 60) {
  return { user: { id: 'u-admin', email: ADMIN, role: USER_ROLE.ADMIN, authTime } };
}

describe('verifyAdmin re-checks the DB on every request', () => {
  const original = process.env.ADMIN_EMAIL;
  beforeEach(() => {
    process.env.ADMIN_EMAIL = ADMIN;
    mockFindUnique.mockResolvedValue({ role: USER_ROLE.ADMIN, email: ADMIN });
  });
  afterEach(() => {
    jest.resetAllMocks();
    process.env.ADMIN_EMAIL = original;
  });

  it('allows a fresh admin whose DB row is still admin', async () => {
    mockAuth.mockResolvedValue(adminSession());
    await expect(verifyAdmin()).resolves.not.toBeNull();
    expect(mockFindUnique).toHaveBeenCalledWith(
      expect.objectContaining({ where: { id: 'u-admin' } }),
    );
  });

  it('denies an admin token once the DB role is demoted', async () => {
    mockAuth.mockResolvedValue(adminSession());
    mockFindUnique.mockResolvedValue({ role: USER_ROLE.USER, email: ADMIN });
    await expect(verifyAdmin()).resolves.toBeNull();
  });

  it('denies an admin token whose user row no longer exists', async () => {
    mockAuth.mockResolvedValue(adminSession());
    mockFindUnique.mockResolvedValue(null);
    await expect(verifyAdmin()).resolves.toBeNull();
  });

  it('denies the old admin as soon as ADMIN_EMAIL changes', async () => {
    mockAuth.mockResolvedValue(adminSession());
    process.env.ADMIN_EMAIL = 'new-owner@example.com';
    await expect(verifyAdmin()).resolves.toBeNull();
  });

  it('denies when ADMIN_EMAIL is unset (fails closed)', async () => {
    mockAuth.mockResolvedValue(adminSession());
    process.env.ADMIN_EMAIL = '';
    await expect(verifyAdmin()).resolves.toBeNull();
  });

  it('denies an admin session older than the admin lifetime', async () => {
    mockAuth.mockResolvedValue(adminSession(nowSec() - ADMIN_SESSION.MAX_AGE_SECONDS - 1));
    await expect(verifyAdmin()).resolves.toBeNull();
  });

  it('denies a token issued before this change (no sign-in time)', async () => {
    mockAuth.mockResolvedValue(adminSession(null));
    await expect(verifyAdmin()).resolves.toBeNull();
  });

  it('denies a non-admin token without querying the DB', async () => {
    mockAuth.mockResolvedValue({ user: { id: 'u1', email: 'x@y.z', role: USER_ROLE.USER } });
    await expect(verifyAdmin()).resolves.toBeNull();
    expect(mockFindUnique).not.toHaveBeenCalled();
  });

  it('admin lifetime is shorter than the general session lifetime', () => {
    expect(ADMIN_SESSION.MAX_AGE_SECONDS).toBe(8 * 60 * 60);
  });
});

describe('sign-in role and token', () => {
  it('promotes ADMIN_EMAIL and demotes everyone else, including a former admin', () => {
    expect(signInRole(ADMIN, ADMIN)).toBe(USER_ROLE.ADMIN);
    expect(signInRole('former-admin@example.com', ADMIN)).toBe(USER_ROLE.USER);
    expect(signInRole(ADMIN, '')).toBe(USER_ROLE.USER);
  });

  it('stamps the sign-in time into the token and passes it to the session', () => {
    const token = hydrateSignInToken(
      { name: 'A' },
      { id: 'u-admin', role: USER_ROLE.ADMIN, track: TRACK.HNI, consentAt: null },
      1_700_000_000,
    );
    expect(token).toMatchObject({ sub: 'u-admin', role: USER_ROLE.ADMIN, authTime: 1_700_000_000 });

    const session = handleSession(
      { id: '', role: '', track: '', consentAt: null, authTime: null },
      token,
    );
    expect(session.authTime).toBe(1_700_000_000);
  });
});

describe('wiring', () => {
  const read = (p: string) => fs.readFileSync(path.join(process.cwd(), 'src', p), 'utf8');

  it('admin layout authorises through verifyAdmin, not the token role', () => {
    const layout = read('app/admin/layout.tsx');
    expect(layout).toMatch(/verifyAdmin\(\)/);
    expect(layout).not.toMatch(/session\.user\.role/);
  });

  it('sign-in uses signInRole and hydrateSignInToken', () => {
    const index = read('lib/auth/index.ts');
    expect(index).toMatch(/signInRole\(/);
    expect(index).toMatch(/hydrateSignInToken\(/);
  });
});
