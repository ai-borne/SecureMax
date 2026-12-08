import { PrismaPg } from '@prisma/adapter-pg';
import { PrismaClient } from '@/generated/prisma/client';
import { env } from '@/lib/env';

const globalForPrisma = globalThis as unknown as {
  prisma: PrismaClient | undefined;
  prismaAdmin: PrismaClient | undefined;
};

/**
 * Prisma 7 talks to Postgres through node-pg. Its pool would otherwise wait
 * forever for a connection; these restore Prisma 6's timeouts.
 */
function createClient(connectionString: string): PrismaClient {
  const adapter = new PrismaPg({
    connectionString,
    connectionTimeoutMillis: 5_000,
    idleTimeoutMillis: 300_000,
  });
  return new PrismaClient({ adapter });
}

export const prisma = globalForPrisma.prisma ?? createClient(env.DATABASE_URL);

if (process.env.NODE_ENV !== 'production') {
  globalForPrisma.prisma = prisma;
}

/**
 * Client for cross-tenant queries, connected as the `web_admin` role
 * (ADMIN_DATABASE_URL). Only `withRlsBypass` should call this. Created on first
 * use so builds and tests never need the admin credential.
 */
export function getAdminPrisma(): PrismaClient {
  if (globalForPrisma.prismaAdmin) return globalForPrisma.prismaAdmin;
  const url = env.ADMIN_DATABASE_URL;
  if (!url) {
    // Fail loud: falling back to DATABASE_URL would make every admin page
    // silently show zero rows under RLS.
    throw new Error('ADMIN_DATABASE_URL is not set (web_admin role connection)');
  }
  globalForPrisma.prismaAdmin = createClient(url);
  return globalForPrisma.prismaAdmin;
}
