/**
 * S2 — /intelligence renders newsletter HTML with dangerouslySetInnerHTML.
 * Intent: whatever reaches that sink is reduced to the renderer's own
 * structure; scripts, handlers, frames, forms and outside links never survive.
 * The page test fails if the page stops calling the sanitiser.
 */

import { renderToStaticMarkup } from 'react-dom/server';
import { sanitizeNewsletterHtml } from '@/lib/security/sanitize-newsletter-html';

const mockFindFirst = jest.fn();
jest.mock('@/lib/prisma', () => ({
  prisma: { newsletter: { findFirst: (...a: unknown[]) => mockFindFirst(...a) } },
}));

const HOSTILE = [
  '<article class="intelligence-report">',
  '<section class="theme-card" data-domain="CPP-01"><h3>Theme</h3>',
  '<p>Safe text</p>',
  '<script>steal()</script>',
  '<img src="x" onerror="steal()">',
  '<p onclick="steal()">Click</p>',
  '<iframe src="https://evil.example"></iframe>',
  '<form action="https://evil.example"><input name="pw"></form>',
  '<a href="javascript:steal()">js</a>',
  '<a href="https://secure-check-cams.in">verify cameras</a>',
  '<a href="//evil.example">proto</a>',
  '<a href="/security-audit" class="cta-button">Start</a>',
  '</section></article>',
].join('');

describe('sanitizeNewsletterHtml', () => {
  const out = sanitizeNewsletterHtml(HOSTILE);

  it('removes scripts, handlers, frames and forms', () => {
    expect(out).not.toMatch(/<script|steal\(|onerror|onclick|<iframe|<form|<input|<img/i);
  });

  it('removes javascript:, absolute and protocol-relative links', () => {
    expect(out).not.toMatch(/javascript:|secure-check-cams|evil\.example/i);
  });

  it('keeps the renderer structure and the relative CTA link', () => {
    expect(out).toContain('<section class="theme-card" data-domain="CPP-01">');
    expect(out).toContain('<p>Safe text</p>');
    expect(out).toContain('<a href="/security-audit" class="cta-button">Start</a>');
  });
});

describe('/intelligence page', () => {
  it('sanitises the stored newsletter HTML before rendering it', async () => {
    mockFindFirst.mockResolvedValue({
      id: 'n1',
      title: 'Weekly',
      websiteHtml: HOSTILE,
      executiveSummary: null,
      createdAt: new Date('2026-11-28T00:00:00Z'),
    });
    const { default: IntelligencePage } = await import('@/app/intelligence/page');

    const html = renderToStaticMarkup(await IntelligencePage());

    expect(html).toContain('Safe text');
    expect(html).not.toMatch(/<script|onerror|secure-check-cams|javascript:/i);
  });
});
