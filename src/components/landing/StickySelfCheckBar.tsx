'use client';

/**
 * Mobile-only bottom bar: the self-check button + a WhatsApp shortcut. It shows
 * once the hero has scrolled away and hides again over the closing section
 * (which has its own buttons and the footer). While hidden it is inert and
 * aria-hidden, so it is never focusable or announced.
 */
import { useEffect, useState } from 'react';
import Link from 'next/link';
import { ChatBubbleLeftRightIcon } from '@heroicons/react/24/outline';
import { FOOTER, SECTION_IDS, STICKY_BAR, STORY_CTA, TRACK } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';
import { cx } from '@/lib/utils';

export function StickySelfCheckBar() {
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const hero = document.getElementById(SECTION_IDS.HERO);
    const closing = document.getElementById(SECTION_IDS.CLOSING);
    if (!hero || !closing || typeof IntersectionObserver === 'undefined') return;

    const inView = { hero: true, closing: false };
    const observer = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.target === hero) inView.hero = entry.isIntersecting;
        if (entry.target === closing) inView.closing = entry.isIntersecting;
      }
      setVisible(!inView.hero && !inView.closing);
    });
    observer.observe(hero);
    observer.observe(closing);
    return () => observer.disconnect();
  }, []);

  return (
    <div
      role="region"
      aria-label={STICKY_BAR.LABEL}
      aria-hidden={!visible}
      inert={!visible}
      data-testid="sticky-self-check"
      className={cx(S.stickyBar, visible ? S.stickyShown : S.stickyHidden)}
    >
      <Link href={`/auth/signin?track=${TRACK.HNI}`} className={S.stickyCta}>
        {STORY_CTA.SELF_CHECK}
      </Link>
      <a
        href={FOOTER.WHATSAPP_CONTACT}
        target="_blank"
        rel="noopener noreferrer"
        aria-label={STICKY_BAR.WHATSAPP}
        className={S.stickyIconButton}
      >
        <ChatBubbleLeftRightIcon className="h-5 w-5" aria-hidden="true" />
      </a>
    </div>
  );
}
