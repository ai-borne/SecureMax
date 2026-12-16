/**
 * S8 part 2: the web app signs a short-lived Ed25519 token for every FastAPI call.
 * Mirrors ai-service/service_token.py (same claims, same header layout).
 */

import { generateKeyPairSync, verify, type KeyObject } from 'crypto';

import { signServiceToken, serviceAuthHeaders } from '@/lib/service-token';

const { privateKey, publicKey } = generateKeyPairSync('ed25519');
const PRIV_B64 = privateKey.export({ format: 'der', type: 'pkcs8' }).toString('base64');

function decode(token: string, pub: KeyObject = publicKey) {
  const [h, p, s] = token.split('.');
  const ok = verify(null, Buffer.from(`${h}.${p}`), pub, Buffer.from(s, 'base64url'));
  return {
    ok,
    header: JSON.parse(Buffer.from(h, 'base64url').toString()),
    claims: JSON.parse(Buffer.from(p, 'base64url').toString()),
  };
}

beforeEach(() => {
  process.env.SERVICE_TOKEN_PRIVATE_KEY = PRIV_B64;
  process.env.SERVICE_TOKEN_KID = 'k1';
  process.env.AI_SERVICE_KEY = 'legacy-key';
});
afterEach(() => {
  delete process.env.SERVICE_TOKEN_PRIVATE_KEY;
  delete process.env.SERVICE_TOKEN_KID;
});

describe('signServiceToken', () => {
  it('signs an EdDSA JWT the matching public key verifies', () => {
    const { ok, header } = decode(
      signServiceToken({ sub: 'u1', role: 'user', method: 'GET', path: '/x' })!,
    );
    expect(ok).toBe(true);
    expect(header).toEqual({ alg: 'EdDSA', typ: 'JWT', kid: 'k1' });
  });

  it('fails verification against a different public key', () => {
    const other = generateKeyPairSync('ed25519').publicKey;
    const tok = signServiceToken({ sub: 'u1', role: 'user', method: 'GET', path: '/x' })!;
    expect(decode(tok, other).ok).toBe(false);
  });

  it('puts user, role, request binding, audience and a short lifetime in the claims', () => {
    const { claims } = decode(
      signServiceToken({ sub: 'u1', role: 'admin', method: 'post', path: '/report/generate' })!,
    );
    expect(claims).toMatchObject({
      sub: 'u1',
      role: 'admin',
      iss: 'raivan-web',
      aud: 'ai-service',
      htm: 'POST',
      htp: '/report/generate',
    });
    expect(claims.exp - claims.iat).toBeLessThanOrEqual(60);
    expect(claims.exp - claims.iat).toBeGreaterThan(0);
  });

  it('uses a fresh one-time id for every token', () => {
    const a = decode(signServiceToken({ sub: 'u', role: 'user', method: 'GET', path: '/x' })!);
    const b = decode(signServiceToken({ sub: 'u', role: 'user', method: 'GET', path: '/x' })!);
    expect(a.claims.jti).not.toBe(b.claims.jti);
  });

  it('returns null when no signing key is configured (legacy-only phase)', () => {
    delete process.env.SERVICE_TOKEN_PRIVATE_KEY;
    expect(signServiceToken({ sub: 'u', role: 'user', method: 'GET', path: '/x' })).toBeNull();
  });

  it('throws on a malformed key instead of silently downgrading', () => {
    process.env.SERVICE_TOKEN_PRIVATE_KEY = 'not-a-key';
    expect(() => signServiceToken({ sub: 'u', role: 'user', method: 'GET', path: '/x' })).toThrow();
  });

  it('requires a key id once a key is set', () => {
    delete process.env.SERVICE_TOKEN_KID;
    expect(() => signServiceToken({ sub: 'u', role: 'user', method: 'GET', path: '/x' })).toThrow(
      /KID/,
    );
  });
});

describe('serviceAuthHeaders', () => {
  it('binds the token to the path without the query string', () => {
    const h = serviceAuthHeaders({
      method: 'GET',
      path: '/report/r1/full?mode=executive',
      userId: 'u1',
    });
    const { claims } = decode(h.Authorization.replace('Bearer ', ''));
    expect(claims.htp).toBe('/report/r1/full');
    expect(claims.sub).toBe('u1');
    expect(claims.role).toBe('user');
  });

  it('uses the system role when there is no user', () => {
    const h = serviceAuthHeaders({ method: 'GET', path: '/health' });
    expect(decode(h.Authorization.replace('Bearer ', '')).claims.role).toBe('system');
  });

  it('sends only the token, not the shared key or a user-id header, once signing is on', () => {
    const h = serviceAuthHeaders({ method: 'GET', path: '/x', userId: 'u1' });
    expect(h.Authorization).toMatch(/^Bearer /);
    expect(h['X-Service-Key']).toBeUndefined();
    expect(h['X-User-Id']).toBeUndefined();
  });

  it('signs the admin role only when the caller asks for it', () => {
    const h = serviceAuthHeaders({
      method: 'POST',
      path: '/scraper/run',
      userId: 'a1',
      role: 'admin',
    });
    const { claims } = decode(h.Authorization.replace('Bearer ', ''));
    expect(claims).toMatchObject({ sub: 'a1', role: 'admin' });
  });

  it('local dev without a signing key falls back to the shared key and user header', () => {
    delete process.env.SERVICE_TOKEN_PRIVATE_KEY;
    const h = serviceAuthHeaders({ method: 'GET', path: '/x', userId: 'u1' });
    expect(h.Authorization).toBeUndefined();
    expect(h['X-Service-Key']).toBe('legacy-key');
    expect(h['X-User-Id']).toBe('u1');
  });
});
