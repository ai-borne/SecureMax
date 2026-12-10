/**
 * SSOT for the landing-page "story" sections that mirror the RAIVAN client
 * brief sent over WhatsApp: hero, the security gap, threat scenarios, and why
 * RAIVAN. Wording follows the brief closely (decision 2026-12-10).
 * Re-exported from strings.ts so `@/config/strings` stays the single import path.
 */

import { PRICING } from './landing-strings';

/** Homepage section anchors: header jump links and the sticky bar read these. */
export const SECTION_IDS = {
  HERO: 'top',
  SCENARIOS: 'scenarios',
  WHY: 'why-raivan',
  LADDER: 'how-it-works',
  FAQ: 'faq',
  CLOSING: 'contact',
} as const;

export const LANDING_NAV = {
  ITEMS: [
    { label: 'Scenarios', id: SECTION_IDS.SCENARIOS },
    { label: 'Why RAIVAN', id: SECTION_IDS.WHY },
    { label: 'How it works', id: SECTION_IDS.LADDER },
    { label: 'FAQ', id: SECTION_IDS.FAQ },
  ],
  ARIA_LABEL: 'Homepage sections',
  SWIPE_HINT: 'Swipe for more \u2192',
} as const;

export const STORY_CTA = {
  SELF_CHECK: 'Take the 12-minute self-check',
  TALK_TO_US: 'Talk to us',
  ENTERPRISE: 'Assessing a facility? Start here',
} as const;

export const STORY_HERO = {
  HEADLINE: 'Security must work when it matters most.',
  SUBLINE: 'Independent expertise to assess, test and strengthen the protection you already have.',
} as const;

export const GAP = {
  TITLE: 'Having excellent security is not the same as knowing it works.',
  TIERS: [
    { title: 'Security', text: 'Personnel, technology, infrastructure and procedures.' },
    {
      title: 'Effective security',
      text: 'Those arrangements deliver the protection they are intended to provide.',
    },
    {
      title: 'Assured security',
      text: 'Independent evidence of effectiveness, preparedness and continued relevance.',
    },
  ],
  QUESTION: 'How much of your protection has been independently verified?',
  NOTE: 'Consider the following situations. Some may already be fully addressed.',
} as const;

export const SCENARIOS = {
  GROUPS: [
    {
      title: 'Your protection should keep pace with your life.',
      items: [
        {
          title: 'A business threat becomes personal',
          text: 'A business dispute leads to a credible threat against you or your family.',
          question: 'Can your security adapt quickly to the new threat?',
        },
        {
          title: 'Your family has its own security needs',
          text: 'Your spouse, children and parents lead different lives and may face different risks.',
          question: 'Has each person’s protection been assessed independently?',
        },
        {
          title: 'Away from familiar surroundings',
          text: 'An unexpected security concern arises during travel or an event. Different teams must work together.',
          question: 'Has their ability to coordinate been evaluated?',
        },
        {
          title: 'Several residences, different teams',
          text: 'Different people manage your homes. Protection may vary without your knowledge.',
          question: 'Can you establish a consistent standard across residences?',
        },
      ],
    },
    {
      title: 'Will your security work under pressure?',
      items: [
        {
          title: 'Detection is not prevention',
          text: 'During a serious incident, cameras and alarms may work without harm being prevented.',
          question: 'Has the full response been tested, not just the equipment?',
        },
        {
          title: 'A serious threat to the family',
          text: 'Security personnel, estate staff and advisers must act together. Delays can increase exposure.',
          question: 'Have they rehearsed their response together?',
        },
        {
          title: 'An emergency at home',
          text: 'A fire or medical emergency requires coordinated assistance. Confusion can worsen injury.',
          question: 'Have the people around you practised what to do?',
        },
        {
          title: 'A major service disruption',
          text: 'Power or communications are disrupted. Essential security functions may become less reliable.',
          question: 'Has protection during disruption been independently evaluated?',
        },
      ],
    },
    {
      title: 'Security goes beyond physical protection.',
      items: [
        {
          title: 'Misuse of trusted access',
          text: 'A trusted person abuses legitimate responsibilities, risking harm, theft or loss of confidentiality.',
          question: 'How is trust supported by appropriate safeguards?',
        },
        {
          title: 'Private information is disclosed',
          text: 'Sensitive family information becomes public, creating exposure to harassment, blackmail or fraud.',
          question: 'Is privacy considered part of your protection?',
        },
        {
          title: 'A convincing impersonation',
          text: 'Someone impersonates a trusted person and makes an urgent request to your family or staff.',
          question: 'Are the people around you prepared for deception?',
        },
        {
          title: 'Independent oversight',
          text: 'Your guards, technology providers and estate teams may each be excellent.',
          question: 'Who independently verifies your security as a whole?',
        },
      ],
    },
  ],
  CTA_LEAD: 'The self-check covers situations like these.',
} as const;

