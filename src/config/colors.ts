/**
 * Universal color scheme — SSOT for design tokens.
 * Used in Tailwind config and component styles.
 * All color decisions live here.
 */

import { SEVERITY } from './strings';

export const COLORS = {
  brand: {
    primary: '#0F172A',
    secondary: '#1E40AF',
    accent: '#3B82F6',
    muted: '#94A3B8',
  },
  surface: {
    background: '#FFFFFF',
    card: '#F8FAFC',
    border: '#E2E8F0',
    hover: '#F1F5F9',
  },
  text: {
    primary: '#0F172A',
    secondary: '#475569',
    muted: '#94A3B8',
    inverse: '#FFFFFF',
  },
  severity: {
    critical: '#DC2626',
    high: '#EA580C',
    medium: '#D97706',
    low: '#2563EB',
  },
  radar: {
    green: '#16A34A',
    amber: '#D97706',
    red: '#DC2626',
  },
  status: {
    success: '#16A34A',
    warning: '#D97706',
    error: '#DC2626',
    info: '#2563EB',
  },
  dark: {
    background: '#0F172A',
    card: '#1E293B',
    border: '#334155',
    text: '#E2E8F0',
    hover: '#334155',
  },
} as const;

export type ColorToken = typeof COLORS;

/**
 * Authenticated app header style tokens — used by AppHeader on dashboard/report/questionnaire pages.
 */
export const HEADER_STYLES = {
  full: 'bg-white border-b border-slate-200 dark:bg-slate-900 dark:border-slate-700',
  slim: 'bg-slate-50 border-b border-slate-200 dark:bg-slate-800 dark:border-slate-700',
} as const;

/**
 * Landing page header tokens — public-facing, no session context, overlaid on
 * the charcoal hero. Separate from HEADER_STYLES (authenticated app pages).
 */
export const LANDING_HEADER_STYLES = {
  header: 'absolute inset-x-0 top-0 z-10',
  nav: 'mx-auto max-w-6xl flex items-center justify-between px-6 py-5 lg:px-10',
  logo: 'text-sm font-medium tracking-[0.35em] text-raivan-paper hover:text-white transition-colors',
  navList: 'hidden md:flex items-center gap-7',
  navLink: 'text-sm text-raivan-mist hover:text-raivan-paper transition-colors',
  signInLink:
    'rounded-full border border-white/25 px-4 py-2 text-sm font-medium text-raivan-paper hover:bg-white/10 transition-colors',
  menuButton: 'md:hidden rounded-lg p-2.5 text-raivan-paper hover:bg-white/10',
} as const;

const CTA_BASE =
  'inline-flex items-center justify-center rounded-full px-7 py-3.5 text-sm font-medium transition-colors ' +
  'focus-visible:outline-2 focus-visible:outline-offset-2';
const SECTION_Y = 'py-12 sm:py-24';

/**
 * Homepage tokens in the RAIVAN brief's look (N22, decision 2026-12-10): one
 * light brand look with charcoal bookends, deliberately WITHOUT `dark:`
 * variants (the page wrapper also opts out of dark mode via `.brand-light`).
 * Colours come from the `raivan-*` theme in globals.css.
 */
