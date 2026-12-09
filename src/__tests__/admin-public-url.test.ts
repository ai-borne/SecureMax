/**
 * S24: manually added threat-intel links must be public http(s) URLs,
 * the same rule as the scraper's article_link_allowed (ai-service/scraper/url_guard.py).
 */
import { isPublicHttpUrl } from '@/lib/admin/public-url';
import { ThreatIntelAddSchema } from '@/lib/admin/validators';

const base = {
  title: 'Test',
  summary: 'This is a test summary for validation.',
  domainTags: ['CPP-01'],
};

describe('isPublicHttpUrl', () => {
  it.each([
    'https://example.com/article',
    'http://example.com/a?b=c#d',
    'https://news.example.co.in/path',
    'https://example.com:443/x',
    'http://example.com:80/x',
    'http://example.com:443/x', // same ports as url_guard.ALLOWED_PORTS, either scheme
    'https://8.8.8.8/x',
    'https://example.com./x',
  ])('accepts %s', (u) => {
    expect(isPublicHttpUrl(u)).toBe(true);
  });

  it.each([
    ['javascript:alert(1)', 'script scheme'],
    ['JaVaScRiPt:alert(1)', 'script scheme, mixed case'],
    ['data:text/html,<script>alert(1)</script>', 'data scheme'],
    ['file:///etc/passwd', 'file scheme'],
    ['ftp://example.com/x', 'ftp scheme'],
    ['not-a-url', 'not a url'],
    ['https://user:pw@example.com/x', 'userinfo'],
    ['https://example.com:8443/x', 'odd port'],
    ['http://localhost/x', 'localhost'],
    ['http://LOCALHOST./x', 'localhost with trailing dot'],
    ['http://app.localhost/x', '.localhost'],
    ['http://intranet/x', 'single-label name'],
    ['http://printer.local/x', '.local'],
    ['http://db.internal/x', '.internal'],
    ['http://127.0.0.1/x', 'loopback'],
    ['http://127.1/x', 'short loopback'],
    ['http://2130706433/x', 'decimal loopback'],
    ['http://0x7f000001/x', 'hex loopback'],
    ['http://0177.0.0.1/x', 'octal loopback'],
    ['http://169.254.169.254/latest/meta-data', 'cloud metadata'],
    ['http://10.0.0.5/x', '10/8'],
    ['http://172.16.0.1/x', '172.16/12'],
    ['http://172.31.255.255/x', '172.16/12 top'],
    ['http://192.168.1.1/x', '192.168/16'],
    ['http://100.64.0.1/x', 'CGNAT'],
    ['http://0.0.0.0/x', 'unspecified'],
    ['http://224.0.0.1/x', 'multicast'],
    ['http://255.255.255.255/x', 'broadcast'],
    ['http://[::1]/x', 'ipv6 loopback'],
    ['http://[::ffff:127.0.0.1]/x', 'ipv4-mapped ipv6'],
    ['http://[2001:4860:4860::8888]/x', 'any ipv6 literal'],
  ])('rejects %s (%s)', (u) => {
    expect(isPublicHttpUrl(u)).toBe(false);
  });

  it('does not reject public addresses next to private ranges', () => {
    expect(isPublicHttpUrl('http://172.32.0.1/x')).toBe(true);
    expect(isPublicHttpUrl('http://172.15.0.1/x')).toBe(true);
    expect(isPublicHttpUrl('http://100.128.0.1/x')).toBe(true);
  });
});

describe('ThreatIntelAddSchema url (S24)', () => {
  it('accepts a public https link', () => {
    expect(ThreatIntelAddSchema.safeParse({ ...base, url: 'https://example.com/a' }).success).toBe(
      true,
    );
  });

  it.each(['javascript:alert(1)', 'file:///etc/passwd', 'http://169.254.169.254/'])(
    'rejects %s',
    (url) => {
      expect(ThreatIntelAddSchema.safeParse({ ...base, url }).success).toBe(false);
    },
  );
});
