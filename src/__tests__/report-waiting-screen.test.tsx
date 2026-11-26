/**
 * @jest-environment jsdom
 *
 * Users are never stranded: they can leave the waiting screen, retry a failed
 * report, and see report progress on the dashboard.
 */

import { render, screen, act, fireEvent } from '@testing-library/react';
import ReportStatusPage from '@/app/(app)/report/[sessionId]/status/page';
import DashboardPage from '@/app/(app)/dashboard/page';
import { REPORT_STRINGS } from '@/config/report-strings';
import { DASHBOARD } from '@/config/strings';

jest.mock('next/navigation', () => {
  const router = { push: jest.fn() };
  const params = { sessionId: 'job-1' };
  return { useRouter: () => router, useParams: () => params };
});

const mockFetch = jest.fn();
const reply = (data: unknown) => ({ ok: true, json: async () => data });
const tick = (ms: number) =>
  act(async () => {
    await jest.advanceTimersByTimeAsync(ms);
  });

beforeEach(() => {
  jest.useFakeTimers();
  mockFetch.mockReset();
  global.fetch = mockFetch;
});
afterEach(() => jest.useRealTimers());

describe('waiting screen', () => {
  it('offers a way back to the dashboard and promises an email', async () => {
    mockFetch.mockResolvedValue(reply({ status: 'processing' }));
    render(<ReportStatusPage />);
    expect(screen.getByText(REPORT_STRINGS.GENERATING_HINT)).toHaveTextContent(/email/i);
    expect(screen.getByRole('link', { name: REPORT_STRINGS.GO_TO_DASHBOARD })).toHaveAttribute(
      'href',
      '/dashboard',
    );
  });

  it('retries a failed report by generating it again', async () => {
    mockFetch.mockResolvedValue(reply({ status: 'failed', session_id: 'sess-1' }));
    render(<ReportStatusPage />);
    await tick(3000);
    expect(screen.getByText(REPORT_STRINGS.GENERATION_FAILED)).toBeInTheDocument();

    mockFetch.mockResolvedValue(reply({ status: 'pending' }));
    await act(async () => {
      fireEvent.click(screen.getByRole('button', { name: REPORT_STRINGS.RETRY }));
    });

    expect(mockFetch).toHaveBeenLastCalledWith(
      '/api/report?action=generate',
      expect.objectContaining({ body: JSON.stringify({ session_id: 'sess-1' }) }),
    );
    expect(screen.getByText(REPORT_STRINGS.GENERATING)).toBeInTheDocument();
  });
});

describe('dashboard report state', () => {
  const session = (reportStatus: string) => ({
    sessions: [
      {
        id: 's1',
        status: 'completed',
        track: 'hni',
        paid: false,
        reportReady: reportStatus === 'completed',
        questionsAnswered: 5,
        createdAt: '2026-11-26T00:00:00Z',
        reportJobId: 'job-1',
        reportStatus,
      },
    ],
  });

  it('shows Generating and updates to Ready without a reload', async () => {
    mockFetch.mockResolvedValueOnce(reply(session('processing')));
    mockFetch.mockResolvedValue(reply(session('completed')));
    render(<DashboardPage />);
    await tick(0);
    expect(screen.getByText(DASHBOARD.REPORT_GENERATING)).toBeInTheDocument();

    await tick(10_000);
    expect(screen.getByText(DASHBOARD.REPORT_READY)).toBeInTheDocument();

    const calls = mockFetch.mock.calls.length;
    await tick(30_000);
    expect(mockFetch.mock.calls.length).toBe(calls); // stops once nothing is generating
  });

  it('shows Failed for a failed report', async () => {
    mockFetch.mockResolvedValue(reply(session('failed')));
    render(<DashboardPage />);
    await tick(0);
    expect(screen.getByText(DASHBOARD.REPORT_FAILED)).toBeInTheDocument();
  });
});