export const WHY_RAIVAN = {
  TITLE: 'You have your security. Let us look after its effectiveness.',
  INTRO:
    'RAIVAN is your independent security partner, working alongside your existing teams and providers, in your interests.',
  INDEPENDENCE: ['No equipment sales.', 'No guard force.', 'No vendor commissions.'],
  INDEPENDENCE_NOTE:
    'Our role is to establish what is right for you, not what someone else wants to sell you.',
  TEAM_TITLE: 'Special Forces professionals at the core.',
  TEAM_INTRO:
    'Former Indian Army Parachute Special Forces professionals lead and deliver our core security work.',
  SERVICES: [
    {
      title: 'Independent assessments',
      text: 'Evaluate existing protection and relevant threats.',
    },
    {
      title: 'Testing & preparedness',
      text: 'Test cameras and alarms, evaluate personnel response and rehearse emergencies through authorised checks and exercises.',
    },
    {
      title: 'Dedicated oversight',
      text: 'A former Special Forces executive provides day-to-day oversight in a dedicated engagement.',
    },
  ],
  TRAINING: 'Every RAIVAN officer is trained and assessed on our three-level programme.',
  METHOD_TITLE: 'Experience backed by a structured methodology.',
  METHOD_STAT: '4,181',
  METHOD_STAT_LABEL: 'Audit task entries across 16 categories',
  PILLARS: [
    { title: 'Assess', text: 'Understand exposure' },
    { title: 'Anticipate', text: 'Identify emerging risks' },
    { title: 'Plan', text: 'Establish measures' },
    { title: 'Prepare', text: 'Plan for disruption' },
    { title: 'Train', text: 'Build readiness' },
    { title: 'Assure', text: 'Verify outcomes' },
  ],
  METHOD_NOTE:
    'We test performance, not just presence. The online self-check covers the 7 CPP Seven Precis domains; the on-site assessment uses the full framework, selected for your circumstances.',
} as const;

/**
 * The ladder (N22): start online (self-check → free summary → paid report),
 * then the brief's three engagement models, in the brief's wording.
 */
export const LADDER = {
  TITLE: 'How it works',
  ONLINE_EYEBROW: 'Start online',
  ONLINE_TITLE: 'See where you stand in 12 minutes.',
  ONLINE_STEPS: [
    {
      title: 'Take the self-check',
      text: 'An online questionnaire that adapts to your property and asks only what matters, grounded in the 7 CPP Seven Precis domains.',
      tag: 'Free',
    },
    {
      title: 'See where you stand',
      text: 'Your posture score and seven-domain risk radar, built as you answer.',
      tag: 'Free',
    },
    {
      title: 'Unlock the full report',
      text: 'Findings ranked by severity, each citing its CPP domain, with current threat intelligence and an action checklist for your security agency.',
      tag: PRICING.HNI_PRICE,
    },
  ],
  ENTERPRISE:
    'Assessing a facility? Request a custom proposal with PSARA and ISO 27001 gap analysis',
  MODELS_EYEBROW: 'Then, on site',
  MODELS_TITLE: 'Three ways to work with RAIVAN.',
  MODELS: [
    {
      label: 'One-time engagement',
      title: 'Strategic assessment',
      text: 'An independent security audit, a prioritised improvement plan and a follow-up review after about 90 days.',
    },
    {
      label: 'Annual partnership',
      title: 'Security partnership',
      text: 'A named RAIVAN adviser, ongoing support and half-yearly independent re-audits. Your existing team manages day-to-day security.',
    },
    {
      label: 'Dedicated on-site oversight',
      title: 'Dedicated security office',
      text: 'A former Special Forces professional on site, overseeing your security day to day, backed by RAIVAN’s senior team.',
    },
  ],
  MODELS_NOTE: 'Both annual models begin with the full assessment and security plan.',
} as const;

/** The brief's closing page, merged with the footer (N22). */
export const CLOSING = {
  TITLE: 'Your security. We are on your side.',
  INTRO:
    'As your independent security partner, we represent your interests, working directly with your security teams and providers.',
  POINTS: [
    {
      title: 'The security you already have',
      text: 'We test its performance under pressure, retain what works and strengthen what needs attention.',
    },
    {
      title: 'Every new security decision',
      text: 'We advise on your needs, evaluate your options and oversee agreed improvements on your behalf.',
    },
    {
      title: 'As your circumstances change',
      text: 'We remain your first point of contact, reviewing your protection and helping it adapt over time.',
    },
  ],
  SIGN_OFF: 'Not more security for its own sake. Greater confidence when it matters most.',
} as const;

export const STICKY_BAR = {
  LABEL: 'Quick actions',
  WHATSAPP: 'Talk to us on WhatsApp',
} as const;
