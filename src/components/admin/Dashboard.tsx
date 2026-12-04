'use client';

import { useCallback, useEffect, useState } from 'react';
import Link from 'next/link';
import { formatRupiah, SITES } from '@/config/sites';
import { api, message, statusLabel } from '@/components/commerce/api';
import type { Order } from '@/lib/server/db';
import { Logout } from './Account';
import { LicenseCard, ManualLicense, type LicenseView } from './Licenses';
import { OrderCard } from './Orders';
import { Settings } from './Settings';
import { adminTabs, type AdminTab } from './tabs';
import styles from './admin.module.css';

type Data = {
  product: { name: string };
  pendingCount: number;
  orders?: (Omit<Order, 'proof_path' | 'product_id'> & { proofUrl?: string })[];
  licenses?: LicenseView[];
  stats?: { pending: number; approved: number; rejected: number; revenue: number; recentBuyers: number };
  hasNext?: boolean;
};

function adminUrl(site: keyof typeof SITES, tab: AdminTab, query = '', status = '', page = 1) {
  const params = new URLSearchParams();
  params.set('site', site);
  if (tab !== 'pending') params.set('tab', tab);
  if (query) params.set('q', query);
  if (status) params.set('status', status);
  if (page > 1) params.set('page', String(page));
  return '/admin' + (params.size ? '?' + params : '');
}

export function AdminDashboard({ tab, selected, siteName, loginUrl, query, status, page }: {
  tab: AdminTab; selected: keyof typeof SITES; siteName: string; loginUrl?: string; query: string; status: string; page: number;
}) {
  const [data, setData] = useState<Data>();
  const [error, setError] = useState('');
  const [revision, setRevision] = useState(0);
  const reload = useCallback(() => setRevision((value) => value + 1), []);
  const markReviewed = useCallback(() => setData((current) => current && ({
    ...current, pendingCount: Math.max(0, current.pendingCount - 1),
  })), []);
  useEffect(() => {
    let active = true;
    const params = new URLSearchParams({ site: selected, tab, q: query, status, page: String(page) });
    api<Data>('/api/admin/dashboard?' + params).then((result) => {
      if (!active) return;
      setData(result);
      setError('');
    }).catch((problem) => {
      if (active) setError(message(problem));
    });
    return () => { active = false; };
  }, [selected, tab, query, status, page, revision]);

  const title = adminTabs.find((item) => item.key === tab)?.label;
  const orders = tab === 'pending' || tab === 'history';
  const stats = data?.stats;
  return <main className={styles.shell}>
    <header className={styles.header}>
      <p className={styles.site}>{siteName} · Admin</p>
      <Logout />
    </header>
    <nav aria-label="Pilih paket" className={styles.actions}>
      {(Object.keys(SITES) as (keyof typeof SITES)[]).map((key) => <Link
        key={key} prefetch={false} href={adminUrl(key, tab)} aria-current={key === selected ? 'true' : undefined}>
        {SITES[key].name}
      </Link>)}
    </nav>
    <nav className={styles.nav} aria-label="Menu admin">
      {adminTabs.map((item) => <Link key={item.key} href={adminUrl(selected, item.key)} prefetch={false} aria-current={tab === item.key ? 'page' : undefined}>
        {item.label}
        {item.key === 'pending' && data && <span className={styles.badge} aria-label={data.pendingCount + ' pesanan menunggu'}>{data.pendingCount}</span>}
      </Link>)}
    </nav>
    <h1>{title}</h1>
    {(tab === 'history' || tab === 'licenses') && <form className={styles.filters} action="/admin" method="get">
      <input type="hidden" name="tab" value={tab} />
      <input type="hidden" name="site" value={selected} />
      <label>{tab === 'history' ? 'Email atau nomor pesanan' : 'Email atau kode akses'}
        <input type="search" name="q" defaultValue={query} maxLength={254} autoComplete="off" />
      </label>
      {tab === 'history' && <label>Status
        <select name="status" defaultValue={status}>
          <option value="">Semua</option>
          {Object.entries(statusLabel).map(([value, label]) => <option key={value} value={value}>{label}</option>)}
        </select>
      </label>}
      <button type="submit">Cari</button>
    </form>}
    {!data && !error && (orders || tab === 'stats' || tab === 'licenses') && <p role="status">Memuat…</p>}
    {error && <div className={styles.card}>
      <p role="alert">{error}</p>
      <button type="button" onClick={reload}>Coba lagi</button>
    </div>}
    {data && orders && <div className={styles.list}>
      {data.orders?.length ? data.orders.map((order) => <OrderCard key={order.id} order={order}
        proofSrc={order.proofUrl} product={data.product.name} review={tab === 'pending'} reload={reload}
        onReviewed={markReviewed} siteName={siteName} loginUrl={loginUrl} />) : <p>{tab === 'pending' ? 'Tidak ada pesanan yang menunggu verifikasi.' : 'Tidak ada pesanan yang cocok.'}</p>}
    </div>}
    {data && tab === 'licenses' && <div className={styles.list}>
      {data.licenses?.length ? data.licenses.map((license) => <LicenseCard license={license} key={license.id} reload={reload} siteName={siteName} loginUrl={loginUrl} />) : <p>Tidak ada lisensi yang cocok.</p>}
    </div>}
    {(orders || tab === 'licenses') && data && (page > 1 || data.hasNext) && <nav aria-label="Halaman hasil" className={styles.actions}>
      {page > 1 && <Link prefetch={false} href={adminUrl(selected, tab, query, status, page - 1)}>Sebelumnya</Link>}
      <span>Halaman {page}</span>
      {data.hasNext && <Link prefetch={false} href={adminUrl(selected, tab, query, status, page + 1)}>Berikutnya</Link>}
    </nav>}
    {tab === 'manual' && <ManualLicense site={selected} />}
    {tab === 'settings' && <Settings site={selected} />}
    {tab === 'stats' && stats && <dl className={styles.metrics}>
      <div className={styles.card}><dt>Menunggu verifikasi</dt><dd>{stats.pending}</dd></div>
      <div className={styles.card}><dt>Disetujui</dt><dd>{stats.approved}</dd></div>
      <div className={styles.card}><dt>Ditolak</dt><dd>{stats.rejected}</dd></div>
      <div className={styles.card}><dt>Total pendapatan</dt><dd>{formatRupiah(stats.revenue)}</dd></div>
      <div className={styles.card}><dt>Pembeli 7 hari terakhir</dt><dd>{stats.recentBuyers}</dd></div>
    </dl>}
  </main>;
}
