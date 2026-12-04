import { redirect } from 'next/navigation';
import { isAdmin } from '@/lib/server/admin-auth';
import { SITE, SITES } from '@/config/sites';
import { AdminDashboard } from '@/components/admin/Dashboard';
import { adminTabs } from '@/components/admin/tabs';

type Params = Record<string, string | string[] | undefined>;

export default async function AdminPage({ searchParams }: { searchParams: Promise<Params> }) {
  if (!await isAdmin()) redirect('/admin/login');
  const params = await searchParams;
  const tab = adminTabs.find(({ key }) => key === params.tab)?.key ?? 'pending';
  const query = typeof params.q === 'string' ? params.q.slice(0, 254) : '';
  const selected = params.site === 'statistika' || params.site === 'umum' ? params.site : SITE;
  const status = params.status === 'pending' || params.status === 'approved' || params.status === 'rejected' ? params.status : '';
  const rawPage = typeof params.page === 'string' ? Number(params.page) : 1;
  const page = Number.isSafeInteger(rawPage) && rawPage > 0 ? rawPage : 1;
  const configuredOrigin = selected === SITE ? process.env.NEXT_PUBLIC_SITE_URL
    : selected === 'umum' ? process.env.NEXT_PUBLIC_UMUM_URL : process.env.NEXT_PUBLIC_STATISTIKA_URL;
  let loginUrl: string | undefined;
  try {
    if (configuredOrigin) {
      const url = new URL('/masuk', configuredOrigin);
      if (url.protocol === 'https:' || url.protocol === 'http:') loginUrl = url.href;
    }
  } catch {
    // The WhatsApp message can still include the site name and code.
  }
  return <AdminDashboard key={JSON.stringify([selected, tab, query, status, page])} tab={tab}
    selected={selected} siteName={SITES[selected].name} loginUrl={loginUrl} query={query} status={status} page={page} />;
}
