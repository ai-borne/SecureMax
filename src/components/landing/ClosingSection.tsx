import Link from 'next/link';
import { APP, CLOSING, FOOTER, SECTION_IDS, STORY_CTA, TRUST_STACK } from '@/config/strings';
import { LEGAL_LINKS } from '@/config/legal-strings';
import { LANDING_STORY_STYLES as S } from '@/config/colors';
import { SelfCheckCta } from './SelfCheckCta';

/** The brief's closing page, merged with the footer (charcoal bookend). */
export function ClosingSection() {
  return (
    <section id={SECTION_IDS.CLOSING} className={S.sectionDark}>
      <div className={`${S.container} space-y-10`}>
        <div className="max-w-3xl space-y-5">
          <h2 className={S.h2OnDark}>{CLOSING.TITLE}</h2>
          <p className={S.bodyOnDark}>{CLOSING.INTRO}</p>
        </div>

        <div className={S.closingPoints}>
          {CLOSING.POINTS.map((p) => (
            <div key={p.title} className="space-y-1">
              <h3 className={S.h3OnDark}>{p.title}</h3>
              <p className={S.bodySmallOnDark}>{p.text}</p>
            </div>
          ))}
        </div>

        <p className={`${S.signOff} max-w-2xl`}>{CLOSING.SIGN_OFF}</p>

        <div className={S.ctaRow}>
          <SelfCheckCta tone="dark" />
          <a
            href={FOOTER.WHATSAPP_CONTACT}
            target="_blank"
            rel="noopener noreferrer"
            className={S.ctaSecondaryOnDark}
          >
            {STORY_CTA.TALK_TO_US}
          </a>
        </div>

        <footer className={S.footer}>
          <div className={S.footerLinks}>
            <Link href={LEGAL_LINKS.PRIVACY.href} className={S.footerLink}>
              {LEGAL_LINKS.PRIVACY.label}
            </Link>
            <Link href={LEGAL_LINKS.TERMS.href} className={S.footerLink}>
              {LEGAL_LINKS.TERMS.label}
            </Link>
            <a href={`mailto:${APP.SUPPORT_EMAIL}`} className={S.footerLink}>
              {APP.SUPPORT_EMAIL}
            </a>
            <a
              href={FOOTER.LINKEDIN_URL}
              target="_blank"
              rel="noopener noreferrer"
              className={S.footerLink}
            >
              {FOOTER.LINKEDIN_LABEL}
            </a>
            <a
              href={FOOTER.WHATSAPP_CONTACT}
              target="_blank"
              rel="noopener noreferrer"
              className={S.footerLink}
            >
              {FOOTER.WHATSAPP_LABEL}
            </a>
          </div>
          <p>{TRUST_STACK.CREDENTIAL}</p>
          <p>{FOOTER.ADDRESS}</p>
          <p suppressHydrationWarning>
            &copy; {new Date().getFullYear()} {APP.NAME}. All rights reserved.
          </p>
        </footer>
      </div>
    </section>
  );
}
