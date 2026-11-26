/**
 * @jest-environment jsdom
 *
 * Report generation can take many minutes. The status page keeps polling well
 * past that, and when it does stop it must not claim the report failed.
 */

import { render, screen, act, fireEvent } from '@testing-library/react';
import ReportStatusPage from '@/app/(app)/report/[sessionId]/status/page';
import { REPORT_STRINGS } from '@/config/report-strings';

jest.mock('next/navigation', () => {
  const router = { push: jest.fn() };
  const params = { sessionId: 'job-1' };
  return { useRouter: () => router, useParams: () => params };
});

const POLL_MS = 3000;
const MINUTE = 60_000;
const mockFetch = jest.fn();

async function advance(ms: number) {
  for (let elapsed = 0; elapsed < ms; elapsed += POLL_MS) {
    await act(async () => {
      await jest.advanceTimersByTimeAsync(POLL_MS);
    });
  }
}

beforeEach(() => {
  jest.useFakeTimers();
  mockFetch.mockReset();
  mockFetch.mockResolvedValue({ ok: true, json: async () => ({ status: 'processing' }) });
  global.fetch = mockFetch;
});

afterEach(() => jest.useRealTimers());

describe('report status polling', () => {
  it('is still waiting after 10 minutes', async () => {
    render(<ReportStatusPage />);
    await advance(10 * MINUTE);
    expect(screen.getByText(REPORT_STRINGS.GENERATING)).toBeInTheDocument();
    expect(mockFetch).toHaveBeenCalledTimes((10 * MINUTE) / POLL_MS);
  });

  it('says "still working", not failed, once it stops, and can check again', async () => {
    render(<ReportStatusPage />);
    await advance(21 * MINUTE);
    expect(screen.getByText(REPORT_STRINGS.STILL_WORKING)).toBeInTheDocument();
    const callsWhenStopped = mockFetch.mock.calls.length;

    fireEvent.click(screen.getByRole('button', { name: REPORT_STRINGS.CHECK_AGAIN }));
    await advance(POLL_MS);
    expect(mockFetch.mock.calls.length).toBe(callsWhenStopped + 1);
    expect(screen.getByText(REPORT_STRINGS.GENERATING)).toBeInTheDocument();
  });
});
