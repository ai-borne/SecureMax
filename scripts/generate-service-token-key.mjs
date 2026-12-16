#!/usr/bin/env node
// S8: make an Ed25519 keypair for FastAPI service tokens.
// The PRIVATE key is written to the file you name (mode 0600), never printed.
// Only the PUBLIC value is printed, as "kid=base64" for SERVICE_TOKEN_PUBLIC_KEYS.
// Usage: node scripts/generate-service-token-key.mjs <kid> <private-key-output-file>
import { generateKeyPairSync } from 'node:crypto';
import { writeFileSync } from 'node:fs';

const [kid, out] = process.argv.slice(2);
if (!kid || !out || !/^[A-Za-z0-9_-]+$/.test(kid)) {
  console.error(
    'Usage: node scripts/generate-service-token-key.mjs <kid> <private-key-output-file>',
  );
  process.exit(1);
}
const { privateKey, publicKey } = generateKeyPairSync('ed25519');
writeFileSync(out, privateKey.export({ format: 'der', type: 'pkcs8' }).toString('base64') + '\n', {
  mode: 0o600,
  flag: 'wx',
});
const pub = publicKey.export({ format: 'der', type: 'spki' }).subarray(-32).toString('base64');
console.log(`SERVICE_TOKEN_PUBLIC_KEYS entry (public, safe to share): ${kid}=${pub}`);
console.log(
  `Private key written to ${out}. Set SERVICE_TOKEN_KID=${kid} and load the file into SERVICE_TOKEN_PRIVATE_KEY, then delete the file.`,
);
