/**
 * S17: an email claim is not proof of identity.
 * Each test fails if its rule is removed from src/lib/auth/identity-trust.ts.
 */
import { isTrustedSignIn, AUTH_PROVIDER } from '@/lib/auth/identity-trust';

const ADMIN = 'admin@raivanglobal.com';

describe('Google sign-in', () => {
  it('accepts a verified email', () => {
    expect(
      isTrustedSignIn({
        provider: AUTH_PROVIDER.GOOGLE,
        email: 'a@b.com',
        profile: { email_verified: true },
        adminEmail: ADMIN,
      }),
    ).toBe(true);
  });

  it.each([[false], [undefined], ['true'], [1]])('rejects email_verified = %p', (v) => {
    expect(
      isTrustedSignIn({
        provider: AUTH_PROVIDER.GOOGLE,
        email: 'a@b.com',
        profile: { email_verified: v },
        adminEmail: ADMIN,
      }),
    ).toBe(false);
  });

  it('lets the admin sign in with Google (verified)', () => {
    expect(
      isTrustedSignIn({
        provider: AUTH_PROVIDER.GOOGLE,
        email: ADMIN,
        profile: { email_verified: true },
        adminEmail: ADMIN,
      }),
    ).toBe(true);
  });
});

describe('Microsoft Entra ID sign-in', () => {
  const entra = (profile: Record<string, unknown>, email = 'user@corp.com') =>
    isTrustedSignIn({
      provider: AUTH_PROVIDER.ENTRA,
      email,
      profile,
      adminEmail: ADMIN,
    });

  it('accepts when the email domain owner is verified (xms_edov)', () => {
    expect(entra({ xms_edov: true })).toBe(true);
  });

  it('accepts the documented numeric form of xms_edov', () => {
    expect(entra({ xms_edov: 1 })).toBe(true);
  });

  it.each([[false], [0], [undefined], ['yes'], [null]])('rejects xms_edov = %p', (v) => {
    expect(entra({ xms_edov: v })).toBe(false);
  });

  it('ignores a client-looking email_verified claim: Entra does not vouch for it', () => {
    expect(entra({ email_verified: true })).toBe(false);
  });

  it('never lets Entra sign in as the admin, even with a verified domain (no cross-provider admin link)', () => {
    expect(entra({ xms_edov: true }, ADMIN)).toBe(false);
  });

  it('compares the admin email case-insensitively', () => {
    expect(entra({ xms_edov: true }, ADMIN.toUpperCase())).toBe(false);
  });
});

describe('everything else', () => {
  it('rejects an unknown provider', () => {
    expect(
      isTrustedSignIn({
        provider: 'github',
        email: 'a@b.com',
        profile: { email_verified: true, xms_edov: true },
        adminEmail: ADMIN,
      }),
    ).toBe(false);
  });

  it('rejects a missing email', () => {
    expect(
      isTrustedSignIn({
        provider: AUTH_PROVIDER.GOOGLE,
        email: undefined,
        profile: { email_verified: true },
        adminEmail: ADMIN,
      }),
    ).toBe(false);
  });

  it('rejects a missing profile', () => {
    expect(
      isTrustedSignIn({
        provider: AUTH_PROVIDER.GOOGLE,
        email: 'a@b.com',
        profile: undefined,
        adminEmail: ADMIN,
      }),
    ).toBe(false);
  });
});

describe('wiring', () => {
  it('the NextAuth signIn callback uses the trust rule (denies an unverified Google email)', async () => {
    const { authConfig } = await import('@/lib/auth/config');
    const signIn = authConfig.callbacks?.signIn;
    expect(signIn).toBeDefined();
    const denied = await signIn!({
      user: { email: 'a@b.com' },
      account: { provider: 'google', type: 'oidc', providerAccountId: '1' },
      profile: { email_verified: false },
    } as never);
    expect(denied).toBe(false);
    const allowed = await signIn!({
      user: { email: 'a@b.com' },
      account: { provider: 'google', type: 'oidc', providerAccountId: '1' },
      profile: { email_verified: true },
    } as never);
    expect(allowed).toBe(true);
  });
});
