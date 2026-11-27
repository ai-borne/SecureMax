import type { NextConfig } from 'next';
import { SECURITY_HEADERS } from './src/config/security';

const nextConfig: NextConfig = {
  poweredByHeader: false,
  turbopack: {
    root: __dirname,
  },
  async headers() {
    // Static security headers for every response. The Content-Security-Policy is
    // NOT set here: it carries a per-request nonce, so src/proxy.ts sets it.
    return [
      {
        source: '/(.*)',
        headers: Object.entries(SECURITY_HEADERS).map(([key, value]) => ({ key, value })),
      },
    ];
  },
};

export default nextConfig;
