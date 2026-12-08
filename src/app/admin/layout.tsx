/**
 * Admin panel layout — enforces authentication + admin role before rendering.
 * Unauthenticated or non-admin users are redirected to the sign-in page.
 */

import { redirect } from 'next/navigation';
import { verifyAdmin } from '@/lib/admin/auth';
import { AdminNav } from './_components/AdminNav';
import { IdleLogout } from './_components/IdleLogout';

export default async function AdminLayout({ children }: { children: React.ReactNode }) {
  // S3: DB role + admin lifetime, not just the token role.
  if (!(await verifyAdmin())) {
    redirect('/auth/signin?callbackUrl=/admin');
  }

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-900">
      <AdminNav />
      <main className="max-w-7xl mx-auto p-4 md:p-6">{children}</main>
      <IdleLogout />
    </div>
  );
}
