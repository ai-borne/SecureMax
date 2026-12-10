/**
 * @jest-environment jsdom
 *
 * StickySelfCheckBar (N22): the mobile bar appears only once the hero has
 * scrolled away, and hides again over the closing section. Intent: while
 * hidden it must be neither announced nor focusable; when shown it offers the
 * HNI self-check and a safe WhatsApp link.
 */
import { act, render, screen } from '@testing-library/react';
import { StickySelfCheckBar } from '../StickySelfCheckBar';
import { FOOTER, SECTION_IDS, STICKY_BAR, STORY_CTA, TRACK } from '@/config/strings';

type Callback = (entries: Array<{ target: Element; isIntersecting: boolean }>) => void;
let fire: Callback = () => undefined;

beforeEach(() => {
  document.body.innerHTML = `<section id="${SECTION_IDS.HERO}"></section><section id="${SECTION_IDS.CLOSING}"></section>`;
  (window as unknown as { IntersectionObserver: unknown }).IntersectionObserver = class {
    constructor(cb: Callback) {
      fire = cb;
    }
    observe() {}
    disconnect() {}
  };
});

const hero = () => document.getElementById(SECTION_IDS.HERO)!;
const closing = () => document.getElementById(SECTION_IDS.CLOSING)!;
const bar = () => screen.getByTestId('sticky-self-check');

describe('StickySelfCheckBar', () => {
  it('starts hidden, inert and out of the accessibility tree', () => {
    render(<StickySelfCheckBar />);
    expect(bar()).toHaveAttribute('aria-hidden', 'true');
    expect(bar()).toHaveAttribute('inert');
    expect(screen.queryByRole('link', { name: STORY_CTA.SELF_CHECK })).toBeNull();
  });

  it('shows once the hero leaves the viewport', () => {
    render(<StickySelfCheckBar />);
    act(() => fire([{ target: hero(), isIntersecting: false }]));
    expect(bar()).toHaveAttribute('aria-hidden', 'false');
    expect(bar()).not.toHaveAttribute('inert');
    const cta = screen.getByRole('link', { name: STORY_CTA.SELF_CHECK });
    expect(cta).toHaveAttribute('href', `/auth/signin?track=${TRACK.HNI}`);
  });

  it('hides again while the closing section is in view', () => {
    render(<StickySelfCheckBar />);
    act(() => fire([{ target: hero(), isIntersecting: false }]));
    act(() => fire([{ target: closing(), isIntersecting: true }]));
    expect(bar()).toHaveAttribute('aria-hidden', 'true');
    expect(bar()).toHaveAttribute('inert');
  });

  it('hides when scrolling back up to the hero', () => {
    render(<StickySelfCheckBar />);
    act(() => fire([{ target: hero(), isIntersecting: false }]));
    act(() => fire([{ target: hero(), isIntersecting: true }]));
    expect(bar()).toHaveAttribute('aria-hidden', 'true');
  });

  it('its WhatsApp shortcut opens the business number safely in a new tab', () => {
    render(<StickySelfCheckBar />);
    act(() => fire([{ target: hero(), isIntersecting: false }]));
    const wa = screen.getByRole('link', { name: STICKY_BAR.WHATSAPP });
    expect(wa).toHaveAttribute('href', FOOTER.WHATSAPP_CONTACT);
    expect(wa).toHaveAttribute('target', '_blank');
    expect(wa).toHaveAttribute('rel', 'noopener noreferrer');
  });
});
