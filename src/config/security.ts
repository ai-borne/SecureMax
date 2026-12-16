/**
 * Security configuration — SSOT for all security-related constants.
 * OWASP-aligned, DPDPA-compliant settings.
 */

/** Third-party origins the app must talk to. */
const RAZORPAY_CHECKOUT = 'https://checkout.razorpay.com';
const RAZORPAY_API = 'https://api.razorpay.com';
const TURNSTILE = 'https://challenges.cloudflare.com';

/** Base64 only — anything else could break out of the header value. */
const NONCE_PATTERN = /^[A-Za-z0-9+/]+={0,2}$/;

/**
 * Builds the per-request Content-Security-Policy (SSOT). `src/proxy.ts` calls it
 * with a fresh nonce for every page request.
 *
 * Scripts run only if they carry the nonce, or were loaded by a script that does
 * ('strict-dynamic' — this is how Razorpay and Turnstile load). No 'unsafe-inline',
 * so injected scripts and inline event handlers are blocked. The host allowlist is
 * a fallback for browsers without 'strict-dynamic' support. `'unsafe-eval'` is only
 * permitted outside production (React debugging in dev).
 */
export function buildContentSecurityPolicy(isProd: boolean, nonce: string): string {
  if (typeof nonce !== 'string' || !NONCE_PATTERN.test(nonce)) {
    throw new Error('CSP nonce must be a non-empty base64 string');
  }
  return [
    "default-src 'self'",
    `script-src 'self' 'nonce-${nonce}' 'strict-dynamic'${isProd ? '' : " 'unsafe-eval'"} ${RAZORPAY_CHECKOUT} ${TURNSTILE}`,
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' data: https:",
    "font-src 'self'",
    `connect-src 'self' ${RAZORPAY_API} ${TURNSTILE}`,
    `frame-src ${RAZORPAY_API} ${TURNSTILE}`,
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'none'",
  ].join('; ');
}

/**
 * Static headers for every response (applied in `next.config.ts`). The CSP is not
 * here: it needs a per-request nonce, so `src/proxy.ts` sets it.
 * X-XSS-Protection is '0' because the legacy browser XSS auditor is deprecated and
 * could itself be abused; the CSP is the XSS defence.
 */
export const SECURITY_HEADERS = {
  'X-Content-Type-Options': 'nosniff',
  'X-Frame-Options': 'DENY',
  'X-XSS-Protection': '0',
  'Referrer-Policy': 'strict-origin-when-cross-origin',
  'Permissions-Policy': 'camera=(), microphone=(), geolocation=()',
  'Strict-Transport-Security': 'max-age=63072000; includeSubDomains; preload',
} as const;

export const RATE_LIMITS = {
  AI_ENDPOINT_WINDOW_MS: 1000,
  AI_ENDPOINT_MAX_REQUESTS: 20,
  GLOBAL_WINDOW_MS: 60_000,
  GLOBAL_MAX_REQUESTS: 100,
  AUTH_WINDOW_MS: 60_000,
  AUTH_MAX_REQUESTS: 10,
  ADMIN_WINDOW_MS: 1_000,
  ADMIN_MAX_REQUESTS: 10,
} as const;

export const ENCRYPTION = {
  ALGORITHM: 'aes-256-gcm',
  IV_LENGTH: 16,
  TAG_LENGTH: 16,
  KEY_LENGTH: 32,
  KEY_VERSION_PREFIX: 'v1:',
} as const;

// __Host- prefix enforces Secure + no Domain — use only in production (HTTPS).
// In dev (HTTP/localhost) the browser silently drops __Host- cookies, breaking OAuth.
const isProd = process.env.NODE_ENV === 'production';

export const SESSION_SECURITY = {
  MAX_AGE_SECONDS: 24 * 60 * 60,
  COOKIE_NAME: isProd ? '__Host-next-auth.session-token' : 'next-auth.session-token',
  SAME_SITE: 'lax' as const,
  HTTP_ONLY: true,
  SECURE: isProd,
} as const;

/**
 * S3: admin access ends this long after sign-in, however active the session is
 * (the general session above renews on use). Checked by verifyAdmin().
 */
export const ADMIN_SESSION = {
  MAX_AGE_SECONDS: 8 * 60 * 60,
} as const;

/**
 * S10a: /.well-known/security.txt (RFC 9116).
 * EXPIRES must be renewed before it passes (RFC max: one year ahead); the test in
 * src/__tests__/security-txt.test.ts fails once it is stale. Renewal date is tracked in MASTER.md.
 * CONTACT_EMAIL is the verified support mailbox until a dedicated security@ alias exists.
 */
export const SECURITY_TXT = {
  CONTACT_EMAIL: 'support@raivanglobal.com',
  EXPIRES: '2027-06-01T00:00:00.000Z',
  LANGUAGES: 'en',
} as const;
