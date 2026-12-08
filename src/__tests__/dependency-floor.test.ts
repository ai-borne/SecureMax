/**
 * Security floor for framework packages (MASTER.md S16).
 * Fails if an installed version drops below the release that fixes the
 * critical/high advisories we were exposed to (Next.js Server Actions DoS and
 * proxy bypass; Auth.js fail-open on configuration errors). Prisma 7 and its
 * config parser's dependencies (deepmerge-ts stack exhaustion, effect ReDoS)
 * are pinned the same way (MASTER.md S18).
 */

import { readFileSync } from 'fs';
import { join } from 'path';

const FLOORS: Record<string, string> = {
  next: '16.5.1',
  'next-auth': '5.0.0-beta.32',
  '@auth/core': '0.41.3',
  sharp: '0.35.6',
  zod: '4.6.7',
  prisma: '7.10.1',
  '@prisma/client': '7.10.1',
  'deepmerge-ts': '8.0.0',
  effect: '3.22.1',
};

function installedVersion(pkg: string): string {
  const file = join(process.cwd(), 'node_modules', pkg, 'package.json');
  return (JSON.parse(readFileSync(file, 'utf8')) as { version: string }).version;
}

/** Compares numeric parts in order; good enough for x.y.z and x.y.z-beta.N. */
function isAtLeast(version: string, floor: string): boolean {
  const a = (version.match(/\d+/g) ?? []).map(Number);
  const b = (floor.match(/\d+/g) ?? []).map(Number);
  for (let i = 0; i < Math.max(a.length, b.length); i++) {
    const diff = (a[i] ?? 0) - (b[i] ?? 0);
    if (diff !== 0) return diff > 0;
  }
  return true;
}

describe('dependency security floor', () => {
  it('compares versions correctly', () => {
    expect(isAtLeast('16.2.6', '16.5.1')).toBe(false);
    expect(isAtLeast('5.0.0-beta.31', '5.0.0-beta.32')).toBe(false);
    expect(isAtLeast('16.5.1', '16.5.1')).toBe(true);
    expect(isAtLeast('16.10.0', '16.5.1')).toBe(true);
  });

  it.each(Object.entries(FLOORS))('%s is at or above %s', (pkg, floor) => {
    expect(isAtLeast(installedVersion(pkg), floor)).toBe(true);
  });
});
