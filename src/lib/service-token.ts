/**
 * S8: per-request Ed25519 service tokens for calls to the FastAPI AI service.
 *
 * Each call carries a short-lived signed JWT naming the user, role, HTTP method and path and a
 * one-time id, so a captured key or token cannot be used to act as another user or replayed.
 * The private key lives only in this app's environment; FastAPI holds the public half
 * (ai-service/service_token.py verifies). Server-side only: never import from client code.
 */

import { createPrivateKey, randomUUID, sign, type KeyObject } from 'crypto';

import { env } from '@/lib/env';

export type ServiceRole = 'user' | 'admin' | 'system';

export const SERVICE_TOKEN_ISSUER = 'raivan-web';
export const SERVICE_TOKEN_AUDIENCE = 'ai-service';
/** Must stay <= service_token_max_ttl_seconds on the FastAPI side (60). */
export const SERVICE_TOKEN_TTL_SECONDS = 30;

interface TokenRequest {
  sub: string;
  role: ServiceRole;
  method: string;
  /** Request path only (no query string, not percent-encoded). */
  path: string;
}

let cachedKey: { raw: string; key: KeyObject } | null = null;

function loadKey(raw: string): KeyObject {
  if (cachedKey?.raw === raw) return cachedKey.key;
  const key = createPrivateKey({ key: Buffer.from(raw, 'base64'), format: 'der', type: 'pkcs8' });
  if (key.asymmetricKeyType !== 'ed25519') {
    throw new Error('SERVICE_TOKEN_PRIVATE_KEY must be an Ed25519 key');
  }
  cachedKey = { raw, key };
  return key;
}

const b64url = (v: object | Buffer): string =>
  (Buffer.isBuffer(v) ? v : Buffer.from(JSON.stringify(v))).toString('base64url');

/** Returns a signed token, or null when signing is not configured (legacy-key-only phase).
 *  A key that is set but unusable throws: never silently downgrade to the shared key. */
export function signServiceToken(req: TokenRequest): string | null {
  const raw = env.SERVICE_TOKEN_PRIVATE_KEY;
  if (!raw) return null;
  const kid = env.SERVICE_TOKEN_KID;
  if (!kid) throw new Error('SERVICE_TOKEN_KID must be set with SERVICE_TOKEN_PRIVATE_KEY');

  const now = Math.floor(Date.now() / 1000);
  const header = b64url({ alg: 'EdDSA', typ: 'JWT', kid });
  const payload = b64url({
    iss: SERVICE_TOKEN_ISSUER,
    aud: SERVICE_TOKEN_AUDIENCE,
    sub: req.sub,
    role: req.role,
    iat: now,
    exp: now + SERVICE_TOKEN_TTL_SECONDS,
    jti: randomUUID(),
    htm: req.method.toUpperCase(),
    htp: req.path,
  });
  const signature = sign(null, Buffer.from(`${header}.${payload}`), loadKey(raw));
  return `${header}.${payload}.${b64url(signature)}`;
}

interface AuthHeaderOptions {
  method: string;
  /** Path with optional query string, as passed to the AI service. */
  path: string;
  userId?: string;
  role?: ServiceRole;
}

function pathOnly(path: string): string {
  const p = new URL(path, 'http://x').pathname;
  try {
    return decodeURIComponent(p); // FastAPI matches on the decoded path
  } catch {
    return p;
  }
}

/** Auth headers for one FastAPI call. With a signing key: the token only, so a captured request
 *  carries no reusable secret and no caller-chosen user id. Without one (local development;
 *  production refuses to boot, see REQUIRED_IN_PROD): the shared key and X-User-Id, which
 *  FastAPI accepts only when ALLOW_INSECURE_LOCAL=true. */
export function serviceAuthHeaders(opts: AuthHeaderOptions): Record<string, string> {
  const token = signServiceToken({
    sub: opts.userId ?? 'system',
    role: opts.role ?? (opts.userId ? 'user' : 'system'),
    method: opts.method,
    path: pathOnly(opts.path),
  });
  if (token) return { Authorization: `Bearer ${token}` };

  const headers: Record<string, string> = { 'X-Service-Key': env.AI_SERVICE_KEY };
  if (opts.userId) headers['X-User-Id'] = opts.userId;
  return headers;
}
