import type { Metadata } from 'next';
import { PageFrame } from '@/components/commerce/PageFrame';
import { OrderStatus } from '@/components/commerce/OrderStatus';

export const metadata: Metadata = { title: 'Status pesanan', robots: { index: false } };

export default async function StatusPage({ searchParams }: { searchParams: Promise<{ order?: string }> }) {
  const { order } = await searchParams;
  return <PageFrame title="Status pesanan" description="Gunakan email dan nomor pesanan dari pengajuanmu.">
    <OrderStatus initialOrder={typeof order === 'string' ? order.slice(0, 30) : ''} />
  </PageFrame>;
}
