'use client';

import { FreeSummaryView } from '@/components/report/FreeSummaryView';
import { SAMPLE_REPORT, TRACK } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/**
 * Sample summary thumbnail inside ladder step 2 — reuses the real
 * FreeSummaryView (urgency score + radar chart) with illustrative static data,
 * shrunk, blurred and watermarked so it reads as a preview, not a live report.
 * Decorative: the step's own text carries the meaning, so it is aria-hidden.
 *
 * Client component: FreeSummaryView is a client component that uses useCountUp hook,
 * so this wrapper must be a client component to avoid hydration mismatches.
 */
export function SampleReportPreview() {
  return (
    <div aria-hidden="true" className={S.thumb}>
      <div className={S.thumbInner}>
        <FreeSummaryView
          domainScores={SAMPLE_REPORT.DEMO_SCORES}
          findings={[]}
          urgencyScore={SAMPLE_REPORT.DEMO_URGENCY_SCORE}
          track={TRACK.HNI}
        />
      </div>
      <span className={S.watermark}>{SAMPLE_REPORT.WATERMARK}</span>
    </div>
  );
}
