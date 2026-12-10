import { FAQ, SECTION_IDS } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/** CSS-only accordion via native details/summary — no client JS needed. */
export function FAQSection() {
  return (
    <section id={SECTION_IDS.FAQ} className={S.sectionPaper}>
      <div className={`${S.container} ${S.split}`}>
        <h2 className={S.h2}>{FAQ.TITLE}</h2>

        <div className={S.faqList}>
          {FAQ.ITEMS.map((item) => (
            <details key={item.q} className={S.faqItem}>
              <summary className={S.faqSummary}>
                {item.q}
                <span aria-hidden="true" className={S.faqIcon}>
                  +
                </span>
              </summary>
              <p className={S.faqAnswer}>{item.a}</p>
            </details>
          ))}
        </div>
      </div>
    </section>
  );
}
