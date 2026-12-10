/**
 * SSOT for landing-page marketing copy: report price, FAQ, footer, sample
 * report thumbnail, and engagements. Split out of strings.ts (300-line gate),
 * following the report-strings / auth-strings precedent. Re-exported from
 * strings.ts so `@/config/strings` stays the single import path.
 */

import { PAYMENT } from './payment';

/** Display price derived from the Razorpay amount — single source of truth. */
const HNI_PRICE_LABEL = `\u20B9${(PAYMENT.AMOUNT_PAISE / 100).toLocaleString('en-IN')}`;

export const PRICING = {
  HNI_PRICE: HNI_PRICE_LABEL,
  ONE_TIME_NOTE: 'One-time payment per report. No subscription.',
} as const;

export const SAMPLE_REPORT = {
  WATERMARK: 'SAMPLE',
  // Static sample data for the preview — illustrative only, never from a real session
  DEMO_URGENCY_SCORE: 64,
  DEMO_SCORES: {
    'CPP-01': 45,
    'CPP-02': 72,
    'CPP-03': 38,
    'CPP-04': 80,
    'CPP-05': 55,
    'CPP-06': 62,
    'CPP-07': 70,
  } as Record<string, number>,
} as const;

/**
 * Real RAIVAN engagements, anonymised and written in RAIVAN's own voice.
 * Never client quotes: a quote needs the client's written consent (L6).
 * Only facts confirmed by the founder go here — no invented figures or outcomes.
 */
export const ENGAGEMENTS = {
  TITLE: 'Selected engagements',
  ITEMS: [
    {
      client: 'Automotive component supplier',
      sector: 'Manufacturing',
      summary:
        'Gearbox components were being stolen from a vendor supplying a premier car manufacturer. RAIVAN helped the supplier stop the theft.',
    },
    {
      client: 'Premier cricketer',
      sector: 'Sport',
      summary:
        'Independent security support for a premier cricketer, working alongside the people already around them.',
    },
    {
      client: 'University',
      sector: 'Education',
      summary: 'RAIVAN reviewed a university’s security and helped tighten it across the campus.',
    },
  ],
  NOTE: 'Client names are withheld for confidentiality. These are summaries of our work, not client quotes.',
} as const;

export const FAQ = {
  TITLE: 'Frequently Asked Questions',
  ITEMS: [
    {
      q: 'Is the assessment really free?',
      a: 'Yes. The questionnaire and executive summary — posture score and risk radar — are completely free. You pay only if you want the full detailed report.',
    },
    {
      q: 'How long does the assessment take?',
      a: 'About 12 minutes. The AI adapts its questions to your property type, so you never answer anything irrelevant.',
    },
    {
      q: 'What is the CPP Seven Precis methodology?',
      a: 'A professional security framework covering seven domains: physical security, business principles, crisis management, investigations, information security, personnel security, and security management. Every question and finding is grounded in it.',
    },
    {
      q: 'Is my data safe? Do you know where I live?',
      a: 'Your answers are encrypted end-to-end and we never collect your exact property address. Data is stored on India-hosted servers and is private to your account.',
    },
    {
      q: 'What do I get in the paid report?',
      a: 'Detailed findings ranked by severity, each with a recommendation, compliance gap analysis, a remediation roadmap, and current threat intelligence relevant to your profile.',
    },
    {
      q: 'Do you replace my existing security agency?',
      a: 'No. We work alongside your existing agency — the report becomes a precise gap brief you can hand to them.',
    },
    {
      q: 'How is the self-check different from a RAIVAN assessment?',
      a: 'The self-check is a 12-minute online questionnaire grounded in the 7 CPP Seven Precis domains; it shows where to look. A RAIVAN Strategic Assessment is carried out on site by our team, using our full 4,181-task framework, and tests how your security actually performs.',
    },
    {
      q: 'Can I book a physical on-site audit?',
      a: 'Yes. Paid report holders get priority access to on-site assessments by certified security professionals.',
    },
  ],
} as const;

export const FOOTER = {
  LINKEDIN_LABEL: 'LinkedIn',
  LINKEDIN_URL: 'https://www.linkedin.com/company/raivan-global',
  WHATSAPP_LABEL: 'WhatsApp',
  WHATSAPP_CONTACT: 'https://wa.me/918936995010',
  ADDRESS: 'Raivan Global, Level 4, Cyber Hub, DLF Phase 2, Gurugram, Haryana 122002, India',
} as const;
