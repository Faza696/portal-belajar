'use client';

import Link from 'next/link';
import { SiteHeader } from '@/components/ui/site-header';

export default function ErrorPage({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <>
      <SiteHeader />
      <main className="shell">
        <div className="page-intro">
          <h1>Terjadi kesalahan</h1>
          <p>Halaman ini gagal dimuat. Coba muat ulang, atau kembali ke dashboard belajar.</p>
          <button className="action primary" type="button" onClick={reset}>Muat ulang halaman</button>
          <Link className="action" href="/belajar">Kembali ke dashboard</Link>
        </div>
      </main>
    </>
  );
}
