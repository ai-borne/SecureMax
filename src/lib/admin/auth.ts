/**
 * Shared admin authentication — single source for verifyAdmin().
 * Replaces duplicated auth checks across admin API routes.
 *
 * S3: the session token alone never grants admin. Every call re-reads the user
 * from the DB (role must still be admin and the email must still be ADMIN_EMAIL)
 * and admin access ends ADMIN_SESSION.MAX_AGE_SECONDS after sign-in.
 */

import { NextResponse } from 'next/server';
import { auth } from '@/lib/auth';
import { prisma } from '@/lib/prisma';
import { env } from '@/lib/env';
import { USER_ROLE } from '@/config/strings';
import { ADMIN_SESSION } from '@/config/security';
import { ADMIN_ERR } from '@/config/admin-strings';

export interface AdminSession {
  user: {
    id: string;
    email: string | null;
    role: string;
  };
}

function isFresh(authTime: number | null | undefined): boolean {
  if (typeof authTime !== 'number') return false; // token issued before S3
  return Math.floor(Date.now() / 1000) - authTime <= ADMIN_SESSION.MAX_AGE_SECONDS;
}

export async function verifyAdmin(): Promise<AdminSession | null> {
  const session = await auth();
  const user = session?.user;
  if (!user?.id || user.role !== USER_ROLE.ADMIN || !isFresh(user.authTime)) {
    return null;
  }
  // `users` has no RLS, so the plain client is enough (same as sign-in in lib/auth).
  const dbUser = await prisma.user.findUnique({
    where: { id: user.id },
    select: { role: true, email: true },
  });
  const adminEmail = env.ADMIN_EMAIL;
  if (dbUser?.role !== USER_ROLE.ADMIN || !adminEmail || dbUser.email !== adminEmail) {
    return null;
  }
  return session as AdminSession;
}

/** Returns a fresh 403 response on every call — never reuses a shared instance. */
export function forbiddenResponse(): NextResponse {
  return NextResponse.json({ error: ADMIN_ERR.FORBIDDEN }, { status: 403 });
}
