import { SCENARIOS, SECTION_IDS } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';
import { SelfCheckCta } from './SelfCheckCta';
import { SwipeRow } from './SwipeRow';

/** Bands alternate like the brief's pages; cards contrast with their band. */
const BANDS = [
  { band: S.sectionPage, card: S.card },
  { band: S.sectionPaper, card: S.cardOnPaper },
  { band: S.sectionStone, card: S.card },
] as const;

/** The brief's three groups of real-life situations, each ending in a question. */
export function ThreatScenarios() {
  const last = SCENARIOS.GROUPS.length - 1;
  return (
    <section id={SECTION_IDS.SCENARIOS}>
      {SCENARIOS.GROUPS.map((group, g) => (
        <div key={group.title} className={BANDS[g % BANDS.length].band}>
          <div className={`${S.container} space-y-8`}>
            <h2 className={`${S.h2} max-w-2xl`}>{group.title}</h2>

            <SwipeRow label={group.title} columns={4}>
              {group.items.map((item) => (
                <article key={item.title} className={BANDS[g % BANDS.length].card}>
                  <h3 className={S.h3}>{item.title}</h3>
                  <p className={S.bodySmall}>{item.text}</p>
                  <p className={`pt-1 text-lg leading-snug ${S.question}`}>{item.question}</p>
                </article>
              ))}
            </SwipeRow>

            {g === last && (
              <div className="space-y-4">
                <p className={S.note}>{SCENARIOS.CTA_LEAD}</p>
                <SelfCheckCta />
              </div>
            )}
          </div>
        </div>
      ))}
    </section>
  );
}
