/**
 * S1 — the root layout's inline service-worker script must carry the request
 * nonce, otherwise the nonce-based CSP blocks it. TDD: written BEFORE the change.
 */
import { renderToStaticMarkup } from 'react-dom/server';

const NONCE = 'bGF5b3V0LW5vbmNlLTEyMw==';

jest.mock('next/headers', () => ({
  headers: async () => new Headers({ 'x-nonce': NONCE }),
}));
jest.mock('../app/globals.css', () => ({}));
jest.mock('next/font/google', () => ({ Inter: () => ({ variable: 'font-inter' }) }));
jest.mock('@/components/SessionProvider', () => ({
  __esModule: true,
  default: ({ children }: { children: React.ReactNode }) => <>{children}</>,
}));

describe('RootLayout', () => {
  it('stamps every inline <script> with the request nonce', async () => {
    const { default: RootLayout } = await import('@/app/layout');
    const html = renderToStaticMarkup(await RootLayout({ children: <main /> }));

    const scripts = html.match(/<script\b[^>]*>/g) ?? [];
    expect(scripts.length).toBeGreaterThan(0);
    for (const tag of scripts) {
      expect(tag).toContain(`nonce="${NONCE}"`);
    }
  });
});
