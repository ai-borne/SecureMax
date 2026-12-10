import {
  CheckBadgeIcon,
  LockClosedIcon,
  ServerStackIcon,
  UserGroupIcon,
} from '@heroicons/react/24/outline';
import { LANDING, TRUST_STACK } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/**
 * Slim trust strip above the FAQ (was the 1.6-screen "Built on Trust" section).
 * Titles only: the detail behind each sits in the FAQ (encryption, India
 * hosting, working alongside your agency) and the ladder (PSARA / ISO 27001).
 */
const SIGNALS = [
  { title: LANDING.SIGNAL_ENCRYPTION_TITLE, Icon: LockClosedIcon },
  { title: LANDING.SIGNAL_DATA_TITLE, Icon: ServerStackIcon },
  { title: LANDING.SIGNAL_STANDARDS_TITLE, Icon: CheckBadgeIcon },
  { title: LANDING.SIGNAL_VENDOR_TITLE, Icon: UserGroupIcon },
] as const;

export function TrustSignals() {
  return (
    <section aria-label={LANDING.TRUST_TITLE} className={S.trustSection}>
      <div className={`${S.container} space-y-4`}>
        <ul className={S.trustList}>
          {SIGNALS.map(({ title, Icon }) => (
            <li key={title} className={S.trustItem}>
              <Icon className={S.trustIcon} aria-hidden="true" />
              {title}
            </li>
          ))}
        </ul>
        <p className={S.note}>{TRUST_STACK.CREDENTIAL}</p>
      </div>
    </section>
  );
}
