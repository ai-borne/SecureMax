/**
 * @jest-environment jsdom
 *
 * Landing page completeness.
 * Intent: a cold visitor sees the ladder with the price derived from the
 * payment config, the sample summary, the engagements, the FAQ, and a footer
 * exposing LinkedIn, WhatsApp, and the physical address.
 */

import { render, screen } from '@testing-library/react';
import LandingPage from '@/app/page';
import { PRICING, FAQ, FOOTER, SAMPLE_REPORT, ENGAGEMENTS, PAYMENT } from '@/config/strings';

describe('Landing page sections', () => {
  beforeEach(() => {
    render(<LandingPage />);
  });

  it('shows the report price derived from PAYMENT config, with the one-time note', () => {
    const expectedPrice = `₹${(PAYMENT.AMOUNT_PAISE / 100).toLocaleString('en-IN')}`;
    expect(PRICING.HNI_PRICE).toBe(expectedPrice);
    expect(screen.getByText(PRICING.HNI_PRICE)).toBeInTheDocument();
    expect(screen.getByText(PRICING.ONE_TIME_NOTE)).toBeInTheDocument();
  });

  it('shows the watermarked sample summary', () => {
    expect(screen.getByText(SAMPLE_REPORT.WATERMARK)).toBeInTheDocument();
  });

  it('renders the real engagements in RAIVAN’s voice, with the confidentiality note', () => {
    expect(screen.getByText(ENGAGEMENTS.TITLE)).toBeInTheDocument();
    expect(ENGAGEMENTS.ITEMS).toHaveLength(3);
    for (const e of ENGAGEMENTS.ITEMS) {
      expect(screen.getByText(e.client)).toBeInTheDocument();
      expect(screen.getByText(e.summary)).toBeInTheDocument();
    }
    expect(screen.getByText(ENGAGEMENTS.NOTE)).toBeInTheDocument();
  });

  it('shows no invented client quotes (L6, decision 2026-12-10)', () => {
    for (const e of ENGAGEMENTS.ITEMS) {
      expect(e).not.toHaveProperty('quote');
      expect(e).not.toHaveProperty('author');
    }
    expect(document.querySelector('blockquote')).toBeNull();
    expect(screen.queryByText(/paid for itself/i)).toBeNull();
  });

  it('renders every FAQ question', () => {
    expect(screen.getByText(FAQ.TITLE)).toBeInTheDocument();
    for (const item of FAQ.ITEMS) {
      expect(screen.getByText(item.q)).toBeInTheDocument();
    }
  });

  it('FAQ privacy answer does not contradict the city/country collected at onboarding', () => {
    const privacyItem = FAQ.ITEMS.find((item) => item.q.includes('Is my data safe'));
    expect(privacyItem).toBeDefined();
    expect(privacyItem!.a.toLowerCase()).not.toContain(
      'we never collect your property address or location',
    );
  });

  it('footer exposes LinkedIn, WhatsApp, and the physical address', () => {
    const linkedin = screen.getByRole('link', { name: FOOTER.LINKEDIN_LABEL });
    expect(linkedin).toHaveAttribute('href', FOOTER.LINKEDIN_URL);

    const whatsapp = screen.getByRole('link', { name: FOOTER.WHATSAPP_LABEL });
    expect(whatsapp).toHaveAttribute('href', FOOTER.WHATSAPP_CONTACT);

    expect(screen.getByText(FOOTER.ADDRESS)).toBeInTheDocument();
  });

  it('footer WhatsApp link targets the real business number, not a placeholder', () => {
    // Pinned to the actual number so a regression to a placeholder fails loud
    expect(FOOTER.WHATSAPP_CONTACT).toBe('https://wa.me/918936995010');
    expect(FOOTER.WHATSAPP_CONTACT).not.toContain('919999999999');
  });
});
