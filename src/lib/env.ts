/**
 * Server environment — SSOT accessor + boot-time validation.
 *
 * Two responsibilities:
 *  1. `validateServerEnv()` — fail-loud at boot (called from instrumentation.ts)
 *     when a required secret is missing/placeholder in production.
 *  2. `env` — a typed accessor whose getters read `process.env` LIVE on every
 *     access (no memoization), preserving the lazy-read semantics that secret
 *     consumers (encryption, razorpay) and tests rely on.
 *
 * This module is server-only — never import it from a Client Component.
 */

import 'server-only';

import { z } from 'zod';

type EnvSource = Record<string, string | undefined>;

const PLACEHOLDER_VALUES = new Set([
  'generate-with-openssl-rand-base64-32',
  'generate-a-secure-random-key',
  'your-secret-here',
]);

export function isPlaceholder(value: string | undefined): boolean {
  if (!value) return true;
  if (PLACEHOLDER_VALUES.has(value)) return true;
  return value.startsWith('your-');
}

/** Secrets that MUST be present and real before the app boots in production. */
export const REQUIRED_IN_PROD = [
  'DATABASE_URL',
  // web_admin role: every admin page and the report-ready email need it.
  'ADMIN_DATABASE_URL',
  'NEXTAUTH_URL',
  'NEXTAUTH_SECRET',
  'AI_SERVICE_URL',
  // AI_SERVICE_KEY is no longer required in production: tokens replaced it (S8).
  'INTERNAL_CALLBACK_SECRET',
  // S8: signs every FastAPI call. Without them production would fall back to the shared key.
  'SERVICE_TOKEN_PRIVATE_KEY',
  'SERVICE_TOKEN_KID',
  'ENCRYPTION_KEY',
  // Without both, every questionnaire start is rejected with a 403: the server
  // fail-closes without the secret, and no captcha renders without the site key.
  'TURNSTILE_SECRET_KEY',
  'NEXT_PUBLIC_TURNSTILE_SITE_KEY',
] as const;

const baseSchema = z.object({
  NODE_ENV: z.enum(['development', 'test', 'production']).default('development'),
});

/**
 * Validates the server environment. No-op outside production; in production it
 * throws (naming every offending var) so misconfiguration fails loud at boot.
 */
export function validateServerEnv(source: EnvSource = process.env): { ok: true } {
  const node = baseSchema.safeParse(source);
  const nodeEnv = node.success ? node.data.NODE_ENV : 'development';
  if (nodeEnv !== 'production') return { ok: true };

  const missing = REQUIRED_IN_PROD.filter((key) => isPlaceholder(source[key]));
  if (missing.length > 0) {
    throw new Error(
      `Missing or placeholder environment variables required in production: ${missing.join(', ')}. ` +
        'Set real values before deploying.',
    );
  }

  return { ok: true };
}

function read(key: string): string {
  return process.env[key] ?? '';
}

/**
 * Typed, live accessor for server environment variables.
 * Getters intentionally re-read process.env on each access.
 */
export const env = {
  get NODE_ENV(): string {
    return process.env.NODE_ENV ?? 'development';
  },
  get DATABASE_URL(): string {
    return read('DATABASE_URL');
  },
  get ADMIN_DATABASE_URL(): string {
    return read('ADMIN_DATABASE_URL');
  },
  get NEXTAUTH_URL(): string {
    return read('NEXTAUTH_URL');
  },
  get NEXTAUTH_SECRET(): string {
    return read('NEXTAUTH_SECRET');
  },
  get AI_SERVICE_URL(): string {
    return read('AI_SERVICE_URL');
  },
  get AI_SERVICE_KEY(): string {
    return read('AI_SERVICE_KEY');
  },
  // S8: Ed25519 signing key for FastAPI service tokens (base64 PKCS8 DER) and its key id.
  // Required in production; empty (local dev only) means "send the shared key".
  get SERVICE_TOKEN_PRIVATE_KEY(): string {
    return read('SERVICE_TOKEN_PRIVATE_KEY');
  },
  get SERVICE_TOKEN_KID(): string {
    return read('SERVICE_TOKEN_KID');
  },
  // S8: HMAC secret for the FastAPI -> web report-ready callback (same value on both sides).
  get INTERNAL_CALLBACK_SECRET(): string {
    return read('INTERNAL_CALLBACK_SECRET');
  },
  get ENCRYPTION_KEY(): string {
    return read('ENCRYPTION_KEY');
  },
  /** S5: during a key rotation, the key that was ENCRYPTION_KEY before (decrypt-only). */
  get ENCRYPTION_KEY_PREVIOUS(): string {
    return read('ENCRYPTION_KEY_PREVIOUS');
  },
  get ADMIN_EMAIL(): string {
    return read('ADMIN_EMAIL');
  },
  get RAZORPAY_KEY_ID(): string {
    return read('RAZORPAY_KEY_ID');
  },
  get RAZORPAY_SECRET(): string {
    return read('RAZORPAY_SECRET');
  },
  get RAZORPAY_WEBHOOK_SECRET(): string {
    return read('RAZORPAY_WEBHOOK_SECRET');
  },
  get RESEND_API_KEY(): string {
    return read('RESEND_API_KEY');
  },
  get GOOGLE_CLIENT_ID(): string {
    return read('GOOGLE_CLIENT_ID');
  },
  get GOOGLE_CLIENT_SECRET(): string {
    return read('GOOGLE_CLIENT_SECRET');
  },
  get AZURE_AD_CLIENT_ID(): string {
    return read('AZURE_AD_CLIENT_ID');
  },
  get AZURE_AD_CLIENT_SECRET(): string {
    return read('AZURE_AD_CLIENT_SECRET');
  },
  get NEWS_API_KEY(): string {
    return read('NEWS_API_KEY');
  },
  /** Consumed by the FastAPI service; read here only for vault import/visibility. */
  get GEMINI_API_KEY(): string {
    return read('GEMINI_API_KEY');
  },
  get LINKEDIN_ACCESS_TOKEN(): string {
    return read('LINKEDIN_ACCESS_TOKEN');
  },
  get LINKEDIN_ORG_ID(): string {
    return read('LINKEDIN_ORG_ID');
  },
  get TURNSTILE_SECRET_KEY(): string {
    return read('TURNSTILE_SECRET_KEY');
  },
  /** Error reporting; empty = off (see src/lib/monitoring/sentry.ts). */
  get SENTRY_DSN(): string {
    return read('SENTRY_DSN');
  },
  get SENTRY_ENVIRONMENT(): string {
    return read('SENTRY_ENVIRONMENT');
  },
  get UPSTASH_REDIS_REST_URL(): string {
    return read('UPSTASH_REDIS_REST_URL');
  },
  get UPSTASH_REDIS_REST_TOKEN(): string {
    return read('UPSTASH_REDIS_REST_TOKEN');
  },
} as const;
