/**
 * @jest-environment jsdom
 *
 * A finished report must not be a dead end: the download screen links back to the
 * dashboard, and the app header stays visible when the page scrolls.
 */
import { render, screen } from '@testing-library/react';
import ReportDownloadPage from '@/app/(app)/report/[sessionId]/download/page';
import { AppHeader } from '@/components/AppHeader';
import { REPORT_STRINGS } from '@/config/strings';

jest.mock('next/navigation', () => {
  const params = { sessionId: 'job-1' };
  return { useRouter: () => ({ push: jest.fn() }), useParams: () => params };
});
jest.mock('next-auth/react', () => ({
  useSession: () => ({ data: null }),
  signOut: jest.fn(),
}));

const reply = (status: number, data: unknown) => ({
  ok: status < 400,
  status,
  json: async () => data,
});

describe('report download screen', () => {
  it.each([
    ['ready', 200, { status: 'completed', downloadable: true }, REPORT_STRINGS.REPORT_READY],
    ['payment required', 402, {}, REPORT_STRINGS.PAYMENT_REQUIRED],
    ['pending approval', 403, {}, REPORT_STRINGS.PENDING_APPROVAL],
    ['error', 500, { error: 'boom' }, 'boom'],
  ])('offers a way back to the dashboard when %s', async (_name, status, data, text) => {
    global.fetch = jest.fn().mockResolvedValue(reply(status, data));
    render(<ReportDownloadPage />);
    expect(await screen.findByText(text)).toBeInTheDocument();
    expect(screen.getByRole('link', { name: REPORT_STRINGS.GO_TO_DASHBOARD })).toHaveAttribute(
      'href',
      '/dashboard',
    );
  });
});

describe('app header', () => {
  it.each(['full', 'slim'] as const)('stays pinned to the top (%s variant)', (variant) => {
    render(<AppHeader variant={variant} />);
    expect(screen.getByRole('banner')).toHaveClass('sticky', 'top-0');
  });
});
