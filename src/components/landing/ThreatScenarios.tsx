import { SCENARIOS } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';
import { SelfCheckCta } from './SelfCheckCta';

/** The brief's three groups of real-life situations, each ending in a question. */
export function ThreatScenarios() {
  return (
    <section className={S.sectionMuted}>
      <div className="mx-auto max-w-4xl space-y-16">
        {SCENARIOS.GROUPS.map((group) => (
          <div key={group.title} className="space-y-8">
            <h2 className={S.h2}>{group.title}</h2>

            <div className="grid sm:grid-cols-2 gap-6">
              {group.items.map((item) => (
                <div key={item.title} className={S.card}>
                  <h3 className={S.cardTitle}>{item.title}</h3>
                  <p className={S.bodySmall}>{item.text}</p>
                  <p className={`text-sm ${S.question}`}>{item.question}</p>
                </div>
              ))}
            </div>

            <div className="text-center space-y-3">
              <p className={S.muted}>{SCENARIOS.CTA_LEAD}</p>
              <SelfCheckCta />
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}
