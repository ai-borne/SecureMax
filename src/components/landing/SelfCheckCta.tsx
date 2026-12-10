import Link from 'next/link';
import { STORY_CTA, TRACK } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/** The one funnel button: every story section sends visitors to the HNI self-check. */
export function SelfCheckCta({ tone = 'light' }: { tone?: 'light' | 'dark' }) {
  return (
    <Link
      href={`/auth/signin?track=${TRACK.HNI}`}
      className={tone === 'dark' ? S.ctaOnDark : S.ctaPrimary}
    >
      {STORY_CTA.SELF_CHECK}
    </Link>
  );
}
