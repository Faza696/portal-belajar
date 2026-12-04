import Link from 'next/link';
import { SiteHeader } from '@/components/ui/site-header';

export default function NotFound() {
  return <><SiteHeader /><main className="shell"><div className="page-intro"><h1>Halaman tidak ditemukan</h1><Link className="action primary" href="/belajar">Kembali ke dashboard</Link></div></main></>;
}
