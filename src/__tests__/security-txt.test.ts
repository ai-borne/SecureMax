/**
 * S10a: /.well-known/security.txt (RFC 9116).
 * Each test fails if its control is removed or the file is left to go stale.
 */
import { buildSecurityTxt } from '@/lib/security/security-txt';
import { SECURITY_TXT } from '@/config/security';
import { APP } from '@/config/strings';
import { GET } from '@/app/.well-known/security.txt/route';

const ONE_YEAR_MS = 366 * 24 * 60 * 60 * 1000;

function field(body: string, name: string): string | undefined {
  return body
    .split('\n')
    .find((l) => l.startsWith(`${name}:`))
    ?.slice(name.length + 1)
    .trim();
}

describe('security.txt content', () => {
  const body = buildSecurityTxt();

  it('has a mailto Contact that points at the configured address', () => {
    expect(field(body, 'Contact')).toBe(`mailto:${SECURITY_TXT.CONTACT_EMAIL}`);
  });

  it('has a Canonical URL on the production origin', () => {
    expect(field(body, 'Canonical')).toBe(`${APP.URL}/.well-known/security.txt`);
  });

  it('has an Expires that is in the future and at most one year ahead (RFC 9116)', () => {
    const expires = Date.parse(field(body, 'Expires') ?? '');
    expect(Number.isNaN(expires)).toBe(false);
    // Fails once the file is stale: renew SECURITY_TXT.EXPIRES in src/config/security.ts.
    expect(expires).toBeGreaterThan(Date.now());
    expect(expires - Date.now()).toBeLessThanOrEqual(ONE_YEAR_MS);
  });

  it('declares Preferred-Languages', () => {
    expect(field(body, 'Preferred-Languages')).toBe('en');
  });

  it('contains no secrets or stray whitespace-only fields', () => {
    expect(body.endsWith('\n')).toBe(true);
    expect(body).not.toMatch(/key|token|password/i);
  });
});

describe('GET /.well-known/security.txt', () => {
  it('serves the file as plain text with 200', async () => {
    const res = await GET();
    expect(res.status).toBe(200);
    expect(res.headers.get('content-type')).toMatch(/^text\/plain/);
    expect(await res.text()).toBe(buildSecurityTxt());
  });
});
