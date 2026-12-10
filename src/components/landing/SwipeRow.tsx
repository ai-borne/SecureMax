import { Children } from 'react';
import { LANDING_NAV } from '@/config/strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/**
 * Cards that swipe sideways on phones (CSS scroll-snap, the next card peeks in)
 * and become a grid from `sm` up. Pure CSS: every card stays in the DOM. The
 * row is a focusable, labelled region so keyboard users can scroll it.
 */
export function SwipeRow({
  label,
  columns,
  children,
}: {
  label: string;
  columns: 3 | 4;
  children: React.ReactNode;
}) {
  return (
    <div>
      <div
        role="region"
        aria-label={label}
        tabIndex={0}
        className={columns === 4 ? S.swipeRow4 : S.swipeRow3}
      >
        {Children.map(children, (child) => (
          <div className={S.swipeItem}>{child}</div>
        ))}
      </div>
      <p aria-hidden="true" className={S.swipeHint}>
        {LANDING_NAV.SWIPE_HINT}
      </p>
    </div>
  );
}
