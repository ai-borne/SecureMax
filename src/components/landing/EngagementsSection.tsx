import { ENGAGEMENTS } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/** Real engagements, anonymised, in RAIVAN's voice — never invented client quotes. */
export function EngagementsSection() {
  return (
    <section className={S.sectionMuted}>
      <div className="mx-auto max-w-4xl space-y-10">
        <h2 className={`${S.h2} text-center`}>{ENGAGEMENTS.TITLE}</h2>

        <div className="grid sm:grid-cols-3 gap-6">
          {ENGAGEMENTS.ITEMS.map((e) => (
            <article key={e.client} className={S.card}>
              <p className={S.muted}>{e.sector}</p>
              <h3 className={S.cardTitle}>{e.client}</h3>
              <p className={S.bodySmall}>{e.summary}</p>
            </article>
          ))}
        </div>

        <p className={`${S.muted} text-center`}>{ENGAGEMENTS.NOTE}</p>
      </div>
    </section>
  );
}
