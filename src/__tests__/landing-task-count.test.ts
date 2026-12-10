/**
 * The homepage methodology figure must equal the audit task catalogue
 * (decision 2026-12-10: the catalogue is the SSOT — 4,181, not the WhatsApp
 * brief's older 4,174). Intent: when the catalogue grows or shrinks, the
 * homepage stat and the FAQ answer must be updated with it, or this goes red.
 */
import fs from 'fs';
import path from 'path';
import { FAQ, WHY_RAIVAN } from '@/config/strings';

type Catalogue = Array<{ stage: string; cats: Array<{ subs: Array<[string, number]> }> }>;

const catalogue: Catalogue = JSON.parse(
  fs.readFileSync(
    path.join(process.cwd(), 'docs', 'raivan', 'source', 'RAIVAN_Audit_Task_Catalogue.json'),
    'utf-8',
  ),
);

const total = catalogue
  .flatMap((stage) => stage.cats)
  .flatMap((cat) => cat.subs)
  .reduce((sum, [, count]) => sum + count, 0);
const formatted = total.toLocaleString('en-IN');

describe('Audit task count on the homepage', () => {
  it('the catalogue has 6 stages and 16 categories', () => {
    expect(catalogue).toHaveLength(6);
    expect(catalogue.flatMap((s) => s.cats)).toHaveLength(16);
    expect(WHY_RAIVAN.METHOD_STAT_LABEL).toContain('16 categories');
  });

  it('the methodology stat equals the catalogue total', () => {
    expect(WHY_RAIVAN.METHOD_STAT).toBe(formatted);
  });

  it('every task count quoted in the FAQ equals the catalogue total', () => {
    const quoted = FAQ.ITEMS.flatMap((i) => [...i.a.matchAll(/(\d{1,3}(?:,\d{3})+)-task/g)]).map(
      (m) => m[1],
    );
    expect(quoted.length).toBeGreaterThan(0);
    for (const n of quoted) expect(n).toBe(formatted);
  });
});