export const LANDING_STORY_STYLES = {
  page: 'brand-light flex-1 bg-raivan-page text-raivan-ink [color-scheme:light]',
  container: 'mx-auto max-w-6xl px-6 lg:px-10',
  split: 'grid gap-10 lg:grid-cols-[5fr_7fr] lg:gap-16',
  hero: 'raivan-grain relative bg-raivan-charcoal text-raivan-paper',
  heroInner:
    'mx-auto max-w-6xl px-6 lg:px-10 pt-32 pb-14 sm:pt-44 sm:pb-24 min-h-[86svh] flex flex-col justify-end gap-8',
  h1: 'max-w-4xl text-[2.6rem] leading-[1.02] font-medium tracking-[-0.035em] sm:text-6xl lg:text-7xl',
  heroSubline: 'max-w-xl text-lg leading-relaxed text-raivan-mist sm:text-xl',
  heroNote: 'text-xs text-raivan-mist',
  sectionPage: `bg-raivan-page ${SECTION_Y}`,
  sectionPaper: `bg-raivan-paper ${SECTION_Y}`,
  sectionStone: `bg-raivan-stone ${SECTION_Y}`,
  sectionDark: `raivan-grain bg-raivan-charcoal text-raivan-paper ${SECTION_Y}`,
  eyebrow: 'text-xs font-medium uppercase tracking-[0.2em] text-raivan-muted',
  eyebrowOnDark: 'text-xs font-medium uppercase tracking-[0.2em] text-raivan-mist',
  h2: 'text-3xl leading-[1.08] font-medium tracking-[-0.03em] text-raivan-ink sm:text-4xl lg:text-5xl',
  h2OnDark:
    'text-3xl leading-[1.08] font-medium tracking-[-0.03em] text-raivan-paper sm:text-4xl lg:text-5xl',
  h3: 'text-lg font-semibold tracking-[-0.015em] text-raivan-ink',
  h3OnDark: 'text-lg font-semibold tracking-[-0.015em] text-raivan-paper',
  body: 'text-base leading-relaxed text-raivan-muted sm:text-lg',
  bodyOnDark: 'text-base leading-relaxed text-raivan-mist sm:text-lg',
  bodySmall: 'text-sm leading-relaxed text-raivan-muted',
  bodySmallOnDark: 'text-sm leading-relaxed text-raivan-mist',
  question: 'font-serif italic text-raivan-ink',
  questionLarge: 'font-serif italic text-2xl leading-snug text-raivan-ink sm:text-3xl',
  note: 'text-sm text-raivan-muted',
  tier: ['bg-raivan-paper', 'bg-raivan-stone', 'bg-raivan-charcoal text-raivan-paper'],
  tierText: ['text-raivan-muted', 'text-raivan-muted', 'text-raivan-mist'],
  tierBox: 'p-5 sm:p-7 space-y-1',
  tierTitle: 'text-lg font-semibold tracking-[-0.015em]',
  card: 'h-full bg-raivan-paper p-5 space-y-2 sm:p-6',
  cardOnPaper: 'h-full bg-raivan-page p-5 space-y-2 sm:p-6',
  swipeRow3:
    'no-scrollbar -mx-6 flex snap-x snap-mandatory gap-3 overflow-x-auto scroll-px-6 px-6 pb-1 ' +
    'sm:mx-0 sm:grid sm:grid-cols-3 sm:gap-4 sm:overflow-visible sm:px-0',
  swipeRow4:
    'no-scrollbar -mx-6 flex snap-x snap-mandatory gap-3 overflow-x-auto scroll-px-6 px-6 pb-1 ' +
    'sm:mx-0 sm:grid sm:grid-cols-2 sm:gap-4 sm:overflow-visible sm:px-0 lg:grid-cols-4',
  swipeItem: 'w-[84%] shrink-0 snap-start sm:w-auto',
  swipeHint: 'mt-3 text-xs text-raivan-muted sm:hidden',
  independence: 'bg-raivan-paper p-6 space-y-2 text-xl font-medium tracking-[-0.02em] sm:p-8',
  stat: 'text-7xl font-light leading-none tracking-[-0.05em] text-raivan-ink sm:text-8xl',
  pillars: 'grid grid-cols-2 gap-2 sm:grid-cols-3',
  pillar: 'bg-raivan-stone p-3.5 space-y-0.5 sm:p-4',
  accentOnDark: 'border-l-2 border-raivan-mist pl-4 text-sm text-raivan-paper',
  steps: 'grid gap-3 md:grid-cols-3',
  stepNumber: 'font-serif italic text-2xl leading-none text-raivan-muted',
  tag: 'inline-block rounded-full bg-raivan-stone px-3 py-1 text-xs font-medium text-raivan-ink',
  thumb: 'relative mt-3 h-28 overflow-hidden border border-raivan-line bg-white',
  thumbInner:
    'pointer-events-none select-none w-[200%] origin-top-left scale-50 p-4 blur-[1px] opacity-70',
  watermark:
    'absolute inset-0 flex items-center justify-center text-3xl font-black tracking-[0.3em] text-raivan-muted/40 -rotate-12',
  ctaPrimary: `${CTA_BASE} bg-raivan-charcoal text-raivan-paper hover:bg-raivan-graphite focus-visible:outline-raivan-charcoal`,
  ctaOnDark: `${CTA_BASE} bg-raivan-paper text-raivan-ink hover:bg-white focus-visible:outline-raivan-paper`,
  ctaSecondaryOnDark: `${CTA_BASE} border border-white/30 text-raivan-paper hover:bg-white/10 focus-visible:outline-raivan-paper`,
  ctaRow: 'flex flex-col gap-3 sm:flex-row',
  link: 'text-sm font-medium text-raivan-ink underline decoration-raivan-line underline-offset-4 hover:decoration-raivan-ink',
  linkOnDark: 'text-sm text-raivan-mist underline underline-offset-4 hover:text-raivan-paper',
  trustSection: 'bg-raivan-paper pt-12 sm:pt-24',
  trustList: 'grid grid-cols-2 gap-x-4 gap-y-4 border-y border-raivan-line py-6 lg:grid-cols-4',
  trustItem: 'flex items-center gap-2.5 text-sm font-medium text-raivan-ink',
  trustIcon: 'h-5 w-5 shrink-0 text-raivan-ink',
  faqList: 'border-t border-raivan-line',
  faqItem: 'group border-b border-raivan-line',
  faqSummary:
    'flex cursor-pointer list-none items-center justify-between gap-4 py-5 text-base font-medium text-raivan-ink',
  faqIcon: 'text-xl text-raivan-muted transition-transform group-open:rotate-45',
  faqAnswer: 'pb-5 pr-8 text-sm leading-relaxed text-raivan-muted',
  closingPoints: 'grid gap-6 sm:grid-cols-3',
  signOff: 'text-2xl font-medium leading-snug tracking-[-0.02em] text-raivan-paper sm:text-3xl',
  footer: 'mt-16 border-t border-white/10 pt-8 space-y-4 text-xs text-raivan-mist',
  footerLinks: 'flex flex-wrap gap-x-5 gap-y-2',
  footerLink: 'hover:text-raivan-paper transition-colors',
  stickyBar:
    'fixed inset-x-0 bottom-0 z-40 flex gap-3 border-t border-white/10 bg-raivan-charcoal px-4 pt-3 md:hidden ' +
    'pb-[calc(0.75rem+env(safe-area-inset-bottom))] motion-safe:transition-transform motion-safe:duration-300',
  stickyHidden: 'translate-y-full',
  stickyShown: 'translate-y-0',
  stickyCta: `${CTA_BASE} flex-1 bg-raivan-paper text-raivan-ink focus-visible:outline-raivan-paper`,
  stickyIconButton:
    'inline-flex h-12 w-12 shrink-0 items-center justify-center rounded-full border border-white/25 text-raivan-paper',
} as const;

