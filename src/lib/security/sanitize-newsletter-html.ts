/**
 * S2 — allowlist sanitiser for the newsletter HTML shown on /intelligence.
 *
 * The HTML is built by the AI service (ai-service/newsletter/render_website.py)
 * from Gemini output derived from scraped articles, which is untrusted. The
 * renderer already escapes text; this is the second layer at the raw-HTML sink
 * (dangerouslySetInnerHTML), so a renderer bug or a tampered DB row still
 * cannot inject scripts, handlers, forms, frames or outside links.
 *
 * Allowlist mirrors exactly what render_website.py emits.
 */

import sanitizeHtml from 'sanitize-html';

const OPTIONS: sanitizeHtml.IOptions = {
  allowedTags: [
    'article',
    'header',
    'footer',
    'section',
    'div',
    'span',
    'h1',
    'h2',
    'h3',
    'h4',
    'p',
    'ul',
    'li',
    'strong',
    'em',
    'blockquote',
    'a',
  ],
  allowedAttributes: {
    '*': ['class'],
    section: ['class', 'data-domain'],
    a: ['class', 'href'],
  },
  // No absolute URLs at all: only same-site relative links (e.g. /security-audit).
  allowedSchemes: [],
  allowProtocolRelative: false,
};

export function sanitizeNewsletterHtml(html: string): string {
  return sanitizeHtml(html, OPTIONS);
}
