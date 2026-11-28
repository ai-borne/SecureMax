/**
 * A signed-out user opening a deep link must come back to the whole link:
 * dropping ?session=… lands them on the track picker, which starts a new audit.
 */
jest.mock('next-auth', () => ({
  __esModule: true,
  default: () => ({ auth: (handler: unknown) => handler }),
}));
jest.mock('@/lib/auth/config', () => ({ authConfig: {} }));
jest.mock('@/lib/rate-limit', () => ({ checkRateLimit: jest.fn() }));

async function signInTarget(path: string): Promise<URL> {
  const proxy = (await import('@/proxy')).default as unknown as (r: unknown) => Promise<Response>;
  const url = new URL(path, 'https://example.test');
  const res = await proxy({
    nextUrl: url,
    url: url.toString(),
    headers: new Headers(),
    auth: null,
  });
  return new URL(res.headers.get('location')!);
}

describe('sign-in redirect', () => {
  it('keeps the query string of the page being opened', async () => {
    const target = await signInTarget('/questionnaire?session=abc-123&track=hni');
    expect(target.pathname).toBe('/auth/signin');
    expect(target.searchParams.get('callbackUrl')).toBe('/questionnaire?session=abc-123&track=hni');
    // The query stays inside callbackUrl; it must not leak into sign-in's own params.
    expect(target.searchParams.get('track')).toBeNull();
  });

  it('stays a bare path when there is no query', async () => {
    const target = await signInTarget('/dashboard');
    expect(target.searchParams.get('callbackUrl')).toBe('/dashboard');
  });
});
