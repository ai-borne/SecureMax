/**
 * S24: a stored article link must be a public http(s) URL.
 *
 * Mirrors the scraper's `article_link_allowed` (ai-service/scraper/url_guard.py)
 * without DNS: the link is only shown, never fetched, and Zod refinements are
 * synchronous. WHATWG URL parsing already rewrites decimal/hex/octal/short IPv4
 * forms to dotted decimal, so they hit the same range check.
 */

const ALLOWED_PORTS = new Set(['', '80', '443']);
const BLOCKED_SUFFIXES = ['.localhost', '.local', '.internal'];

/** [network, prefix length] for IPv4 ranges that are not public. */
const NON_PUBLIC_V4: ReadonlyArray<readonly [string, number]> = [
  ['0.0.0.0', 8],
  ['10.0.0.0', 8],
  ['100.64.0.0', 10],
  ['127.0.0.0', 8],
  ['169.254.0.0', 16],
  ['172.16.0.0', 12],
  ['192.0.0.0', 24],
  ['192.0.2.0', 24],
  ['192.168.0.0', 16],
  ['198.18.0.0', 15],
  ['198.51.100.0', 24],
  ['203.0.113.0', 24],
  ['224.0.0.0', 4],
  ['240.0.0.0', 4],
];

function v4ToInt(ip: string): number {
  return ip.split('.').reduce((acc, part) => acc * 256 + Number(part), 0);
}

function inRange(ip: number, [network, bits]: readonly [string, number]): boolean {
  const size = 2 ** (32 - bits);
  const start = v4ToInt(network);
  return ip >= start && ip < start + size;
}

export function isPublicHttpUrl(value: string): boolean {
  let url: URL;
  try {
    url = new URL(value);
  } catch {
    return false;
  }
  if (url.protocol !== 'http:' && url.protocol !== 'https:') return false;
  if (url.username || url.password) return false;
  if (!ALLOWED_PORTS.has(url.port)) return false;

  const host = url.hostname.toLowerCase().replace(/\.$/, '');
  if (host.startsWith('[')) return false; // IPv6 literal: never a real article host
  if (/^\d+\.\d+\.\d+\.\d+$/.test(host)) {
    const ip = v4ToInt(host);
    return !NON_PUBLIC_V4.some((range) => inRange(ip, range));
  }
  if (!host.includes('.')) return false; // localhost, single-label names
  return !BLOCKED_SUFFIXES.some((s) => host.endsWith(s));
}
