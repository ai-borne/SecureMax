import { NextResponse } from 'next/server';
import { buildContentSecurityPolicy } from '@/config';

const NONCE_BYTES = 16;
export const NONCE_HEADER = 'x-nonce';
const CSP_HEADER = 'Content-Security-Policy';

/** 128-bit, cryptographically random, base64. Fresh for every request. */
export function generateNonce(): string {
  const bytes = crypto.getRandomValues(new Uint8Array(NONCE_BYTES));
  return btoa(String.fromCharCode(...bytes));
}

/**
 * `NextResponse.next()` with a fresh nonce-based CSP. The CSP and nonce are also
 * forwarded on the request, so Next.js stamps its own scripts with the nonce and
 * server components can read it from the `x-nonce` header.
 */
export function nextWithCsp(requestHeaders: Headers): NextResponse {
  const csp = buildContentSecurityPolicy(process.env.NODE_ENV === 'production', generateNonce());
  const forwarded = new Headers(requestHeaders);
  forwarded.set(NONCE_HEADER, csp.match(/'nonce-([^']+)'/)![1]);
  forwarded.set(CSP_HEADER, csp);

  const response = NextResponse.next({ request: { headers: forwarded } });
  response.headers.set(CSP_HEADER, csp);
  return response;
}
