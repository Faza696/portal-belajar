import type { Metadata } from 'next';
import { access } from 'node:fs/promises';
import { join } from 'node:path';
import { site, formatRupiah } from '@/config/sites';
import { PageFrame } from '@/components/commerce/PageFrame';
import { BuyForm } from '@/components/commerce/BuyForm';

export const metadata: Metadata = {
  title: 'Beli akses',
  description: 'Beli akses materi lengkap dan bank soal seluruh mata kuliah dengan pembayaran QRIS.',
  openGraph: { title: 'Beli akses', description: 'Akses materi lengkap dan bank soal seluruh mata kuliah dengan pembayaran QRIS.' },
};
export const dynamic = 'force-dynamic';

export default async function BuyPage() {
  const recipient = process.env.QRIS_RECIPIENT?.trim() ?? site.qrisRecipient;
  const testMode = process.env.QRIS_TEST_MODE === 'true' && process.env.EMAIL_MODE === 'log';
  const hasImage = await access(join(process.cwd(), 'public', site.qrisImage)).then(() => true, () => false);
  const qris = recipient && hasImage ? { recipient, image: site.qrisImage } : undefined;
  return <PageFrame title="Beli akses" description={site.name}>
    <BuyForm price={formatRupiah(site.price)} qris={qris} testMode={testMode} />
  </PageFrame>;
}
