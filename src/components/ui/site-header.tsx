import Link from 'next/link';
import { BookOpen, Flame } from 'lucide-react';
import { getUasChapters } from '@/config/curriculum';
import { site } from '@/config/sites';
import { ThemeButton } from './theme-button';

export function SiteHeader() {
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
        <ThemeButton />
      </nav>
    </div>
  </header>;
}
