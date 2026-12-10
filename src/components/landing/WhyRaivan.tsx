import { SECTION_IDS, WHY_RAIVAN } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/** Independence, the Special Forces team (dark band, as in the brief), and the methodology. */
export function WhyRaivan() {
  return (
    <section id={SECTION_IDS.WHY}>
      <div className={S.sectionPage}>
        <div className={`${S.container} ${S.split}`}>
          <div className="space-y-5">
            <h2 className={S.h2}>{WHY_RAIVAN.TITLE}</h2>
            <p className={S.body}>{WHY_RAIVAN.INTRO}</p>
          </div>
          <div className="space-y-6">
            <ul className={S.independence}>
              {WHY_RAIVAN.INDEPENDENCE.map((line) => (
                <li key={line}>{line}</li>
              ))}
            </ul>
            <p className={S.questionLarge}>{WHY_RAIVAN.INDEPENDENCE_NOTE}</p>
          </div>
        </div>
      </div>

      <div className={S.sectionDark}>
        <div className={`${S.container} ${S.split}`}>
          <div className="space-y-5">
            <h3 className={S.h2OnDark}>{WHY_RAIVAN.TEAM_TITLE}</h3>
            <p className={S.bodyOnDark}>{WHY_RAIVAN.TEAM_INTRO}</p>
          </div>
          <div className="space-y-6">
            {WHY_RAIVAN.SERVICES.map((s) => (
              <div key={s.title} className="space-y-1">
                <h4 className={S.h3OnDark}>{s.title}</h4>
                <p className={S.bodySmallOnDark}>{s.text}</p>
              </div>
            ))}
            <p className={S.accentOnDark}>{WHY_RAIVAN.TRAINING}</p>
          </div>
        </div>
      </div>

      <div className={S.sectionPage}>
        <div className={`${S.container} ${S.split}`}>
          <div className="space-y-5">
            <h3 className={S.h2}>{WHY_RAIVAN.METHOD_TITLE}</h3>
            <div className="space-y-2">
              <p className={S.stat}>{WHY_RAIVAN.METHOD_STAT}</p>
              <p className={S.note}>{WHY_RAIVAN.METHOD_STAT_LABEL}</p>
            </div>
          </div>
          <div className="space-y-6">
            <div className={S.pillars}>
              {WHY_RAIVAN.PILLARS.map((p) => (
                <div key={p.title} className={S.pillar}>
                  <h4 className={S.h3}>{p.title}</h4>
                  <p className={S.bodySmall}>{p.text}</p>
                </div>
              ))}
            </div>
            <p className={S.note}>{WHY_RAIVAN.METHOD_NOTE}</p>
          </div>
        </div>
      </div>
    </section>
  );
}
