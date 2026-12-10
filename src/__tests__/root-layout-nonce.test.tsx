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
jest.mock('next/font/google', () => ({
  Inter: () => ({ variable: 'font-inter' }),
  Newsreader: () => ({ variable: 'font-newsreader' }),
}));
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

describe('RootLayout hydration', () => {
  it('silences the false mismatch browsers cause by hiding the nonce attribute', async () => {
    const { default: RootLayout } = await import('@/app/layout');
    const tree = await RootLayout({ children: <main /> });

    const find = (node: unknown): { props: Record<string, unknown> }[] => {
      if (Array.isArray(node)) return node.flatMap(find);
      const el = node as { type?: unknown; props?: Record<string, unknown> } | null;
      if (!el?.props) return [];
      const own = el.type === 'script' ? [{ props: el.props }] : [];
      return [...own, ...find(el.props.children)];
    };

    const scripts = find(tree);
    expect(scripts.length).toBeGreaterThan(0);
    for (const { props } of scripts) expect(props.suppressHydrationWarning).toBe(true);
  });
});
