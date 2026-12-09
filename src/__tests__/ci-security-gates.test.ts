/**
 * CI security gates (MASTER.md S4).
 * Before S4 no scan could fail the build (`|| true`, `continue-on-error`, Trivy
 * without `exit-code`, gitleaks without rules) and actions floated on tags or
 * branches. These tests read the workflow and config files and fail if any gate
 * is weakened, so a red scan stays red.
 */

import { existsSync, readFileSync } from 'fs';
import { join } from 'path';

const read = (file: string) => readFileSync(join(process.cwd(), file), 'utf8');
const workflow = read('.github/workflows/ci-cd.yml');

interface Step {
  name: string;
  text: string;
}

/** Splits the workflow into steps: each starts at a `- name:` or `- uses:` list item. */
const steps: Step[] = workflow
  .split(/^\s*- (?=name:|uses:)/m)
  .slice(1)
  .map((text) => ({ name: text.match(/name:\s*(.+)/)?.[1]?.trim() ?? text.split('\n')[0], text }));

const SCAN = /trivy|bandit|npm audit|pip-audit|gitleaks|dependency-check|sarif/i;
const scanSteps = steps.filter((s) => SCAN.test(s.text));
const trivySteps = steps.filter((s) => /uses:\s*aquasecurity\/trivy-action/.test(s.text));
const REPORT_ONLY = /\(report only\)/;

describe('scan steps can fail the build', () => {
  it('finds the scans this test is meant to guard', () => {
    const names = scanSteps.map((s) => s.name).join(' | ');
    for (const tool of [/bandit/i, /pip-audit/i, /npm audit/i, /gitleaks/i, /trivy/i]) {
      expect(names).toMatch(tool);
    }
  });

  it.each(scanSteps.map((s) => [s.name, s] as const))('%s: no `|| true`', (_n, step) => {
    expect(step.text).not.toMatch(/\|\|\s*true/);
  });

  it.each(scanSteps.map((s) => [s.name, s] as const))('%s: no continue-on-error', (_n, step) => {
    expect(step.text).not.toMatch(/continue-on-error:\s*true/);
  });

  it('no job is allowed to fail silently (job-level continue-on-error)', () => {
    // Step-level entries are indented 8; a job-level one is indented 4.
    expect(workflow).not.toMatch(/^ {4}continue-on-error:/m);
  });

  it('`|| true` appears only on the known e2e debt line (MASTER.md S20)', () => {
    const hits = workflow.split('\n').filter((l) => /\|\|\s*true/.test(l));
    expect(hits).toEqual(['        run: npm run test:e2e || true']);
  });
});

describe('one failing step does not hide the other scans in its job', () => {
  it.each([/Bandit/, /pip-audit/, /Gitleaks/])('%s runs even if an earlier step failed', (name) => {
    const step = scanSteps.find((s) => name.test(s.name));
    expect(step?.text).toMatch(/if:\s*\$\{\{\s*!cancelled\(\)\s*\}\}/);
  });
});

describe('Trivy', () => {
  it('runs on both images and on the repository', () => {
    expect(trivySteps.filter((s) => /image-ref/.test(s.text)).length).toBeGreaterThanOrEqual(1);
    expect(trivySteps.some((s) => /scan-type:\s*'?fs'?/.test(s.text))).toBe(true);
  });

  it.each(trivySteps.filter((s) => !REPORT_ONLY.test(s.name)).map((s) => [s.name, s] as const))(
    '%s: fails on fixable HIGH/CRITICAL',
    (_n, step) => {
      expect(step.text).toMatch(/exit-code:\s*'?1'?/);
      expect(step.text).toMatch(/severity:\s*'?HIGH,CRITICAL'?/);
      expect(step.text).toMatch(/ignore-unfixed:\s*'?true'?/);
    },
  );

  it.each(trivySteps.filter((s) => REPORT_ONLY.test(s.name)).map((s) => [s.name, s] as const))(
    '%s: the only Trivy steps allowed not to fail are the unfixed-findings reports',
    (_n, step) => {
      expect(step.text).toMatch(/exit-code:\s*'?0'?/);
      expect(step.text).not.toMatch(/ignore-unfixed:\s*'?true'?/);
    },
  );

  it('pins the Trivy binary version, not just the action', () => {
    for (const step of trivySteps) expect(step.text).toMatch(/version:\s*'?v\d+\.\d+\.\d+'?/);
  });

  it('does not upload SARIF (no code scanning on this plan) or run OWASP Dependency-Check', () => {
    expect(workflow).not.toMatch(/upload-sarif/);
    expect(workflow).not.toMatch(/Dependency-Check/i);
    expect(workflow).not.toMatch(/format:\s*'?sarif'?/);
  });
});

