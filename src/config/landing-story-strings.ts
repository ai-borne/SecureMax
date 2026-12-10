/**
 * SSOT for the landing-page "story" sections that mirror the RAIVAN client
 * brief sent over WhatsApp: hero, the security gap, threat scenarios, and why
 * RAIVAN. Wording follows the brief closely (decision 2026-12-10).
 * Re-exported from strings.ts so `@/config/strings` stays the single import path.
 */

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
  METHOD_STAT: '4,174',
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
