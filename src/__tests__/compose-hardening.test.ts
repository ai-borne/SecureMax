/**
 * Container runtime hardening (MASTER.md S6). Before this, the production
 * containers kept every Linux capability, could gain privileges, had writable
 * root filesystems and had no memory or process limits, so one compromised
 * service could exhaust the 8 GB host or write to its own image.
 * Each assertion fails if the matching control is removed from
 * docker-compose.prod.yml. (Text-based like compose-question-graph.test.ts:
 * the file uses the compose-only `!reset` tag, which YAML parsers reject.)
 */

import fs from 'fs';
import path from 'path';

const prod = fs.readFileSync(path.join(process.cwd(), 'docker-compose.prod.yml'), 'utf-8');

/** Text of one service block under `services:` (two-space indented key). */
function serviceBlock(name: string): string {
  const match = prod.match(new RegExp(`^  ${name}:\\n((?:(?:    .*)?\\n)+)`, 'm'));
  return match?.[1] ?? '';
}

const LONG_RUNNING = ['postgres', 'nextjs', 'fastapi', 'caddy'];

describe.each(LONG_RUNNING)('docker-compose.prod.yml: %s', (service) => {
  const block = serviceBlock(service);

  it('is defined in the prod override', () => {
    expect(block).not.toBe('');
  });

  it('cannot gain privileges (no-new-privileges)', () => {
    expect(block).toMatch(/security_opt:\n\s+- no-new-privileges:true/);
  });

  it('drops all Linux capabilities', () => {
    expect(block).toMatch(/cap_drop:\n\s+- ALL/);
  });

  it('has a memory limit and a process limit', () => {
    expect(block).toMatch(/^ {4}mem_limit: \S+/m);
    expect(block).toMatch(/^ {4}pids_limit: \d+/m);
  });
});

describe('docker-compose.prod.yml: read-only root filesystems', () => {
  it.each(['nextjs', 'fastapi', 'caddy'])('%s runs read_only with a tmpfs /tmp', (service) => {
    const block = serviceBlock(service);
    expect(block).toMatch(/^ {4}read_only: true/m);
    expect(block).toMatch(/tmpfs:\n(?:\s+- .*\n)*?\s+- \/tmp\b/);
  });

  it('fastapi has a writable home and /dev/shm for headless Chromium', () => {
    const block = serviceBlock('fastapi');
    expect(block).toMatch(/- \/home\/fastapi\b/);
    expect(block).toMatch(/shm_size: \S+/);
  });

  it('nextjs has a writable Next.js cache dir', () => {
    expect(serviceBlock('nextjs')).toMatch(/- \/app\/\.next\/cache\b/);
  });
});

describe('docker-compose.prod.yml: capabilities added back', () => {
  it('caddy may only bind low ports (NET_BIND_SERVICE)', () => {
    const block = serviceBlock('caddy');
    expect(block).toMatch(/cap_add:\n\s+- NET_BIND_SERVICE\n(?!\s+- )/);
  });

  it('postgres adds back only what its entrypoint needs to chown data and drop to the postgres user', () => {
    const block = serviceBlock('postgres');
    const added = [
      ...(block.match(/cap_add:\n((?:\s+- \w+\n)+)/)?.[1].matchAll(/- (\w+)/g) ?? []),
    ].map((m) => m[1]);
    expect(added.sort()).toEqual(['CHOWN', 'DAC_OVERRIDE', 'FOWNER', 'SETGID', 'SETUID']);
  });

  it('nextjs and fastapi add no capabilities', () => {
    expect(serviceBlock('nextjs')).not.toMatch(/cap_add/);
    expect(serviceBlock('fastapi')).not.toMatch(/cap_add/);
  });
});
