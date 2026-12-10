/**
 * @jest-environment jsdom
 *
 * SampleReportPreview — the sample summary thumbnail in ladder step 2 (N22).
 * Guards the hydration regression: FreeSummaryView is a client component with
 * hooks, so any wrapper rendering it must itself be 'use client'.
 */
import fs from 'fs';
import path from 'path';
import { render, screen } from '@testing-library/react';
import { SampleReportPreview } from '../SampleReportPreview';
import { SAMPLE_REPORT } from '@/config/strings';

jest.mock('@/components/report/FreeSummaryView', () => ({
  FreeSummaryView: ({ urgencyScore }: { urgencyScore: number }) => (
    <div data-testid="free-summary-view">Mocked FreeSummaryView - Score: {urgencyScore}</div>
  ),
}));

describe('SampleReportPreview', () => {
  it('renders without throwing a hydration error', () => {
    expect(() => render(<SampleReportPreview />)).not.toThrow();
  });

  it('renders the illustrative demo data, never a live report', () => {
    render(<SampleReportPreview />);
    expect(screen.getByTestId('free-summary-view')).toHaveTextContent(
      `Score: ${SAMPLE_REPORT.DEMO_URGENCY_SCORE}`,
    );
  });

  it('is watermarked as a sample', () => {
    render(<SampleReportPreview />);
    expect(screen.getByText(SAMPLE_REPORT.WATERMARK)).toBeInTheDocument();
  });

  it('is decorative: hidden from assistive tech and holds no links', () => {
    const { container } = render(<SampleReportPreview />);
    expect(container.firstElementChild).toHaveAttribute('aria-hidden', 'true');
    expect(container.querySelector('a')).toBeNull();
  });

  it('declares the use client directive', () => {
    const src = fs.readFileSync(
      path.join(process.cwd(), 'src', 'components', 'landing', 'SampleReportPreview.tsx'),
      'utf-8',
    );
    expect(src.trimStart().startsWith("'use client'")).toBe(true);
  });
});
