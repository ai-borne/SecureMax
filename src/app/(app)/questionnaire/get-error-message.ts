import { CAPTCHA, LIMITS_ERR, QUESTIONNAIRE } from '@/config/strings';

/** Server messages the user can act on; anything else stays generic in production. */
const USER_SAFE_ERRORS: readonly string[] = [CAPTCHA.FAILED, LIMITS_ERR.SESSION_CAP_REACHED];

export function getErrorMessage(err: unknown): string {
  if (err instanceof Error && USER_SAFE_ERRORS.includes(err.message)) return err.message;
  if (process.env.NODE_ENV === 'development') {
    if (err instanceof Error) return err.message;
    if (typeof err === 'string') return err;
  }
  return QUESTIONNAIRE.GENERIC_ERROR;
}
