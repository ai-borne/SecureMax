import { createCipheriv, createDecipheriv, createHash, randomBytes } from 'crypto';
import { ENCRYPTION } from '@/config/security';
import { env } from '@/lib/env';

/**
 * AES-256-GCM for api_keys. S5: every new ciphertext names its key, so keys can be rotated:
 *   k<8 hex key id>:<iv>:<tag>:<data>
 * Ciphertext written before S5 is "legacy" (`v1:iv:tag:data` or `iv:tag:data`) and is tried
 * against the current key, then the previous one (ENCRYPTION_KEY_PREVIOUS, decrypt-only).
 */

const LEGACY_PREFIX = ENCRYPTION.KEY_VERSION_PREFIX;
const KEY_ID_HEX = 8;
const TAGGED = new RegExp(`^k([0-9a-f]{${KEY_ID_HEX}}):(.+)$`, 's');

/** Short public name of a key: 8 hex chars of SHA-256 (reveals nothing usable). */
export function keyId(keyHex: string): string {
  return createHash('sha256').update(keyHex, 'utf8').digest('hex').slice(0, KEY_ID_HEX);
}

function parseKey(keyHex: string, name: string): Buffer {
  if (!keyHex || keyHex.length < ENCRYPTION.KEY_LENGTH * 2) {
    throw new Error(`${name} must be a 64-character hex string`);
  }
  return Buffer.from(keyHex, 'hex');
}

interface KeyRing {
  currentId: string;
  keys: Map<string, Buffer>; // current key first
}

function keyRing(): KeyRing {
  const current = env.ENCRYPTION_KEY;
  const previous = env.ENCRYPTION_KEY_PREVIOUS;
  const currentId = keyId(current);
  const keys = new Map([[currentId, parseKey(current, 'ENCRYPTION_KEY')]]);
  if (previous && keyId(previous) !== currentId) {
    keys.set(keyId(previous), parseKey(previous, 'ENCRYPTION_KEY_PREVIOUS'));
  }
  return { currentId, keys };
}

export function encrypt(plaintext: string): string {
  const { currentId, keys } = keyRing();
  const iv = randomBytes(ENCRYPTION.IV_LENGTH);
  const cipher = createCipheriv(ENCRYPTION.ALGORITHM, keys.get(currentId) as Buffer, iv);

  let encrypted = cipher.update(plaintext, 'utf8', 'hex');
  encrypted += cipher.final('hex');

  const tag = cipher.getAuthTag();
  return `k${currentId}:${iv.toString('hex')}:${tag.toString('hex')}:${encrypted}`;
}

function decryptWith(key: Buffer, parts: string[]): string {
  const [ivHex, tagHex, data] = parts;
  const decipher = createDecipheriv(ENCRYPTION.ALGORITHM, key, Buffer.from(ivHex, 'hex'));
  decipher.setAuthTag(Buffer.from(tagHex, 'hex'));
  let decrypted = decipher.update(data, 'hex', 'utf8');
  decrypted += decipher.final('utf8');
  return decrypted;
}

function splitParts(raw: string): string[] {
  const parts = raw.split(':');
  if (parts.length !== 3 || !parts[0] || !parts[1]) {
    throw new Error('Invalid ciphertext format');
  }
  return parts;
}

export function decrypt(ciphertext: string): string {
  const { keys } = keyRing();
  const tagged = TAGGED.exec(ciphertext);
  if (tagged) {
    const parts = splitParts(tagged[2]);
    const key = keys.get(tagged[1]);
    if (!key) throw new Error(`Cannot decrypt: key id ${tagged[1]} is not configured`);
    return decryptWith(key, parts);
  }

  // Legacy: unversioned, or "v1:". Written with the original key, which is now the
  // current key (no rotation yet) or the previous one (rotation in progress).
  const parts = splitParts(
    ciphertext.startsWith(LEGACY_PREFIX) ? ciphertext.slice(LEGACY_PREFIX.length) : ciphertext,
  );
  for (const key of keys.values()) {
    try {
      return decryptWith(key, parts);
    } catch {
      // wrong key (GCM authentication failed): try the next one
    }
  }
  throw new Error('Cannot decrypt: no key matches any configured key');
}

/** True only for ciphertext already written with the current key (the re-encryption test). */
export function isCurrentKey(ciphertext: string): boolean {
  return TAGGED.exec(ciphertext)?.[1] === keyRing().currentId;
}
