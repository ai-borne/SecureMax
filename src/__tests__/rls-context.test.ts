/**
 * Unit tests for the RLS tenant-context helpers and a structural guard on the
 * migration that defines the policies. Live-Postgres isolation is proven
 * separately by `scripts/verify-rls.sh` (npm run db:verify-rls).
 */

import { readFileSync } from 'fs';
import { join } from 'path';

// jest.setup.ts passes these helpers through for other suites; test the real ones here.
jest.unmock('@/lib/db/with-user-context');

interface ExecRawCall {
  strings: string[];
  values: unknown[];
}

const execRawCalls: ExecRawCall[] = [];

const txClient = {
  $executeRaw: (strings: TemplateStringsArray, ...values: unknown[]) => {
    execRawCalls.push({ strings: Array.from(strings), values });
    return Promise.resolve(1);
  },
  auditSession: { findMany: jest.fn() },
};

const transactionMock = jest.fn((cb: (tx: unknown) => unknown) => cb(txClient));
const adminTransactionMock = jest.fn<unknown, [(tx: unknown) => unknown, unknown?]>((cb) =>
  cb(txClient),
);

jest.mock('@/lib/prisma', () => ({
  prisma: { $transaction: (cb: (tx: unknown) => unknown) => transactionMock(cb) },
  getAdminPrisma: () => ({
    $transaction: (cb: (tx: unknown) => unknown, opts?: unknown) => adminTransactionMock(cb, opts),
  }),
}));

import { withUserContext, withRlsBypass } from '@/lib/db/with-user-context';

beforeEach(() => {
  execRawCalls.length = 0;
  transactionMock.mockClear();
  adminTransactionMock.mockClear();
});

describe('withUserContext', () => {
  it('runs the callback inside a single interactive transaction', async () => {
    await withUserContext('user_abc', async () => 'done');
    expect(transactionMock).toHaveBeenCalledTimes(1);
  });

  it('binds app.current_user_id via parameterised set_config (injection-safe)', async () => {
    await withUserContext('user_abc', async () => null);

    expect(execRawCalls).toHaveLength(1);
    const sql = execRawCalls[0].strings.join('?');
    expect(sql).toContain("set_config('app.current_user_id'");
    expect(sql).toContain('true'); // is_local => SET LOCAL semantics
    // The user id must be a bound value, never interpolated into the SQL text.
    expect(execRawCalls[0].values).toEqual(['user_abc']);
    expect(sql).not.toContain('user_abc');
  });

  it('passes the transaction client to the callback and returns its result', async () => {
    const result = await withUserContext('user_abc', async (tx) => {
      expect(tx).toBe(txClient);
      return 42;
    });
    expect(result).toBe(42);
  });

  it('fails loud on an empty userId (no ambiguous tenant boundary)', async () => {
    await expect(withUserContext('', async () => 'x')).rejects.toThrow(/non-empty userId/);
    expect(transactionMock).not.toHaveBeenCalled();
  });
});

describe('withRlsBypass', () => {
  it('runs on the web_admin connection, never the web_app one', async () => {
    const result = await withRlsBypass(async () => 'ok');

    expect(adminTransactionMock).toHaveBeenCalledTimes(1);
    expect(transactionMock).not.toHaveBeenCalled();
    expect(result).toBe('ok');
  });

  it('does not rely on a session setting (any connection could forge it)', async () => {
    await withRlsBypass(async () => 'ok');
    expect(execRawCalls).toHaveLength(0);
  });

  it('gives admin queries a longer transaction timeout than the default', async () => {
    await withRlsBypass(async () => 'ok');
    const opts = adminTransactionMock.mock.calls[0][1] as { timeout: number; maxWait: number };
    expect(opts.timeout).toBeGreaterThan(5_000);
    expect(opts.maxWait).toBeGreaterThan(2_000);
  });
});

describe('migration 20261127120000_rls_admin_roles', () => {
  const sql = readFileSync(
    join(process.cwd(), 'prisma/migrations/20261127120000_rls_admin_roles/migration.sql'),
    'utf8',
  );
  const statements = sql.replace(/^--.*$/gm, '');

  it('removes the app.bypass_rls escape hatch from every policy', () => {
    expect(statements).not.toContain('bypass_rls');
  });

  it.each(['audit_sessions', 'session_events', 'report_artifacts'])(
    'grants full access on %s only to the admin roles',
    (table) => {
      expect(statements).toMatch(
        new RegExp(`${table}_admin_access ON "${table}"\\s+TO web_admin, app_admin`),
      );
    },
  );
});

describe('migration 006_rls_tenant_isolation', () => {
  const migrationSql = readFileSync(
    join(process.cwd(), 'prisma/migrations/006_rls_tenant_isolation/migration.sql'),
    'utf8',
  );

  it.each(['audit_sessions', 'session_events', 'report_artifacts'])(
    'enables RLS and defines an isolation policy on %s',
    (table) => {
      expect(migrationSql).toContain(`ALTER TABLE "${table}" ENABLE ROW LEVEL SECURITY`);
      expect(migrationSql).toContain(`ON "${table}"`);
    },
  );

  it('keys policies on app.current_user_id with an app.bypass_rls escape hatch', () => {
    expect(migrationSql).toContain("current_setting('app.current_user_id', true)");
    expect(migrationSql).toContain("current_setting('app.bypass_rls', true) = 'on'");
  });

  it('enforces WITH CHECK to block cross-tenant writes on audit_sessions', () => {
    expect(migrationSql).toMatch(/audit_sessions_tenant_isolation[\s\S]*WITH CHECK/);
  });
});
