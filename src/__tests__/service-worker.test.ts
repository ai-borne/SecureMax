/**
 * The service worker must leave third-party requests alone. Its own fetch() is
 * bound by connect-src, so intercepting the Razorpay script failed and answered
 * it with offline.html: the payment gateway never loaded.
 */

import fs from 'fs';
import path from 'path';
import vm from 'vm';

const SOURCE = fs.readFileSync(path.join(process.cwd(), 'public', 'sw.js'), 'utf-8');
const ORIGIN = 'https://raivanglobal.com';
const OFFLINE = { offline: true };

type FetchListener = (event: unknown) => void;

function loadWorker() {
  const listeners: Record<string, FetchListener> = {};
  const fetchMock = jest.fn().mockRejectedValue(new Error('network or CSP failure'));
  const caches = {
    match: jest.fn(async (key: unknown) => (key === '/offline.html' ? OFFLINE : undefined)),
    open: jest.fn(),
    keys: jest.fn(),
  };
  const self = {
    location: { origin: ORIGIN },
    addEventListener: (type: string, fn: FetchListener) => {
      listeners[type] = fn;
    },
  };
  vm.runInNewContext(SOURCE, { self, caches, fetch: fetchMock, URL, Promise });

  return (url: string, mode = 'no-cors') => {
    const respondWith = jest.fn();
    listeners.fetch({ request: { url, mode, method: 'GET' }, respondWith });
    return respondWith;
  };
}

describe('service worker fetch handling', () => {
  it.each([
    'https://checkout.razorpay.com/v1/checkout.js',
    'https://challenges.cloudflare.com/turnstile/v0/api.js',
  ])('does not intercept %s', (url) => {
    expect(loadWorker()(url)).not.toHaveBeenCalled();
  });

  it('never answers a failed script request with the offline page', async () => {
    const respondWith = loadWorker()(`${ORIGIN}/some-script.js`);
    await expect(respondWith.mock.calls[0][0]).rejects.toThrow('network or CSP failure');
  });

  it('still shows the offline page when a page navigation fails', async () => {
    const respondWith = loadWorker()(`${ORIGIN}/`, 'navigate');
    await expect(respondWith.mock.calls[0][0]).resolves.toBe(OFFLINE);
  });
});
