/**
 * Auth callback logic — pure functions, testable in isolation.
 * No next-auth imports here; these are injected into the NextAuth config.
 */

import { USER_ROLE, TRACK } from '@/config/strings';

export interface AuthUser {
  role?: string;
  track?: string;
  consentAt?: string | null;
}

export interface JWTToken {
  [key: string]: unknown;
  sub?: string;
  role?: string;
  track?: string;
  consentAt?: string | null;
  authTime?: number;
}

export interface SignInDbUser {
  id: string;
  role: string;
  track: string;
  consentAt: string | null;
}

export interface SessionUser {
  id: string;
  name?: string | null;
  email?: string | null;
  image?: string | null;
  role: string;
  track: string;
  consentAt: string | null;
  authTime: number | null;
}

/**
 * S3: the role a user gets on sign-in. ADMIN_EMAIL is the only source of admin,
 * so anyone else — including a former admin — is set back to user.
 */
export function signInRole(email: string, adminEmail: string): string {
  return !!adminEmail && email === adminEmail ? USER_ROLE.ADMIN : USER_ROLE.USER;
}

/** Token after OAuth sign-in: DB-sourced fields plus the sign-in time (S3). */
export function hydrateSignInToken(
  token: JWTToken,
  dbUser: SignInDbUser,
  nowSeconds: number,
): JWTToken {
  return {
    ...token,
    sub: dbUser.id,
    role: dbUser.role,
    track: dbUser.track,
    consentAt: dbUser.consentAt,
    authTime: nowSeconds,
  };
}

export function handleJwt(token: JWTToken, user?: AuthUser): JWTToken {
  if (user) {
    return {
      ...token,
      role: user.role ?? USER_ROLE.USER,
      track: user.track ?? TRACK.HNI,
      consentAt: user.consentAt ?? null,
    };
  }
  return token;
}

export function handleSession(sessionUser: SessionUser, token: JWTToken): SessionUser {
  return {
    ...sessionUser,
    id: token.sub ?? '',
    role: (token.role as string) ?? USER_ROLE.USER,
    track: (token.track as string) ?? TRACK.HNI,
    consentAt: (token.consentAt as string | null) ?? null,
    authTime: typeof token.authTime === 'number' ? token.authTime : null,
  };
}

export function isAuthorized(
  userRole: string | undefined,
  isLoggedIn: boolean,
  pathname: string,
): boolean {
  if (pathname.startsWith('/admin')) {
    return isLoggedIn && userRole === USER_ROLE.ADMIN;
  }
  if (pathname.startsWith('/questionnaire') || pathname.startsWith('/dashboard')) {
    return isLoggedIn;
  }
  return true;
}

export const PROTECTED_ROUTES = ['/admin/:path*', '/questionnaire/:path*', '/dashboard/:path*'];
