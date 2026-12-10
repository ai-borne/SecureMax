import type { Metadata } from 'next';
import { Inter, Newsreader } from 'next/font/google';
import './globals.css';
import { APP } from '@/config/strings';
import SessionProvider from '@/components/SessionProvider';
import { headers } from 'next/headers';
import { NONCE_HEADER } from '@/lib/security/csp';

const inter = Inter({
  variable: '--font-inter',
  subsets: ['latin'],
});

// Serif italic for the homepage questions (RAIVAN brief, N22). Not preloaded:
// only pages that use `font-serif` (the homepage) download it.
const newsreader = Newsreader({
  variable: '--font-newsreader',
  subsets: ['latin'],
  style: 'italic',
  weight: '400',
  preload: false,
});

export const metadata: Metadata = {
  title: APP.NAME,
  description: APP.DESCRIPTION,
  robots: { index: true, follow: true },
  manifest: '/manifest.json',
  appleWebApp: {
    capable: true,
    statusBarStyle: 'default',
    title: APP.NAME,
  },
  openGraph: {
    title: APP.NAME,
    description: APP.DESCRIPTION,
    type: 'website',
    url: APP.URL,
  },
};

export default async function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  // Set by src/proxy.ts. Reading headers() also makes every page render per
  // request, which the nonce-based CSP requires.
  const nonce = (await headers()).get(NONCE_HEADER) ?? undefined;
  return (
    <html lang="en" className={`${inter.variable} ${newsreader.variable} h-full antialiased`}>
      <head>
        <meta name="theme-color" content="#047857" media="(prefers-color-scheme: light)" />
        <meta name="theme-color" content="#0f172a" media="(prefers-color-scheme: dark)" />
        <meta name="mobile-web-app-capable" content="yes" />
        <meta name="apple-mobile-web-app-capable" content="yes" />
        <meta name="apple-mobile-web-app-status-bar-style" content="default" />
        <link rel="apple-touch-icon" href="/icons/icon-192.png" />
        <link rel="icon" type="image/png" sizes="192x192" href="/icons/icon-192.png" />
        <link rel="icon" type="image/png" sizes="512x512" href="/icons/icon-512.png" />
      </head>
      <body className="min-h-full flex flex-col font-sans bg-white text-slate-900 dark:bg-slate-900 dark:text-slate-100">
        <SessionProvider>{children}</SessionProvider>
        <script
          nonce={nonce}
          // Browsers blank the nonce attribute once parsed, which React reports as a mismatch.
          suppressHydrationWarning
          dangerouslySetInnerHTML={{
            __html:
              process.env.NODE_ENV === 'production'
                ? `if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js')}`
                : `if('serviceWorker' in navigator){navigator.serviceWorker.getRegistrations().then(function(r){r.forEach(function(s){s.unregister()})})}`,
          }}
        />
      </body>
    </html>
  );
}
