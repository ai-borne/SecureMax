/**
 * Prisma 7 client wiring (MASTER.md S18).
 * Prisma 7 has no built-in query engine: each client must get a pg driver
 * adapter on the right connection (web_app vs web_admin role). The adapter's
 * pool must keep Prisma 6's timeouts; node-pg's defaults would wait forever
 * for a connection.
 */

import { readFileSync } from 'fs';
import { join } from 'path';
import { parse } from 'pg-connection-string';

const mockPrismaClient = jest.fn();
const mockPrismaPg = jest.fn();

jest.mock('@/generated/prisma/client', () => ({
  PrismaClient: function (this: unknown, options: unknown) {
    mockPrismaClient(options);
  },
}));
jest.mock('@prisma/adapter-pg', () => ({
  PrismaPg: function (this: { config: unknown }, config: unknown) {
    mockPrismaPg(config);
    this.config = config;
  },
}));

const APP_URL = 'postgresql://web_app:p@db:5432/raivan';
const ADMIN_URL = 'postgresql://web_admin:p@db:5432/raivan';

function loadPrismaModule(): typeof import('@/lib/prisma') {
  let mod: typeof import('@/lib/prisma') | undefined;
  jest.isolateModules(() => {
    mod = jest.requireActual<typeof import('@/lib/prisma')>('@/lib/prisma');
  });
  return mod!;
}

beforeEach(() => {
  mockPrismaClient.mockClear();
  mockPrismaPg.mockClear();
  const g = globalThis as { prisma?: unknown; prismaAdmin?: unknown };
  delete g.prisma;
  delete g.prismaAdmin;
  process.env.DATABASE_URL = APP_URL;
  process.env.ADMIN_DATABASE_URL = ADMIN_URL;
});

describe('Prisma client wiring', () => {
  it('builds the app client on a pg adapter for DATABASE_URL (web_app role)', () => {
    loadPrismaModule();
    expect(mockPrismaPg).toHaveBeenCalledWith(
      expect.objectContaining({ connectionString: APP_URL }),
    );
    const options = mockPrismaClient.mock.calls[0][0] as { adapter: { config: unknown } };
    expect(options.adapter.config).toEqual(expect.objectContaining({ connectionString: APP_URL }));
  });

  it("keeps Prisma 6's pool timeouts instead of node-pg's wait-forever default", () => {
    loadPrismaModule();
    const config = mockPrismaPg.mock.calls[0][0] as Record<string, number>;
    expect(config.connectionTimeoutMillis).toBe(5_000);
    expect(config.idleTimeoutMillis).toBe(300_000);
  });

  it('builds the admin client on its own adapter for ADMIN_DATABASE_URL (web_admin role)', () => {
    const { getAdminPrisma } = loadPrismaModule();
    mockPrismaPg.mockClear();
    getAdminPrisma();
    expect(mockPrismaPg).toHaveBeenCalledWith(
      expect.objectContaining({ connectionString: ADMIN_URL, connectionTimeoutMillis: 5_000 }),
    );
  });

  it('refuses to build the admin client without ADMIN_DATABASE_URL', () => {
    delete process.env.ADMIN_DATABASE_URL;
    const { getAdminPrisma } = loadPrismaModule();
    expect(() => getAdminPrisma()).toThrow(/ADMIN_DATABASE_URL/);
  });
});

/**
 * Production Postgres serves a self-signed cert (deploy/gen-db-cert.sh). node-pg
 * reads a plain `sslmode=require` as full verification and would refuse it, so
 * Next.js could not reach the database at all. The URLs must keep TLS on with
 * libpq semantics: encrypted, cert not verified (what Prisma 6 did).
 */
describe('production Next.js database URLs', () => {
  const compose = readFileSync(join(process.cwd(), 'docker-compose.prod.yml'), 'utf8');
  const nextjsBlock = compose.split(/\n {2}nextjs:\n/)[1].split(/\n {2}\w+:\n/)[0];

  it.each(['DATABASE_URL', 'ADMIN_DATABASE_URL'])(
    '%s keeps TLS on and accepts the internal cert',
    (key) => {
      const url = nextjsBlock.match(new RegExp(`\\b${key}: '([^']+)'`))?.[1];
      expect(url).toBeDefined();
      const ssl = parse(url!.replace(/\$\{[^}]+\}/g, 'x')).ssl;
      expect(ssl).toEqual(expect.objectContaining({ rejectUnauthorized: false }));
    },
  );
});