describe('every other gate', () => {
  it('npm audit fails on high', () => {
    expect(workflow).toMatch(/npm audit --audit-level=high/);
  });

  it('bandit fails on high severity findings outside tests', () => {
    expect(workflow).toMatch(/bandit .*--severity-level high/);
    expect(workflow).toMatch(/bandit .*-x [^\n]*tests/);
  });

  it('gitleaks runs as the pinned CLI with a checksum check (the action needs a licence)', () => {
    expect(workflow).not.toMatch(/gitleaks\/gitleaks-action/);
    expect(workflow).toMatch(/sha256sum -c/);
    expect(workflow).toMatch(/gitleaks git /);
    expect(workflow).toMatch(/--exit-code 1/);
    // Without --log-opts=HEAD it scans every branch, so one bad branch fails every other PR.
    expect(workflow).toMatch(/gitleaks git .*--log-opts=HEAD/);
  });

  it('gitleaks config keeps the default rules (without useDefault it loads no rules at all)', () => {
    const toml = read('.gitleaks.toml');
    expect(toml).toMatch(/\[extend\][\s\S]*useDefault\s*=\s*true/);
  });

  it('images are scanned before they are pushed', () => {
    const scanAt = workflow.search(/image-ref:/);
    const pushAt = workflow.search(/name: Push Docker image/);
    expect(scanAt).toBeGreaterThan(0);
    expect(pushAt).toBeGreaterThan(scanAt);
    const buildStep = steps.find((s) => /Build Docker image/.test(s.name));
    expect(buildStep?.text).toMatch(/load:\s*true/);
    expect(buildStep?.text).not.toMatch(/push:\s*\$\{\{/);
  });

  it('pushes the image that was scanned instead of rebuilding it (a second build filled the runner disk)', () => {
    expect(workflow.match(/docker\/build-push-action@/g)).toHaveLength(1);
    const push = steps.find((s) => /Push Docker image/.test(s.name));
    expect(push?.text).toMatch(/docker push/);
    expect(push?.text).toMatch(/github\.ref == 'refs\/heads\/main'/);
  });

  it('one failing image does not cancel the scan of the other (fail-fast off)', () => {
    expect(workflow).toMatch(/fail-fast:\s*false/);
  });

  it('a weekly scheduled run surfaces new CVEs without a commit', () => {
    expect(workflow).toMatch(/schedule:[\s\S]*cron:/);
  });
});

describe('the summary job gates on every job', () => {
  const jobIds = [...workflow.matchAll(/^ {2}([a-z][a-z0-9-]*):\s*$/gm)]
    .map((m) => m[1])
    .filter((id) => !['push', 'pull_request', 'schedule'].includes(id));
  const needs = workflow.match(/quality-summary:[\s\S]*?needs:\s*\[([\s\S]*?)\]/)?.[1] ?? '';

  it.each(
    jobIds.filter((id) => !['quality-summary', 'deploy-staging', 'deploy-production'].includes(id)),
  )('quality-summary needs %s', (id) => {
    expect(needs).toContain(id);
  });

  it('fails when any needed job failed or was cancelled', () => {
    expect(workflow).toMatch(/contains\(needs\.\*\.result, 'failure'\)/);
    expect(workflow).toMatch(/contains\(needs\.\*\.result, 'cancelled'\)/);
  });
});

describe('actions are pinned to commit SHAs', () => {
  const uses = [...workflow.matchAll(/^\s*(?:- )?uses:\s*(\S+)/gm)].map((m) => m[1]);

  it('finds the actions', () => {
    expect(uses.length).toBeGreaterThan(10);
  });

  it.each([...new Set(uses)])('%s', (ref) => {
    expect(ref).toMatch(/^[\w.-]+\/[\w./-]+@[0-9a-f]{40}$/);
  });
});

describe('Dependabot', () => {
  const path = '.github/dependabot.yml';

  it('is configured', () => {
    expect(existsSync(join(process.cwd(), path))).toBe(true);
  });

  it.each([
    ['npm', '/'],
    ['pip', '/ai-service'],
    ['github-actions', '/'],
    ['docker', '/'],
  ])('updates %s in %s weekly', (eco, dir) => {
    const text = read(path);
    const block = text
      .split(/^ {2}- package-ecosystem:/m)
      .find((b) => b.trim().startsWith(`"${eco}"`));
    expect(block).toBeDefined();
    expect(block).toMatch(new RegExp(`directory:\\s*"${dir}"`));
    expect(block).toMatch(/interval:\s*"weekly"/);
  });
});

describe('Trivy allow-list (only for fixable findings we defer)', () => {
  const path = '.trivyignore.yaml';

  it('every entry has a statement and a future expiry, so it cannot hide a finding forever', () => {
    if (!existsSync(join(process.cwd(), path))) return;
    const entries = read(path)
      .split(/^\s*- id:/m)
      .slice(1);
    for (const e of entries) {
      expect(e).toMatch(/statement:\s*\S+/);
      const exp = e.match(/expired_at:\s*(\d{4}-\d{2}-\d{2})/)?.[1];
      expect(exp).toBeDefined();
      expect(new Date(exp as string).getTime()).toBeGreaterThan(Date.now());
    }
  });
});
