import { GAP } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/** Security → Effective → Assured: the gap RAIVAN closes. */
export function GapSection() {
  const last = GAP.TIERS.length - 1;
  return (
    <section className={S.sectionLight}>
      <div className="mx-auto max-w-3xl space-y-8">
        <h2 className={S.h2}>{GAP.TITLE}</h2>

        <div className="space-y-3">
          {GAP.TIERS.map((tier, i) => (
            <div key={tier.title} className={`${i === last ? S.panelStrong : S.panel} p-6`}>
              <h3 className="text-lg font-semibold">{tier.title}</h3>
              <p className="text-sm opacity-80">{tier.text}</p>
            </div>
          ))}
        </div>

        <p className={`text-xl ${S.question}`}>{GAP.QUESTION}</p>
        <p className={S.muted}>{GAP.NOTE}</p>
      </div>
    </section>
  );
}
