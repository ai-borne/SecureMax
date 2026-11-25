/**
 * Jest setup — runs after the test framework is installed in each test file.
 *
 * Registers @testing-library/jest-dom matchers (toBeInTheDocument, toHaveClass,
 * etc.). These are inert for the 57 default node-environment tests and only take
 * effect in files that opt into jsdom via `/** @jest-environment jsdom *​/`.
 */
import '@testing-library/jest-dom';

/**
 * RLS tenant-context helpers run queries inside `prisma.$transaction`, which the
 * per-file Prisma mocks don't implement. Pass the callback straight through to
 * whatever `@/lib/prisma` resolves to in that test file (usually its mock).
 * Plain functions (not jest.fn) so `resetAllMocks()` can't wipe them.
 * Real behaviour: src/__tests__/rls-context.test.ts (unmocks) + scripts/rls-verify.sql.
 * Intent tests (rls-wiring.test.ts) override this mock to assert who calls what.
 */
jest.mock('@/lib/db/with-user-context', () => {
  // Lazy require: must resolve the test file's own @/lib/prisma mock at call time.
  // eslint-disable-next-line @typescript-eslint/no-require-imports
  const client = () => require('@/lib/prisma').prisma;
  return {
    withUserContext: (_userId: string, fn: (tx: unknown) => unknown) => fn(client()),
    withRlsBypass: (fn: (tx: unknown) => unknown) => fn(client()),
  };
});
