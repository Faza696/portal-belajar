'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { Flame, Trophy } from 'lucide-react';

function isRouteActive(pathname: string, href: string) {
  return pathname === href || pathname.startsWith(`${href}/`);
}

export function HeaderNav({ hasUas }: { hasUas: boolean }) {
  const pathname = usePathname() ?? '';

  return (
    <nav aria-label="Navigasi utama">
      {hasUas && (
        <Link
          className="nav-uas"
          href="/uas"
          aria-current={isRouteActive(pathname, '/uas') ? 'page' : undefined}
        >
          <Flame size={15} aria-hidden /> Fokus UAS
        </Link>
      )}
      <Link
        href="/belajar"
        aria-current={isRouteActive(pathname, '/belajar') ? 'page' : undefined}
      >
        Belajar
      </Link>
      <Link
        href="/latihan"
        aria-current={isRouteActive(pathname, '/latihan') ? 'page' : undefined}
      >
        Latihan
      </Link>
      <Link
        href="/leaderboard"
        aria-current={isRouteActive(pathname, '/leaderboard') ? 'page' : undefined}
      >
        <Trophy size={15} aria-hidden /> Leaderboard
      </Link>
    </nav>
  );
}
