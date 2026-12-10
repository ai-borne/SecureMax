import { ENGAGEMENTS } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';
import { SwipeRow } from './SwipeRow';

/** Real engagements, anonymised, in RAIVAN's voice — never invented client quotes. */
export function EngagementsSection() {
  return (
    <section className={S.sectionPage}>
      <div className={`${S.container} space-y-8`}>
        <h2 className={S.h2}>{ENGAGEMENTS.TITLE}</h2>

        <SwipeRow label={ENGAGEMENTS.TITLE} columns={3}>
          {ENGAGEMENTS.ITEMS.map((e) => (
            <article key={e.client} className={S.card}>
              <p className={S.eyebrow}>{e.sector}</p>
              <h3 className={S.h3}>{e.client}</h3>
              <p className={S.bodySmall}>{e.summary}</p>
            </article>
          ))}
        </SwipeRow>

        <p className={S.note}>{ENGAGEMENTS.NOTE}</p>
      </div>
    </section>
  );
}
