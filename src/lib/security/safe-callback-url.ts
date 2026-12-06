/**
 * Validates a post-sign-in callbackUrl is a same-origin relative path (open-redirect guard).
 * Browsers read `\` as `/` and strip tabs/newlines from URLs, so `/\evil.com` and
 * `/<TAB>/evil.com` both become `//evil.com` — reject backslashes and control characters.
 */
export function sanitizeCallbackUrl(raw: string | undefined): string | null {
  if (!raw) return null;
  if (!raw.startsWith('/') || raw.startsWith('//')) return null;
  if (raw.includes(':') || raw.includes('\\')) return null;
  if (/[\u0000-\u001f\u007f]/.test(raw)) return null;
  return raw;
}
