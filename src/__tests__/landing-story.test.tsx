/**
 * @jest-environment jsdom
 *
 * Landing story (decisions 2026-12-10, N21 + N22): the homepage follows the
 * RAIVAN client brief — hero, the security gap, threat scenarios, why RAIVAN,
 * the ladder (price only after the free steps), engagements, FAQ, closing —
 * and funnels to the HNI self-check from a fixed set of places.
 * Intent: reordering sections, moving the price ahead of the free steps,
 * breaking a CTA target, or linking the private trainee curriculum from the
 * public site must turn these red.
 */

import { render, screen, within } from '@testing-library/react';
import LandingPage from '@/app/page';
import {
  CLOSING,
  ENGAGEMENTS,
  FAQ,
  FOOTER,
  GAP,
  LADDER,
  LANDING_NAV,
  PRICING,
  SCENARIOS,
  STORY_CTA,
  STORY_HERO,
  TRACK,
  WHY_RAIVAN,
} from '@/config/strings';

const SELF_CHECK_HREF = `/auth/signin?track=${TRACK.HNI}`;
const ENTERPRISE_HREF = `/auth/signin?track=${TRACK.ENTERPRISE}`;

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

  it('tells the story in brief order: hero → gap → scenarios → why → ladder → engagements → FAQ → closing', () => {
    const order = [
      sectionOf(STORY_HERO.HEADLINE),
      sectionOf(GAP.TITLE),
      sectionOf(SCENARIOS.GROUPS[0].title),
      sectionOf(WHY_RAIVAN.TITLE),
      sectionOf(LADDER.ONLINE_TITLE),
      sectionOf(ENGAGEMENTS.TITLE),
      sectionOf(FAQ.TITLE),
      sectionOf(CLOSING.TITLE),
    ];
    expect(new Set(order).size).toBe(order.length);
    for (let i = 0; i < order.length - 1; i++) {
      expect(isBefore(order[i], order[i + 1])).toBe(true);
    }
  });

  it('shows the report price only inside the ladder, after both free steps', () => {
    const ladder = sectionOf(LADDER.ONLINE_TITLE);
    const prices = screen.getAllByText(PRICING.HNI_PRICE);
    expect(prices).toHaveLength(1);
    expect(ladder).toContainElement(prices[0]);

    const steps = within(ladder).getAllByRole('listitem');
    const priceStep = steps.findIndex((li) => li.contains(prices[0]));
    expect(priceStep).toBe(LADDER.ONLINE_STEPS.length - 1);
    for (const step of steps.slice(0, priceStep)) {
      expect(within(step).getByText('Free')).toBeInTheDocument();
    }
  });

  it('the ladder then offers the brief’s three engagement models', () => {
    const ladder = sectionOf(LADDER.ONLINE_TITLE);
    expect(LADDER.MODELS).toHaveLength(3);
    for (const m of LADDER.MODELS) {
      expect(within(ladder).getByText(m.title)).toBeInTheDocument();
      expect(within(ladder).getByText(m.text)).toBeInTheDocument();
    }
    const ent = within(ladder).getByRole('link', { name: LADDER.ENTERPRISE });
    expect(ent).toHaveAttribute('href', ENTERPRISE_HREF);
  });

  it('renders the three gap tiers and the verification question', () => {
    for (const tier of GAP.TIERS) {
      expect(screen.getByText(tier.title)).toBeInTheDocument();
    }
    expect(screen.getByText(GAP.QUESTION)).toBeInTheDocument();
  });

  it('each scenario group is a labelled swipe region holding exactly its 4 scenarios', () => {
    const all = SCENARIOS.GROUPS.flatMap(
      (g): ReadonlyArray<{ title: string; question: string }> => g.items,
    );
    expect(all).toHaveLength(12);
    for (const group of SCENARIOS.GROUPS) {
      const region = screen.getByRole('region', { name: group.title });
      expect(within(region).getAllByRole('article')).toHaveLength(4);
      for (const item of group.items) {
        expect(within(region).getByText(item.title)).toBeInTheDocument();
        expect(within(region).getByText(item.question)).toBeInTheDocument();
      }
    }
  });

  it('self-check buttons sit in the hero, after the scenarios, in the ladder and in the closing — all on the HNI track', () => {
    const buttons = screen.getAllByRole('link', { name: STORY_CTA.SELF_CHECK });
    expect(buttons).toHaveLength(4);
    for (const b of buttons) {
      expect(b).toHaveAttribute('href', SELF_CHECK_HREF);
    }
    const hosts = [
      sectionOf(STORY_HERO.HEADLINE),
      sectionOf(SCENARIOS.GROUPS[0].title),
      sectionOf(LADDER.ONLINE_TITLE),
      sectionOf(CLOSING.TITLE),
    ];
    hosts.forEach((host, i) => expect(host).toContainElement(buttons[i]));
  });

  it('why RAIVAN carries no self-check button (the sticky bar covers it)', () => {
    const why = sectionOf(WHY_RAIVAN.TITLE);
    expect(within(why).queryByRole('link', { name: STORY_CTA.SELF_CHECK })).toBeNull();
  });

  it('"Talk to us" opens the business WhatsApp safely in a new tab (hero and closing)', () => {
    for (const host of [sectionOf(STORY_HERO.HEADLINE), sectionOf(CLOSING.TITLE)]) {
      const talk = within(host).getByRole('link', { name: STORY_CTA.TALK_TO_US });
      expect(talk).toHaveAttribute('href', FOOTER.WHATSAPP_CONTACT);
      expect(talk).toHaveAttribute('target', '_blank');
      expect(talk).toHaveAttribute('rel', 'noopener noreferrer');
    }
  });

  it('hero keeps an enterprise entry on the enterprise track', () => {
    const hero = sectionOf(STORY_HERO.HEADLINE);
    const ent = within(hero).getByRole('link', { name: STORY_CTA.ENTERPRISE });
    expect(ent).toHaveAttribute('href', ENTERPRISE_HREF);
  });

  it('why RAIVAN shows independence, the methodology figure and the training line', () => {
    for (const line of WHY_RAIVAN.INDEPENDENCE) {
      expect(screen.getByText(line)).toBeInTheDocument();
    }
    expect(screen.getByText(WHY_RAIVAN.METHOD_STAT)).toBeInTheDocument();
    expect(screen.getByText(WHY_RAIVAN.TRAINING)).toBeInTheDocument();
  });

  it('the closing panel carries the brief’s three commitments and sign-off', () => {
    const closing = sectionOf(CLOSING.TITLE);
    for (const p of CLOSING.POINTS) {
      expect(within(closing).getByText(p.title)).toBeInTheDocument();
    }
    expect(within(closing).getByText(CLOSING.SIGN_OFF)).toBeInTheDocument();
  });

  it('every header jump link lands on a section of the page', () => {
    for (const item of LANDING_NAV.ITEMS) {
      const link = screen.getByRole('link', { name: item.label });
      expect(link).toHaveAttribute('href', `#${item.id}`);
      expect(document.getElementById(item.id)).not.toBeNull();
    }
  });

  it('never links the private trainee curriculum from the public homepage', () => {
    for (const link of screen.getAllByRole('link', { hidden: true })) {
      const href = link.getAttribute('href') ?? '';
      expect(href).not.toContain('classroom.google.com');
      expect(href.toLowerCase()).not.toContain('curriculum');
    }
  });
});