/**
 * Auth page shell tokens — used by src/app/auth/layout.tsx (sign-in/error pages).
 */
export const AUTH_LAYOUT_STYLES = {
  shell:
    'min-h-screen bg-gradient-to-b from-slate-50 to-white dark:from-slate-900 dark:to-slate-900 ' +
    'flex flex-col items-center justify-center px-4',
  title: 'text-2xl font-bold tracking-tight text-slate-900 dark:text-slate-100',
  tagline: 'mt-1 text-sm text-slate-500 dark:text-slate-400',
} as const;

export const TRACK_BADGE_STYLES: Record<string, string> = {
  hni: 'bg-emerald-100 text-emerald-800 dark:bg-emerald-900/30 dark:text-emerald-300',
  enterprise: 'bg-slate-100 text-slate-800 dark:bg-slate-700 dark:text-slate-200',
};

/**
 * Audit-finding severity badge tokens. Relocated from FindingCard.tsx so the
 * Badge primitive and FindingCard read one source (SSOT). Each pair is WCAG AA
 * (≥4.5:1) in both light and dark: e.g. red-800-on-red-100 ≈ 7:1,
 * red-300-on-red-900/30 ≈ 6:1.
 */
export const SEVERITY_STYLES: Record<string, string> = {
  [SEVERITY.CRITICAL]:
    'bg-red-100 text-red-800 border-red-200 dark:bg-red-900/30 dark:text-red-300 dark:border-red-800',
  [SEVERITY.HIGH]:
    'bg-orange-100 text-orange-800 border-orange-200 dark:bg-orange-900/30 dark:text-orange-300 dark:border-orange-800',
  [SEVERITY.MEDIUM]:
    'bg-yellow-100 text-yellow-800 border-yellow-200 dark:bg-yellow-900/30 dark:text-yellow-300 dark:border-yellow-800',
  [SEVERITY.LOW]:
    'bg-slate-100 text-slate-600 border-slate-200 dark:bg-slate-700 dark:text-slate-300 dark:border-slate-600',
};

/**
 * Button primitive tokens (src/components/ui/Button.tsx). `base` holds layout +
 * focus-ring geometry (no color); each `variant` carries its own AA-verified
 * color pair + ring color. Touch targets ≥44px (md) / 48px (lg) per WCAG 2.5.5.
 *
 * Contrast (text vs bg, light → dark):
 *   primary     white on emerald-700 ≈ 5.5:1  (both modes)
 *   secondary   slate-900 on white ≈ 17:1 / slate-100 on slate-800 ≈ 14:1
 *   ghost       slate-700 on transparent (white) ≈ 8.6:1 / slate-200 on slate-900
 *   destructive white on red-600 ≈ 4.8:1 / white on red-700 ≈ 6:1
 */
