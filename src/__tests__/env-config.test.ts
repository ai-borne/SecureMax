/**
 * Phase 1 — Environment variable lockdown (#10).
 * TDD: tests written BEFORE src/lib/env.ts.
 *
 * Contract:
 *  - validateServerEnv() is a no-op in non-production.
 *  - In production it throws (fail-loud) when a required secret is missing or
 *    still holds a placeholder value, naming the offending var.
 *  - The typed `env` accessor reads process.env LIVE (no memoization) so
 *    lazy-read secrets (encryption key, razorpay) keep working as before.
 */

import { validateServerEnv, env } from '@/lib/env';

const REAL_ENV = {
  NODE_ENV: 'production',
  DATABASE_URL: 'postgresql://u:p@db.internal:5432/raivan?sslmode=require',
  ADMIN_DATABASE_URL: 'postgresql://a:p@db.internal:5432/raivan?sslmode=require',
  NEXTAUTH_URL: 'https://raivanglobal.com',
  NEXTAUTH_SECRET: 'Zm9vYmFyYmF6cXV4MTIzNDU2Nzg5MGFiY2RlZg==',
  AI_SERVICE_URL: 'https://ai.internal:8000',
  INTERNAL_CALLBACK_SECRET: 'a-real-callback-secret-0123456789abcdef',
  SERVICE_TOKEN_PRIVATE_KEY: 'MC4CAQAwBQYDK2VwBCIEIGJ1c2gtdGVzdC1rZXktbm90LXJlYWwtMTIzNDU2Nzg5MA==',
  SERVICE_TOKEN_KID: 'k1',
  ENCRYPTION_KEY: 'a'.repeat(64),
  TURNSTILE_SECRET_KEY: 'a-real-turnstile-secret',
  NEXT_PUBLIC_TURNSTILE_SITE_KEY: '0x4AAAAAAA',
};

describe('validateServerEnv', () => {
  it('is a no-op in development even with everything empty', () => {
    expect(() => validateServerEnv({ NODE_ENV: 'development' })).not.toThrow();
  });

  it('is a no-op in test', () => {
    expect(() => validateServerEnv({ NODE_ENV: 'test' })).not.toThrow();
  });

  it('throws in production when required secrets are missing', () => {
    expect(() => validateServerEnv({ NODE_ENV: 'production' })).toThrow();
  });

  it('throws in production when a required var holds a placeholder value', () => {
    expect(() =>
      validateServerEnv({
        ...REAL_ENV,
        NEXTAUTH_SECRET: 'generate-with-openssl-rand-base64-32',
      }),
    ).toThrow(/NEXTAUTH_SECRET/);
  });

  it('throws in production when a var holds a "your-" placeholder', () => {
    expect(() =>
      validateServerEnv({ ...REAL_ENV, INTERNAL_CALLBACK_SECRET: 'your-secret' }),
    ).toThrow(/INTERNAL_CALLBACK_SECRET/);
  });

  it('passes in production when all required vars are real', () => {
    expect(() => validateServerEnv(REAL_ENV)).not.toThrow();
  });

  it.each([['TURNSTILE_SECRET_KEY'], ['NEXT_PUBLIC_TURNSTILE_SITE_KEY']])(
    'throws in production when %s is missing',
    (key) => {
      expect(() => validateServerEnv({ ...REAL_ENV, [key]: '' })).toThrow(new RegExp(key));
    },
  );

  it('throws in production when neither Turnstile var is set', () => {
    // Without them the server fail-closes: every questionnaire start 403s.
    expect(() =>
      validateServerEnv({
        ...REAL_ENV,
        TURNSTILE_SECRET_KEY: undefined,
        NEXT_PUBLIC_TURNSTILE_SITE_KEY: undefined,
      }),
    ).toThrow(/TURNSTILE_SECRET_KEY, NEXT_PUBLIC_TURNSTILE_SITE_KEY/);
  });

  it('fails without the admin connection (admin pages would show zero rows)', () => {
    expect(() => validateServerEnv({ ...REAL_ENV, ADMIN_DATABASE_URL: undefined })).toThrow(
      /ADMIN_DATABASE_URL/,
    );
  });

  it('names every missing required var in the error message', () => {
    let message = '';
    try {
      validateServerEnv({ NODE_ENV: 'production' });
    } catch (e) {
      message = (e as Error).message;
    }
    expect(message).toContain('DATABASE_URL');
    expect(message).toContain('ENCRYPTION_KEY');
    expect(message).toContain('INTERNAL_CALLBACK_SECRET');
  });
});

describe('env typed accessor', () => {
  const ORIGINAL = process.env.ADMIN_EMAIL;
  afterEach(() => {
    if (ORIGINAL === undefined) delete process.env.ADMIN_EMAIL;
    else process.env.ADMIN_EMAIL = ORIGINAL;
  });

  it('reads process.env live (reflects mutations without re-import)', () => {
    process.env.ADMIN_EMAIL = 'admin@example.com';
    expect(env.ADMIN_EMAIL).toBe('admin@example.com');
    delete process.env.ADMIN_EMAIL;
    expect(env.ADMIN_EMAIL).toBe('');
  });

  it('never returns undefined for a known optional key', () => {
    delete process.env.RESEND_API_KEY;
    expect(env.RESEND_API_KEY).toBe('');
  });
});

describe('S8 service-token signing key', () => {
  it.each(['SERVICE_TOKEN_PRIVATE_KEY', 'SERVICE_TOKEN_KID', 'INTERNAL_CALLBACK_SECRET'])(
    'refuses to boot in production without %s',
    (name) => {
      const src: Record<string, string> = { ...REAL_ENV };
      delete src[name];
      expect(() => validateServerEnv(src)).toThrow(name);
    },
  );
});
