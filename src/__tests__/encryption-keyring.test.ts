/**
 * S5: key ring for api_keys. New ciphertext names its key (`k<8 hex id>:iv:tag:data`) so the
 * key can be rotated: new key = ENCRYPTION_KEY, old key = ENCRYPTION_KEY_PREVIOUS (read-only).
 * Legacy ciphertext (`v1:iv:tag:data` or `iv:tag:data`) must keep decrypting.
 */

import { createCipheriv, randomBytes } from 'crypto';
import { encrypt, decrypt, isCurrentKey, keyId } from '@/lib/encryption';

const OLD = 'a'.repeat(64);
const NEW = 'b'.repeat(64);

/** The pre-S5 algorithm, byte for byte: what is already stored in the database. */
function legacyEncrypt(plaintext: string, keyHex: string, prefix: 'v1:' | ''): string {
  const iv = randomBytes(16);
  const cipher = createCipheriv('aes-256-gcm', Buffer.from(keyHex, 'hex'), iv);
  const data = cipher.update(plaintext, 'utf8', 'hex') + cipher.final('hex');
  return `${prefix}${iv.toString('hex')}:${cipher.getAuthTag().toString('hex')}:${data}`;
}

function useKeys(current: string, previous?: string): void {
  process.env.ENCRYPTION_KEY = current;
  if (previous === undefined) delete process.env.ENCRYPTION_KEY_PREVIOUS;
  else process.env.ENCRYPTION_KEY_PREVIOUS = previous;
}

afterEach(() => {
  delete process.env.ENCRYPTION_KEY;
  delete process.env.ENCRYPTION_KEY_PREVIOUS;
});

describe('keyId', () => {
  it('is 8 hex chars, stable, different per key, and not the key', () => {
    expect(keyId(OLD)).toMatch(/^[0-9a-f]{8}$/);
    expect(keyId(OLD)).toBe(keyId(OLD));
    expect(keyId(OLD)).not.toBe(keyId(NEW));
    expect(OLD).not.toContain(keyId(OLD));
  });
});

describe('new ciphertext', () => {
  it('names the current key and round-trips', () => {
    useKeys(NEW);
    const token = encrypt('secret');
    expect(token.startsWith(`k${keyId(NEW)}:`)).toBe(true);
    expect(token.split(':')).toHaveLength(4);
    expect(decrypt(token)).toBe('secret');
  });

  it('is written with the current key, not the previous one', () => {
    useKeys(NEW, OLD);
    expect(encrypt('x').startsWith(`k${keyId(NEW)}:`)).toBe(true);
  });
});

describe('legacy ciphertext', () => {
  it.each(['v1:', ''] as const)('(%j prefix) decrypts with the current key', (prefix) => {
    useKeys(OLD);
    expect(decrypt(legacyEncrypt('old secret', OLD, prefix))).toBe('old secret');
  });

  it.each(['v1:', ''] as const)('(%j prefix) decrypts with the previous key', (prefix) => {
    const legacy = legacyEncrypt('old secret', OLD, prefix);
    useKeys(NEW, OLD);
    expect(decrypt(legacy)).toBe('old secret');
  });

  it('fails loudly once its key is gone', () => {
    const legacy = legacyEncrypt('old secret', OLD, 'v1:');
    useKeys(NEW);
    expect(() => decrypt(legacy)).toThrow('any configured key');
  });
});

describe('rotation', () => {
  it('tagged with the previous key decrypts during rotation', () => {
    useKeys(OLD);
    const token = encrypt('a');
    useKeys(NEW, OLD);
    expect(decrypt(token)).toBe('a');
  });

  it('tagged with a retired key fails loudly, naming only the id', () => {
    useKeys(OLD);
    const token = encrypt('a');
    useKeys(NEW);
    let message = '';
    try {
      decrypt(token);
    } catch (e) {
      message = (e as Error).message;
    }
    expect(message).toContain(keyId(OLD));
    expect(message).not.toContain(OLD);
  });

  it('a previous key equal to the current one is harmless', () => {
    useKeys(NEW, NEW);
    expect(decrypt(encrypt('a'))).toBe('a');
  });

  it('isCurrentKey: only ciphertext tagged with the current key', () => {
    useKeys(OLD);
    const oldTagged = encrypt('a');
    const legacy = legacyEncrypt('a', OLD, 'v1:');
    useKeys(NEW, OLD);
    const newTagged = encrypt('a');
    expect(isCurrentKey(newTagged)).toBe(true);
    expect(isCurrentKey(oldTagged)).toBe(false);
    expect(isCurrentKey(legacy)).toBe(false);
  });
});

describe('cross-language (the S5b rotation job is written in Python)', () => {
  it('decrypts ciphertext written by ai-service/api_key_crypto.py', () => {
    // Produced by ApiKeyRing('a' * 64).encrypt('python-wrote-this'); the key is OLD here.
    const fromPython =
      'kffe054fe:493a915d4c935d3c85993985343232a7:f27764eb2a4f29753b93566b5b0b9baa:ffc4e155160e52f76de1a2622890ba916d';
    useKeys(OLD);
    expect(decrypt(fromPython)).toBe('python-wrote-this');
    expect(isCurrentKey(fromPython)).toBe(true);
  });
});

describe('failure modes', () => {
  it('rejects tampered tagged ciphertext', () => {
    useKeys(NEW);
    const token = encrypt('a');
    expect(() => decrypt(token.slice(0, -2) + (token.endsWith('ff') ? '00' : 'ff'))).toThrow();
  });

  it('rejects a malformed value before trying any key', () => {
    useKeys(NEW, OLD);
    expect(() => decrypt('not-valid')).toThrow('Invalid ciphertext format');
    expect(() => decrypt(`k${keyId(NEW)}:only-one-part`)).toThrow('Invalid ciphertext format');
  });

  it('refuses a short key', () => {
    useKeys('short');
    expect(() => encrypt('a')).toThrow('64-character hex');
  });

  it('refuses a short previous key rather than ignoring it', () => {
    useKeys(NEW, 'short');
    expect(() => encrypt('a')).toThrow('ENCRYPTION_KEY_PREVIOUS');
  });
});
