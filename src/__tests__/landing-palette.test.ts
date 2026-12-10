/**
 * Homepage brand look (N22, decision 2026-12-10): one light RAIVAN look with
 * charcoal bookends. Intent: a palette tweak that drops any text pair below
 * WCAG AA, or a `dark:` class sneaking back into the homepage tokens, or the
 * dark-mode opt-out being removed, must turn this red.
 */
import fs from 'fs';
import path from 'path';
import { LANDING_HEADER_STYLES, LANDING_STORY_STYLES } from '@/config/colors';

const css = fs.readFileSync(path.join(process.cwd(), 'src', 'app', 'globals.css'), 'utf-8');

const palette: Record<string, string> = Object.fromEntries(
  [...css.matchAll(/--color-raivan-([a-z]+):\s*(#[0-9a-f]{6})/gi)].map((m) => [m[1], m[2]]),
);

const channel = (v: number) => {
  const c = v / 255;
  return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
};
const luminance = (hex: string) => {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
  return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b);
};
const contrast = (a: string, b: string) => {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
};

/** Every text-on-background pair the homepage uses. */
const PAIRS: Array<[text: string, bg: string]> = [
  ['ink', 'page'],
  ['ink', 'paper'],
  ['ink', 'stone'],
  ['muted', 'page'],
  ['muted', 'paper'],
  ['muted', 'stone'],
  ['paper', 'charcoal'],
  ['paper', 'graphite'],
  ['mist', 'charcoal'],
  ['mist', 'graphite'],
  ['ink', 'paper'], // CTA on dark: ink text on a paper button
  ['paper', 'charcoal'], // CTA on light: paper text on a charcoal button
];

describe('RAIVAN homepage palette', () => {
  it('defines every brand colour in globals.css', () => {
    for (const name of ['charcoal', 'graphite', 'ink', 'page', 'paper', 'stone', 'muted', 'mist']) {
      expect(palette[name]).toMatch(/^#[0-9a-f]{6}$/i);
    }
  });

  it.each(PAIRS)('%s text on %s meets WCAG AA (4.5:1)', (text, bg) => {
    expect(contrast(palette[text], palette[bg])).toBeGreaterThanOrEqual(4.5);
  });

  it('homepage tokens carry no dark: variants (one brand look)', () => {
    for (const value of [
      ...Object.values(LANDING_STORY_STYLES).flat(),
      ...Object.values(LANDING_HEADER_STYLES),
    ]) {
      expect(value).not.toContain('dark:');
    }
  });

  it('the page wrapper opts out of OS dark mode, and globals.css honours the opt-out', () => {
    expect(LANDING_STORY_STYLES.page).toContain('brand-light');
    expect(css).toMatch(
      /@custom-variant dark[\s\S]*:not\(:where\(\.brand-light, \.brand-light \*\)\)/,
    );
  });
});
