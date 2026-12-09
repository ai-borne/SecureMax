/**
 * Container image hardening (MASTER.md S4).
 * Trivy flagged 49 high/critical findings in the frontend image: 37 were in the
 * copy of npm bundled with the Node base image, 12 in outdated Alpine packages.
 * Each assertion below fails if the matching control is removed.
 */

import { readFileSync } from 'fs';
import { join } from 'path';

const read = (file: string) => readFileSync(join(process.cwd(), file), 'utf8');

const frontend = read('Dockerfile.frontend');
const backend = read('Dockerfile.backend');
const stages = frontend.split(/^FROM /m).slice(1);
const builder = stages[0];
const runtime = stages[1];

describe('Dockerfile.frontend', () => {
  it('has a builder stage (used as the migrate target) and a runtime stage', () => {
    expect(stages).toHaveLength(2);
    expect(builder).toMatch(/AS builder/);
  });

  it.each([
    ['builder', () => builder],
    ['runtime', () => runtime],
  ])('%s stage uses a supported Node LTS (not end-of-life Node 20)', (_n, stage) => {
    expect(stage().split('\n')[0]).toMatch(/^node:(22|24)-alpine/);
  });

  it('runtime stage removes npm, npx and corepack (their bundled deps carry the CVEs)', () => {
    expect(runtime).toMatch(/rm -rf[^\n]*\/usr\/local\/lib\/node_modules\/npm/);
    expect(runtime).toMatch(/\/usr\/local\/bin\/npm/);
    expect(runtime).toMatch(/\/usr\/local\/bin\/npx/);
    expect(runtime).toMatch(/corepack/);
  });

  it('runtime stage starts Next.js directly, not through npm', () => {
    const cmd = runtime.match(/^CMD .*$/m)?.[0] ?? '';
    expect(cmd).not.toMatch(/npm|npx/);
    expect(cmd).toMatch(/next/);
  });

  it('runtime stage upgrades OS packages so fixed CVEs are picked up', () => {
    expect(runtime).toMatch(/apk upgrade/);
  });

  it('runtime stage has a cache-busting stamp before the upgrade (CI passes the date)', () => {
    expect(runtime).toMatch(/ARG OS_UPDATE_STAMP[\s\S]*apk upgrade/);
  });

  it('runtime stage does not install the openssl package (Prisma 7 has no query engine)', () => {
    expect(runtime).not.toMatch(/apk add[^\n]*\bopenssl\b/);
  });

  it('builder stage keeps npm: the one-off migrate service runs `npx prisma`', () => {
    expect(builder).not.toMatch(/rm -rf[^\n]*node_modules\/npm/);
  });
});

describe('Dockerfile.backend', () => {
  const runtimeStage = backend.split(/^FROM /m).slice(1)[1];

  it('upgrades Debian packages in the runtime stage', () => {
    expect(runtimeStage).toMatch(/apt-get upgrade/);
  });

  it('has a cache-busting stamp before the upgrade (CI passes the date)', () => {
    expect(runtimeStage).toMatch(/ARG OS_UPDATE_STAMP[\s\S]*apt-get upgrade/);
  });

  it('removes setuptools and wheel (vendored copies carry known CVEs; not used at runtime)', () => {
    expect(runtimeStage).toMatch(/pip uninstall -y[^\n]*setuptools[^\n]*wheel/);
  });
});

describe('Node version in CI matches the image', () => {
  const ci = read('.github/workflows/ci-cd.yml');

  it('uses Node 24 everywhere', () => {
    expect(ci).toMatch(/NODE_VERSION: '24'/);
    expect(ci).toMatch(/node-version: \[24\.x\]/);
    expect(ci).not.toMatch(/'20'|20\.x/);
  });
});
