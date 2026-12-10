import Link from 'next/link';
import { FOOTER, LANDING, STORY_CTA, STORY_HERO, TRACK, TRUST_STACK } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';
import { SelfCheckCta } from './SelfCheckCta';

export function HeroSection() {
  return (
    <section className={S.hero}>
      <div className="mx-auto max-w-4xl text-center space-y-8">
        <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold tracking-tight leading-tight">
          {STORY_HERO.HEADLINE}
        </h1>

        <p className={S.heroSubline}>{STORY_HERO.SUBLINE}</p>

        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <SelfCheckCta />
          <a
            href={FOOTER.WHATSAPP_CONTACT}
            target="_blank"
            rel="noopener noreferrer"
            className={S.ctaSecondary}
          >
            {STORY_CTA.TALK_TO_US}
          </a>
        </div>

        <p className={S.heroNote}>
          {TRUST_STACK.ESTIMATED_TIME} &middot; {LANDING.HERO_FREE_SUMMARY}
        </p>

        <Link href={`/auth/signin?track=${TRACK.ENTERPRISE}`} className={S.heroLink}>
          {STORY_CTA.ENTERPRISE}
        </Link>
      </div>
    </section>
  );
}
