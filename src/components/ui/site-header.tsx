import Link from 'next/link';
import { BookOpen, Flame } from 'lucide-react';
import { getUasChapters } from '@/config/curriculum';
import { site } from '@/config/sites';
import { ThemeButton } from './theme-button';
import { ProfileAvatarButton } from './profile-avatar-button';

export function SiteHeader({ variant = 'app' }: { variant?: 'app' | 'landing' }) {
  if (variant === 'landing') {
    return (
      <header className="masthead masthead-landing">
        <div className="shell head-inner">
          <Link className="brand" href="/">
            <span className="brand-mark" aria-hidden="true"><BookOpen size={18} /></span>
            <span translate="no">{site.name}</span>
          </Link>
          <nav aria-label="Navigasi beranda">
            <a className="nav-anchor-landing" href="#keunggulan">Keunggulan</a>
            <a className="nav-anchor-landing" href="#mata-kuliah">Mata Kuliah</a>
            <a className="nav-anchor-landing" href="#cara-beli">Cara Beli</a>
            <Link className="nav-learn-landing" href="/belajar">Belajar</Link>
            <Link className="nav-login-landing" href="/masuk">Masuk</Link>
            <Link className="nav-cta-landing" href="/beli">Beli Akses</Link>
            <ThemeButton />
          </nav>
        </div>
      </header>
    );
  }

  const hasUas = site.courses.some((course) => getUasChapters(course.slug).length > 0);
  return <header className="masthead">
    <div className="shell head-inner">
      <Link className="brand" href="/">
        <span className="brand-mark" aria-hidden><BookOpen size={18} /></span>
        <span>{site.name}</span>
      </Link>
      <nav aria-label="Navigasi utama">
        {hasUas && <Link className="nav-uas" href="/uas"><Flame size={15} aria-hidden /> Fokus UAS</Link>}
        <Link href="/belajar">Belajar</Link>
        <Link href="/latihan">Latihan</Link>
      </nav>
      <div className="head-actions">
        <ThemeButton />
        <span className="nav-divider" aria-hidden="true" />
        <ProfileAvatarButton />
      </div>
    </div>
  </header>;
}
