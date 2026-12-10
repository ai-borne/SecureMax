import Link from 'next/link';
import {
  FOOTER,
  LANDING,
  SECTION_IDS,
  STORY_CTA,
  STORY_HERO,
  TRACK,
  TRUST_STACK,
} from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';
import { SelfCheckCta } from './SelfCheckCta';

export function HeroSection() {
  return (
    <section id={SECTION_IDS.HERO} className={S.hero}>
      <div className={S.heroInner}>
        <h1 className={S.h1}>{STORY_HERO.HEADLINE}</h1>

        <p className={S.heroSubline}>{STORY_HERO.SUBLINE}</p>

        <div className={S.ctaRow}>
          <SelfCheckCta tone="dark" />
          <a
            href={FOOTER.WHATSAPP_CONTACT}
            target="_blank"
            rel="noopener noreferrer"
            className={S.ctaSecondaryOnDark}
          >
            {STORY_CTA.TALK_TO_US}
          </a>
        </div>

        <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:gap-8">
          <p className={S.heroNote}>
            {TRUST_STACK.ESTIMATED_TIME} &middot; {LANDING.HERO_FREE_SUMMARY}
          </p>
          <Link href={`/auth/signin?track=${TRACK.ENTERPRISE}`} className={S.linkOnDark}>
            {STORY_CTA.ENTERPRISE}
          </Link>
        </div>
      </div>
    </section>
  );
}
