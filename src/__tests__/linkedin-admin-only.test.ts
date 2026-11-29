/**
 * S2 — nothing reaches the LinkedIn company page without an admin approving it.
 * Intent: the only code that can call LinkedIn is reachable solely from admin
 * API routes. Fails if any scheduled job, user route or the AI service gains
 * a path to post automatically.
 */

import fs from 'fs';
import path from 'path';

const ROOT = path.resolve(__dirname, '..', '..');
const PUBLISHERS = [
  'src/lib/admin/linkedin-post-service.ts',
  'src/lib/social/linkedin-publisher.ts',
];
const PUBLISHER_IMPORT =
  /from\s+['"](?:@\/lib\/admin\/linkedin-post-service|@\/lib\/social(?:\/[\w-]+)?|\.\/linkedin-publisher)['"]/;
const ADMIN_API = 'src/app/api/admin/';

function walk(dir: string, exts: string[], out: string[] = []): string[] {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (
      ['node_modules', '.next', '.venv', '__pycache__', '__tests__', 'tests'].includes(entry.name)
    )
      continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(full, exts, out);
    else if (exts.some((e) => entry.name.endsWith(e))) out.push(full);
  }
  return out;
}

const rel = (f: string) => path.relative(ROOT, f).split(path.sep).join('/');
const srcFiles = walk(path.join(ROOT, 'src'), ['.ts', '.tsx']).map(rel);

describe('LinkedIn posting is admin-only', () => {
  it('only the two publisher modules talk to the LinkedIn API (web)', () => {
    const callers = srcFiles.filter((f) =>
      fs.readFileSync(path.join(ROOT, f), 'utf8').includes('api.linkedin.com'),
    );
    expect(callers.sort()).toEqual([...PUBLISHERS].sort());
  });

  it('the AI service never talks to the LinkedIn API', () => {
    const py = walk(path.join(ROOT, 'ai-service'), ['.py']).filter((f) =>
      fs.readFileSync(f, 'utf8').includes('api.linkedin.com'),
    );
    expect(py.map(rel)).toEqual([]);
  });

  it('publishers are imported only by admin API routes', () => {
    const importers = srcFiles.filter(
      (f) =>
        !f.startsWith('src/lib/social/') &&
        PUBLISHER_IMPORT.test(fs.readFileSync(path.join(ROOT, f), 'utf8')),
    );
    expect(importers.length).toBeGreaterThan(0);
    expect(importers.filter((f) => !f.startsWith(ADMIN_API))).toEqual([]);
  });

  it('every admin route that can publish checks the admin role', () => {
    const routes = srcFiles.filter((f) => f.startsWith(ADMIN_API) && f.endsWith('/route.ts'));
    const publishing = routes.filter((f) => {
      const src = fs.readFileSync(path.join(ROOT, f), 'utf8');
      return PUBLISHER_IMPORT.test(src) || /from\s+['"]\.\/publish['"]/.test(src);
    });
    expect(publishing.length).toBeGreaterThan(0);
    for (const f of publishing) {
      expect(fs.readFileSync(path.join(ROOT, f), 'utf8')).toMatch(/verifyAdmin\(/);
    }
  });
});
