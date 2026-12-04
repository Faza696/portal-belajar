import type { Metadata } from 'next';
import { site } from '@/config/sites';
import { PageFrame } from '@/components/commerce/PageFrame';
import { AccessForm } from '@/components/commerce/AccessForm';

export const metadata: Metadata = { title: 'Masuk', robots: { index: false } };

export default async function LoginPage({ searchParams }: { searchParams: Promise<{ email?: string; next?: string; alasan?: string }> }) {
  const { email, next, alasan } = await searchParams;
  const ownerPhone = process.env.OWNER_WHATSAPP;
  const description = alasan === 'dicabut'
    ? 'Sesi di perangkat ini sudah tidak berlaku. Masuk lagi dengan email pembelian dan kode akses. Hubungi admin jika akses masih terkendala.'
    : 'Gunakan email pembelian dan kode akses yang kamu terima. Setiap kode berlaku untuk satu perangkat.';
  return <PageFrame title="Masuk" description={description}>
    <AccessForm initialEmail={typeof email === 'string' ? email.slice(0, 254) : ''} next={typeof next === 'string' ? next.slice(0, 2048) : undefined} prefix={site.codePrefix} support={ownerPhone && /^62\d{8,13}$/.test(ownerPhone) ? `https://wa.me/${ownerPhone}` : undefined} />
  </PageFrame>;
}
