'use client';

/**
 * Public landing page header — no session, no auth knowledge.
 * Separate from AppHeader (which is for authenticated (app) routes).
 *
 * Client component (unavoidable): owns the mobile drawer open/close state so it
 * can reuse the presentational MobileNavDrawer (assertion #6). It passes its own
 * `items` (section jump links + Sign In — public, no track param) and holds no
 * auth logic itself.
 *
 * Responsibilities (SRP):
 * - Show brand logo linking to /
 * - Desktop: section jump links + inline "Sign In" link
 * - Mobile: hamburger → MobileNavDrawer with the same links
 */
import { useState } from 'react';
import Link from 'next/link';
import { Bars3Icon } from '@heroicons/react/24/outline';
import { APP, LANDING_NAV, NAV, NAV_DRAWER } from '@/config/strings';
import { LANDING_HEADER_STYLES as H } from '@/config/colors';
import { MobileNavDrawer, type NavDrawerItem } from '@/components/MobileNavDrawer';

const SECTION_LINKS = LANDING_NAV.ITEMS.map((item) => ({ label: item.label, href: `#${item.id}` }));

export function LandingHeader() {
  const [drawerOpen, setDrawerOpen] = useState(false);

  const items: NavDrawerItem[] = [
    ...SECTION_LINKS,
    { label: NAV.SIGN_IN, href: '/auth/signin', emphasis: true },
  ];

  return (
    <header className={H.header}>
      <div className={H.nav}>
        <Link href="/" className={H.logo}>
          {APP.NAME}
        </Link>

        {/* Desktop jump links + sign-in */}
        <nav aria-label={LANDING_NAV.ARIA_LABEL} className={H.navList}>
          {SECTION_LINKS.map((link) => (
            <a key={link.href} href={link.href} className={H.navLink}>
              {link.label}
            </a>
          ))}
          <Link href="/auth/signin" className={H.signInLink}>
            {NAV.SIGN_IN}
          </Link>
        </nav>

        {/* Mobile hamburger */}
        <button
          type="button"
          onClick={() => setDrawerOpen(true)}
          aria-label={NAV_DRAWER.OPEN}
          className={H.menuButton}
        >
          <Bars3Icon className="h-6 w-6" aria-hidden="true" />
        </button>
      </div>

      <MobileNavDrawer items={items} open={drawerOpen} onClose={() => setDrawerOpen(false)} />
    </header>
  );
}
