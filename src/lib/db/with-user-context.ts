import { getAdminPrisma, prisma } from '@/lib/prisma';

/**
 * Per-request tenant context for Postgres Row-Level Security.
 *
 * RLS policies (migration `5_rls_tenant_isolation`) key on the `app.current_user_id`
 * GUC. These helpers run the supplied callback inside an interactive transaction and
 * set that GUC with `set_config(name, value, is_local => true)` — equivalent to
 * `SET LOCAL`, so the value is scoped to the transaction and reset automatically.
 *
 * `set_config` is used instead of a raw `SET LOCAL` statement because `SET LOCAL`
 * cannot be parameterised; `set_config` accepts a bind parameter, so the user id can
 * never be string-interpolated into SQL (injection-safe).
 */

/** The interactive-transaction client surface (no nested tx / lifecycle methods). */
export type RlsTxClient = Omit<
  typeof prisma,
  '$connect' | '$disconnect' | '$on' | '$transaction' | '$use' | '$extends'
>;

/**
 * Run `fn` with the tenant context bound to `userId`. RLS policies then restrict
 * every query inside `fn` to rows owned by that user.
 */
export async function withUserContext<T>(
  userId: string,
  fn: (tx: RlsTxClient) => Promise<T>,
): Promise<T> {
  if (!userId) {
    // Fail loud: an empty context would silently expose nothing (or, under bypass,
    // everything). Never allow an ambiguous tenant boundary.
    throw new Error('withUserContext requires a non-empty userId');
  }

  return prisma.$transaction(async (tx) => {
    await tx.$executeRaw`SELECT set_config('app.current_user_id', ${userId}, true)`;
    return fn(tx as RlsTxClient);
  });
}

/**
 * Admin queries scan many rows (analytics, reports table), so they get more time
 * than Prisma's defaults (2s to get a connection, 5s to finish).
 */
export const ADMIN_TX_OPTIONS = { maxWait: 5_000, timeout: 20_000 } as const;

/**
 * Run `fn` across tenants — for admin and trusted service paths only, behind an
 * authenticated admin/service check. Runs on the separate `web_admin` connection
 * (migration `20261127120000_rls_admin_roles`): the normal `web_app` connection
 * has no way to switch RLS off.
 */
export async function withRlsBypass<T>(fn: (tx: RlsTxClient) => Promise<T>): Promise<T> {
  return getAdminPrisma().$transaction((tx) => fn(tx as RlsTxClient), ADMIN_TX_OPTIONS);
}
