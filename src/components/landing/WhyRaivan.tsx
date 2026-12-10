import { WHY_RAIVAN } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';
import { SelfCheckCta } from './SelfCheckCta';

/** Independence, the Special Forces team, and the methodology behind it. */
export function WhyRaivan() {
  return (
    <section className={S.sectionLight}>
      <div className="mx-auto max-w-4xl space-y-14">
        <div className="space-y-6">
          <h2 className={S.h2}>{WHY_RAIVAN.TITLE}</h2>
          <p className={S.body}>{WHY_RAIVAN.INTRO}</p>
          <ul className={`${S.panel} p-6 space-y-2 text-lg ${S.cardTitle}`}>
            {WHY_RAIVAN.INDEPENDENCE.map((line) => (
              <li key={line}>{line}</li>
            ))}
          </ul>
          <p className={`text-xl ${S.question}`}>{WHY_RAIVAN.INDEPENDENCE_NOTE}</p>
        </div>

        <div className="space-y-6">
          <h3 className={S.h3}>{WHY_RAIVAN.TEAM_TITLE}</h3>
          <p className={S.body}>{WHY_RAIVAN.TEAM_INTRO}</p>
          <div className="grid sm:grid-cols-3 gap-6">
            {WHY_RAIVAN.SERVICES.map((s) => (
              <div key={s.title} className="space-y-1">
                <h4 className={S.cardTitle}>{s.title}</h4>
                <p className={S.bodySmall}>{s.text}</p>
              </div>
            ))}
          </div>
          <p className={S.accent}>{WHY_RAIVAN.TRAINING}</p>
        </div>

        <div className="space-y-6">
          <h3 className={S.h3}>{WHY_RAIVAN.METHOD_TITLE}</h3>
          <div>
            <p className={S.stat}>{WHY_RAIVAN.METHOD_STAT}</p>
            <p className={S.muted}>{WHY_RAIVAN.METHOD_STAT_LABEL}</p>
          </div>
          <div className="grid grid-cols-2 sm:grid-cols-3 gap-3">
            {WHY_RAIVAN.PILLARS.map((p) => (
              <div key={p.title} className={`${S.panel} p-4`}>
                <h4 className={S.cardTitle}>{p.title}</h4>
                <p className={`text-xs ${S.body}`}>{p.text}</p>
              </div>
            ))}
          </div>
          <p className={S.muted}>{WHY_RAIVAN.METHOD_NOTE}</p>
        </div>

        <div className="text-center">
          <SelfCheckCta />
        </div>
      </div>
    </section>
  );
}
