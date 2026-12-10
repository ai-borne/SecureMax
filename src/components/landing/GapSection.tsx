import { GAP } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/** Security → Effective → Assured: the gap RAIVAN closes (tiers step light → charcoal). */
export function GapSection() {
  return (
    <section className={S.sectionPage}>
      <div className={`${S.container} ${S.split}`}>
        <h2 className={S.h2}>{GAP.TITLE}</h2>

        <div className="space-y-6">
          <div className="space-y-2">
            {GAP.TIERS.map((tier, i) => (
              <div key={tier.title} className={`${S.tier[i]} ${S.tierBox}`}>
                <h3 className={S.tierTitle}>{tier.title}</h3>
                <p className={`text-sm leading-relaxed ${S.tierText[i]}`}>{tier.text}</p>
              </div>
            ))}
          </div>

          <p className={S.questionLarge}>{GAP.QUESTION}</p>
          <p className={S.note}>{GAP.NOTE}</p>
        </div>
      </div>
    </section>
  );
}
