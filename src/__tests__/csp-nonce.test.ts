/**
 * S1 — Nonce-based Content-Security-Policy (MASTER.md security hardening).
 * TDD: written BEFORE the implementation.
 *
 * The CSP must not allow inline scripts by default. Only scripts carrying the
 * per-request nonce (and scripts they load, via 'strict-dynamic') may run, so an
 * injected <script> or inline event handler is blocked by the browser.
 */

import { buildContentSecurityPolicy, SECURITY_HEADERS } from '@/config/security';
import { generateNonce } from '@/lib/security/csp';

jest.mock('next-auth', () => ({
  __esModule: true,
  // auth(handler) returns the handler itself, so tests can call the proxy directly.
  default: () => ({ auth: (handler: unknown) => handler }),
}));
jest.mock('@/lib/auth/config', () => ({ authConfig: {} }));
jest.mock('@/lib/rate-limit', () => ({
  checkRateLimit: jest.fn().mockResolvedValue({ allowed: true, resetMs: 0 }),
}));

const NONCE = 'dGVzdC1ub25jZS0xMjM0NQ==';

function directive(csp: string, name: string): string {
  return (
    csp
      .split(';')
      .map((d) => d.trim())
      .find((d) => d.startsWith(`${name} `)) ?? ''
  );
}

function nonceOf(csp: string | null): string | undefined {
  return csp?.match(/'nonce-([^']+)'/)?.[1];
}

describe('buildContentSecurityPolicy (nonce-based)', () => {
  it('allows scripts only by nonce + strict-dynamic, never unsafe-inline', () => {
    const scriptSrc = directive(buildContentSecurityPolicy(true, NONCE), 'script-src');
    expect(scriptSrc).toContain(`'nonce-${NONCE}'`);
    expect(scriptSrc).toContain("'strict-dynamic'");
    expect(scriptSrc).not.toContain("'unsafe-inline'");
  });

  it('keeps unsafe-eval out of production and allows it in development', () => {
    expect(directive(buildContentSecurityPolicy(true, NONCE), 'script-src')).not.toContain(
      "'unsafe-eval'",
    );
    expect(directive(buildContentSecurityPolicy(false, NONCE), 'script-src')).toContain(
      "'unsafe-eval'",
    );
  });

  it('forbids framing via frame-ancestors', () => {
    expect(buildContentSecurityPolicy(true, NONCE)).toContain("frame-ancestors 'none'");
  });

  it.each(["abc'; script-src *", '', 'a b', 'abc\r\nX-Evil: 1'])(
    'rejects a malformed nonce (%p) instead of writing it into the header',
    (bad) => {
      expect(() => buildContentSecurityPolicy(true, bad)).toThrow();
    },
  );
});

describe('generateNonce', () => {
  it('returns base64 encoding of 16 random bytes', () => {
    const nonce = generateNonce();
    expect(nonce).toMatch(/^[A-Za-z0-9+/]+={0,2}$/);
    expect(Buffer.from(nonce, 'base64')).toHaveLength(16);
  });

  it('is unique per call', () => {
    const nonces = new Set(Array.from({ length: 50 }, () => generateNonce()));
    expect(nonces.size).toBe(50);
  });
});

describe('static security headers', () => {
  it('no longer carry a static CSP (it is set per request by the proxy)', () => {
    expect(SECURITY_HEADERS).not.toHaveProperty('Content-Security-Policy');
  });

  it('disable the legacy XSS auditor (X-XSS-Protection: 0)', () => {
    expect(SECURITY_HEADERS['X-XSS-Protection']).toBe('0');
  });
});

describe('proxy sets a fresh nonce CSP on page responses', () => {
  type ProxyHandler = (req: unknown) => Promise<Response>;

  function fakeReq(path: string, auth: unknown = null) {
    const url = new URL(path, 'https://example.test');
    return { nextUrl: url, url: url.toString(), headers: new Headers(), auth };
  }

  async function loadProxy() {
    return (await import('@/proxy')).default as unknown as ProxyHandler;
  }

  it('sets CSP on a public page and forwards the same nonce to the renderer', async () => {
    const proxy = await loadProxy();
    const res = await proxy(fakeReq('/'));
    const csp = res.headers.get('Content-Security-Policy');
    const nonce = nonceOf(csp);

    expect(nonce).toBeDefined();
    expect(directive(csp ?? '', 'script-src')).not.toContain("'unsafe-inline'");
    // Next.js reads the request-side headers to stamp its own scripts with the nonce.
    expect(res.headers.get('x-middleware-request-x-nonce')).toBe(nonce);
    expect(res.headers.get('x-middleware-request-content-security-policy')).toBe(csp);
  });

  it('sets CSP on a protected page for a signed-in, consented user', async () => {
    const proxy = await loadProxy();
    const res = await proxy(
      fakeReq('/dashboard', { user: { id: 'u1', role: 'user', consentAt: '2026-11-01' } }),
    );
    expect(nonceOf(res.headers.get('Content-Security-Policy'))).toBeDefined();
  });

  it('uses a different nonce for every request', async () => {
    const proxy = await loadProxy();
    const a = nonceOf((await proxy(fakeReq('/'))).headers.get('Content-Security-Policy'));
    const b = nonceOf((await proxy(fakeReq('/'))).headers.get('Content-Security-Policy'));
    expect(a).not.toBe(b);
  });
});

describe('proxy matcher covers every page', () => {
  async function matches(pathname: string): Promise<boolean> {
    const { config } = await import('@/proxy');
    return config.matcher.some((m: string) => new RegExp(`^${m}$`).test(pathname));
  }

  it.each(['/', '/privacy', '/terms', '/auth/signin', '/intelligence', '/dashboard', '/api/x'])(
    'runs on %s',
    async (p) => {
      expect(await matches(p)).toBe(true);
    },
  );

  it.each([
    '/_next/static/chunks/main.js',
    '/_next/image',
    '/favicon.ico',
    '/icons/icon-192.png',
    '/sw.js',
    '/manifest.json',
    '/offline.html',
  ])('skips static asset %s', async (p) => {
    expect(await matches(p)).toBe(false);
  });
});
