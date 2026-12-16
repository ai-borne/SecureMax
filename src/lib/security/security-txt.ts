import { SECURITY_TXT } from '@/config/security';
import { APP } from '@/config/strings';

export const SECURITY_TXT_PATH = '/.well-known/security.txt';

/** RFC 9116 body: one `Field: value` per line, trailing newline. */
export function buildSecurityTxt(): string {
  return (
    [
      `Contact: mailto:${SECURITY_TXT.CONTACT_EMAIL}`,
      `Expires: ${SECURITY_TXT.EXPIRES}`,
      `Preferred-Languages: ${SECURITY_TXT.LANGUAGES}`,
      `Canonical: ${APP.URL}${SECURITY_TXT_PATH}`,
    ].join('\n') + '\n'
  );
}