export const BUTTON_STYLES = {
  base:
    'inline-flex items-center justify-center gap-2 font-medium rounded-lg transition-colors ' +
    'focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 ' +
    'ring-offset-white dark:ring-offset-slate-900 ' +
    'disabled:opacity-50 disabled:cursor-not-allowed',
  variant: {
    primary:
      'bg-emerald-700 text-white hover:bg-emerald-800 focus-visible:ring-emerald-600 ' +
      'dark:bg-emerald-700 dark:hover:bg-emerald-800',
    secondary:
      'bg-white text-slate-900 border border-slate-300 hover:bg-slate-50 focus-visible:ring-slate-400 ' +
      'dark:bg-slate-800 dark:text-slate-100 dark:border-slate-600 dark:hover:bg-slate-700',
    ghost:
      'bg-transparent text-slate-700 hover:bg-slate-100 focus-visible:ring-slate-400 ' +
      'dark:text-slate-200 dark:hover:bg-slate-800',
    destructive:
      'bg-red-600 text-white hover:bg-red-700 focus-visible:ring-red-500 ' +
      'dark:bg-red-700 dark:hover:bg-red-800',
  },
  size: {
    sm: 'min-h-[36px] px-3 text-sm',
    md: 'min-h-[44px] px-4 text-sm',
    lg: 'min-h-[48px] px-6 text-base',
  },
} as const;

/** Card primitive tokens (src/components/ui/Card.tsx). Keys map 1:1 to the `variant` prop. */
export const CARD_STYLES = {
  default:
    'rounded-xl border border-slate-200 bg-white shadow-sm dark:border-slate-700 dark:bg-slate-800',
  flat: 'rounded-xl bg-slate-50 dark:bg-slate-800/60',
} as const;

/** Badge primitive color tokens (src/components/ui/Badge.tsx). All pairs WCAG AA in both modes. */
export const BADGE_STYLES = {
  emerald: 'bg-emerald-100 text-emerald-800 dark:bg-emerald-900/30 dark:text-emerald-300',
  slate: 'bg-slate-100 text-slate-700 dark:bg-slate-700 dark:text-slate-200',
  amber: 'bg-amber-100 text-amber-800 dark:bg-amber-900/30 dark:text-amber-300',
} as const;

/**
 * Questionnaire question-card tokens (question-card.tsx). `option.base` is
 * color-free layout (52px touch target per WCAG 2.5.5); `selected`/`unselected`
 * carry AA-verified pairs in both modes. Kept here so the card holds no inline
 * color blobs (SSOT/DRY).
 */
export const QUESTION_STYLES = {
  option: {
    base: 'w-full text-left px-4 min-h-[52px] flex items-center gap-2 rounded-lg border text-sm transition-colors',
    selected:
      'border-emerald-600 bg-emerald-50 text-emerald-800 font-medium ' +
      'dark:border-emerald-500 dark:bg-emerald-900/30 dark:text-emerald-300',
    unselected:
      'border-slate-200 text-slate-700 hover:border-slate-300 ' +
      'dark:border-slate-600 dark:text-slate-200 dark:hover:border-slate-500',
  },
  textarea:
    'w-full rounded-lg border border-slate-200 bg-white p-3 text-sm text-slate-900 ' +
    'focus:border-transparent focus:ring-2 focus:ring-emerald-500 resize-none ' +
    'dark:border-slate-600 dark:bg-slate-800 dark:text-slate-100 dark:placeholder-slate-500',
  meta: 'text-xs text-slate-400 dark:text-slate-500',
  question: 'text-lg font-semibold text-slate-900 dark:text-slate-100',
  /**
   * Mobile fixed CTA bar surface for choice questions (assertion #11). On
   * desktop (md+) it collapses to a transparent inline footer so the Continue
   * button flows under the card.
   */
  ctaBar:
    'fixed inset-x-0 bottom-0 z-10 border-t border-slate-200 bg-white/95 p-4 pb-safe ' +
    'backdrop-blur dark:border-slate-700 dark:bg-slate-900/95 ' +
    'md:static md:z-auto md:border-0 md:bg-transparent md:p-0 md:backdrop-blur-none md:dark:bg-transparent',
} as const;
