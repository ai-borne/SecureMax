/**
 * S17: decide whether a sign-in proves control of the email it claims.
 * Users are matched by email alone (src/lib/auth/index.ts), so an unverified email claim
 * would let someone sign in as an existing user, or as the admin.
 *
 * - Google: the `email_verified` claim must be exactly `true`.
 * - Microsoft Entra ID: the `email` claim is not verified by Microsoft (the "nOAuth" issue).
 *   Accept only when the optional claim `xms_edov` (email domain owner verified) is set, which
 *   must be added to the app registration (DEPLOY.md, "Microsoft Entra ID").
 * - Entra can never sign in as the admin: admin access comes from Google only, so a new
 *   provider is never linked to the admin account.
 * Pure function: no next-auth imports, testable in isolation.
 */

export const AUTH_PROVIDER = {
  GOOGLE: 'google',
  ENTRA: 'microsoft-entra-id',
} as const;

export interface TrustInput {
  provider: string | undefined;
  email: string | null | undefined;
  /** The OIDC claims Auth.js passes to the signIn callback. */
  profile: Record<string, unknown> | null | undefined;
  adminEmail: string;
}

/** Entra sends xms_edov as a boolean or as 1. Anything else is "not verified". */
function isDomainOwnerVerified(value: unknown): boolean {
  return value === true || value === 1;
}

export function isTrustedSignIn({ provider, email, profile, adminEmail }: TrustInput): boolean {
  if (!email || !profile) return false;

  if (provider === AUTH_PROVIDER.GOOGLE) {
    return profile.email_verified === true;
  }

  if (provider === AUTH_PROVIDER.ENTRA) {
    if (adminEmail && email.toLowerCase() === adminEmail.toLowerCase()) return false;
    return isDomainOwnerVerified(profile.xms_edov);
  }

  return false;
}
