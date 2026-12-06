/** S14 — callbackUrl must be a same-origin relative path; browsers treat `\` and stripped tabs as `/`. */
import { sanitizeCallbackUrl } from '@/lib/security/safe-callback-url';

describe('sanitizeCallbackUrl', () => {
  it.each(['/dashboard', '/questionnaire?session=abc-123&track=hni', '/admin'])('accepts %s', (v) =>
    expect(sanitizeCallbackUrl(v)).toBe(v),
  );

  it.each([
    ['empty', ''],
    ['absolute URL', 'https://evil.com'],
    ['protocol-relative', '//evil.com'],
    ['backslash host', '/\\evil.com'],
    ['slash-backslash', '/\\/evil.com'],
    ['tab-split slashes', '/\t/evil.com'],
    ['newline-split slashes', '/\n/evil.com'],
    ['javascript scheme', 'javascript:alert(1)'],
    ['colon in path', '/a:b'],
    ['no leading slash', 'dashboard'],
  ])('rejects %s', (_n, v) => expect(sanitizeCallbackUrl(v)).toBeNull());

  it('returns null for undefined', () => expect(sanitizeCallbackUrl(undefined)).toBeNull());
});
