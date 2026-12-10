import type { MetadataRoute } from 'next';
import { normalPracticeCourse } from '@/config/sites';
import { source } from '@/lib/source';

function siteOrigin(): string | undefined {
  if (process.env.NEXT_PUBLIC_SITE_URL) return process.env.NEXT_PUBLIC_SITE_URL.replace(/\/$/, '');
  if (process.env.VERCEL_PROJECT_PRODUCTION_URL) return `https://${process.env.VERCEL_PROJECT_PRODUCTION_URL}`;
  return undefined;
}

export default function sitemap(): MetadataRoute.Sitemap {
  const origin = siteOrigin();
  if (!origin) return [];

  // /uas/tabel-z hanya ada di Ruang Statistika (di umum rutenya notFound).
  const publicRoutes = ['/', '/belajar', '/latihan', '/uas', ...(normalPracticeCourse ? ['/uas/tabel-z'] : []), '/beli', '/leaderboard', '/ketentuan'];
  // source only exposes free (gratis) lessons, so paid material never leaks here.
  const lessonRoutes = source.getPages().map((page) => page.url);

  return [...publicRoutes, ...lessonRoutes].map((path) => ({ url: `${origin}${path}` }));
}
