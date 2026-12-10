import Link from 'next/link';
import { LADDER, PRICING, SECTION_IDS, TRACK } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';
import { SampleReportPreview } from './SampleReportPreview';
import { SelfCheckCta } from './SelfCheckCta';
import { SwipeRow } from './SwipeRow';

const SUMMARY_STEP = 1;
const ON_DARK = LADDER.MODELS.length - 1;

/**
 * The ladder: start online (self-check → free summary → paid report, price
 * shown only after the free steps), then the brief's three on-site models.
 */
export function HowItWorks() {
  return (
    <section id={SECTION_IDS.LADDER} className={S.sectionPaper}>
      <div className={`${S.container} space-y-16`}>
        <div className="space-y-8">
          <div className="space-y-3">
            <p className={S.eyebrow}>{LADDER.TITLE}</p>
            <h2 className={S.h2}>{LADDER.ONLINE_TITLE}</h2>
          </div>

          <ol className={S.steps}>
            {LADDER.ONLINE_STEPS.map((step, i) => (
              <li key={step.title} className={S.cardOnPaper}>
                <div className="flex items-baseline gap-3">
                  <span aria-hidden="true" className={S.stepNumber}>
                    {i + 1}
                  </span>
                  <h3 className={`${S.h3} flex-1`}>{step.title}</h3>
                  <span className={S.tag}>{step.tag}</span>
                </div>
                <p className={S.bodySmall}>{step.text}</p>
                {i === SUMMARY_STEP && <SampleReportPreview />}
              </li>
            ))}
          </ol>

          <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:gap-6">
            <SelfCheckCta />
            <p className={S.note}>{PRICING.ONE_TIME_NOTE}</p>
          </div>
          <Link href={`/auth/signin?track=${TRACK.ENTERPRISE}`} className={S.link}>
            {LADDER.ENTERPRISE}
          </Link>
        </div>

        <div className="space-y-8">
          <div className="space-y-3">
            <p className={S.eyebrow}>{LADDER.MODELS_EYEBROW}</p>
            <h3 className={S.h2}>{LADDER.MODELS_TITLE}</h3>
          </div>
          <SwipeRow label={LADDER.MODELS_TITLE} columns={3}>
            {LADDER.MODELS.map((m, i) => (
              <article key={m.title} className={`${S.tier[i]} ${S.tierBox} h-full space-y-2`}>
                <p className={i === ON_DARK ? S.eyebrowOnDark : S.eyebrow}>{m.label}</p>
                <h4 className={S.tierTitle}>{m.title}</h4>
                <p className={`text-sm leading-relaxed ${S.tierText[i]}`}>{m.text}</p>
              </article>
            ))}
          </SwipeRow>
          <p className={S.note}>{LADDER.MODELS_NOTE}</p>
        </div>
      </div>
    </section>
  );
}
