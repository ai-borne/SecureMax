/**
 * @jest-environment jsdom
 *
 * Landing story (decision 2026-12-10): the homepage follows the RAIVAN client
 * brief — hero, the security gap, threat scenarios, why RAIVAN, the ladder —
 * BEFORE pricing, and every story section funnels to the HNI self-check.
 * Intent: reordering sections, breaking a CTA target, or linking the private
 * trainee curriculum from the public site must turn these red.
 */

import { render, screen, within } from '@testing-library/react';
import LandingPage from '@/app/page';
import {
  FOOTER,
  GAP,
  LANDING,
  PRICING,
  SCENARIOS,
  STORY_CTA,
  STORY_HERO,
  TRACK,
  WHY_RAIVAN,
} from '@/config/strings';

const SELF_CHECK_HREF = `/auth/signin?track=${TRACK.HNI}`;

const sectionOf = (text: string): HTMLElement => {
  const el = screen.getByText(text).closest('section');
  if (!el) throw new Error(`"${text}" is not inside a <section>`);
  return el;
};

const isBefore = (a: HTMLElement, b: HTMLElement) =>
  Boolean(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING);

describe('Landing story', () => {
  beforeEach(() => {
    render(<LandingPage />);
  });

  it('tells the story in brief order, with pricing only after the ladder', () => {
    const order = [
      sectionOf(STORY_HERO.HEADLINE),
      sectionOf(GAP.TITLE),
      sectionOf(SCENARIOS.GROUPS[0].title),
      sectionOf(WHY_RAIVAN.TITLE),
      sectionOf(LANDING.HOW_IT_WORKS_TITLE),
      sectionOf(PRICING.TITLE),
    ];
    for (let i = 0; i < order.length - 1; i++) {
      expect(isBefore(order[i], order[i + 1])).toBe(true);
    }
  });

  it('renders the three gap tiers and the verification question', () => {
    for (const tier of GAP.TIERS) {
      expect(screen.getByText(tier.title)).toBeInTheDocument();
    }
    expect(screen.getByText(GAP.QUESTION)).toBeInTheDocument();
  });

  it('renders all 3 scenario groups with all 12 scenarios and their questions', () => {
    const items: ReadonlyArray<{ title: string; question: string }> = SCENARIOS.GROUPS.flatMap(
      (g): ReadonlyArray<{ title: string; question: string }> => g.items,
    );
    expect(items).toHaveLength(12);
    for (const group of SCENARIOS.GROUPS) {
      expect(screen.getByRole('heading', { name: group.title })).toBeInTheDocument();
    }
    for (const item of items) {
      expect(screen.getByText(item.title)).toBeInTheDocument();
      expect(screen.getByText(item.question)).toBeInTheDocument();
    }
  });

  it('every self-check button goes to sign-in on the HNI track', () => {
    const buttons = screen.getAllByRole('link', { name: STORY_CTA.SELF_CHECK });
    expect(buttons.length).toBeGreaterThanOrEqual(4);
    for (const b of buttons) {
      expect(b).toHaveAttribute('href', SELF_CHECK_HREF);
    }
  });

  it('hero, scenarios, why RAIVAN and the ladder each offer the self-check', () => {
    const sections = [
      sectionOf(STORY_HERO.HEADLINE),
      sectionOf(SCENARIOS.GROUPS[0].title),
      sectionOf(WHY_RAIVAN.TITLE),
      sectionOf(LANDING.HOW_IT_WORKS_TITLE),
    ];
    for (const s of sections) {
      const link = within(s).getAllByRole('link', { name: STORY_CTA.SELF_CHECK })[0];
      expect(link).toHaveAttribute('href', SELF_CHECK_HREF);
    }
  });

  it('hero "Talk to us" opens the business WhatsApp safely in a new tab', () => {
    const hero = sectionOf(STORY_HERO.HEADLINE);
    const talk = within(hero).getByRole('link', { name: STORY_CTA.TALK_TO_US });
    expect(talk).toHaveAttribute('href', FOOTER.WHATSAPP_CONTACT);
    expect(talk).toHaveAttribute('target', '_blank');
    expect(talk).toHaveAttribute('rel', 'noopener noreferrer');
  });

  it('hero keeps an enterprise entry on the enterprise track', () => {
    const hero = sectionOf(STORY_HERO.HEADLINE);
    const ent = within(hero).getByRole('link', { name: STORY_CTA.ENTERPRISE });
    expect(ent).toHaveAttribute('href', `/auth/signin?track=${TRACK.ENTERPRISE}`);
  });

  it('why RAIVAN shows independence, the methodology figure and the training line', () => {
    for (const line of WHY_RAIVAN.INDEPENDENCE) {
      expect(screen.getByText(line)).toBeInTheDocument();
    }
    expect(screen.getByText(WHY_RAIVAN.METHOD_STAT)).toBeInTheDocument();
    expect(screen.getByText(WHY_RAIVAN.TRAINING)).toBeInTheDocument();
  });

  it('never links the private trainee curriculum from the public homepage', () => {
    for (const link of screen.getAllByRole('link')) {
      const href = link.getAttribute('href') ?? '';
      expect(href).not.toContain('classroom.google.com');
      expect(href.toLowerCase()).not.toContain('curriculum');
    }
  });
});
