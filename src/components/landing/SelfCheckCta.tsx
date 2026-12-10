import Link from 'next/link';
import { STORY_CTA, TRACK } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/** The one funnel button: every story section sends visitors to the HNI self-check. */
export function SelfCheckCta() {
  return (
    <Link href={`/auth/signin?track=${TRACK.HNI}`} className={S.ctaPrimary}>
      {STORY_CTA.SELF_CHECK}
    </Link>
  );
}
