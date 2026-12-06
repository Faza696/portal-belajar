import Link from 'next/link';
import { notFound } from 'next/navigation';
import { ArrowLeft } from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { UasToolsHub } from '@/components/uas/uas-tools-hub';
import { normalPracticeCourse } from '@/config/sites';
import styles from '../uas.module.css';

export const metadata = {
  title: 'Alat Bantu UAS: Kurva Normal & Peta Pilih Uji',
  description: 'Simulator interaktif Kurva Normal & Tabel Z serta Peta Pilih Uji Statistik untuk persiapan UAS MSP.',
  openGraph: {
    title: 'Alat Bantu UAS: Kurva Normal & Peta Pilih Uji',
    description: 'Simulator interaktif Kurva Normal & Tabel Z serta Peta Pilih Uji Statistik untuk persiapan UAS MSP.',
  },
};

export default async function NormalPracticePage({
  searchParams,
}: {
  searchParams: Promise<{ alat?: string }>;
}) {
  if (!normalPracticeCourse) notFound();
  const { alat } = await searchParams;
  const defaultTab = alat === 'pilih-uji' ? 'wizard' : 'normal';

  return (
    <>
      <SiteHeader />
      <main id="konten-utama" className={`shell ${styles.page}`}>
        <Link className={styles.returnLink} href={`/uas#uas-${normalPracticeCourse.slug}`}>
          <ArrowLeft size={16} aria-hidden /> Kembali ke peta UAS
        </Link>
        <UasToolsHub defaultTab={defaultTab} />
      </main>
    </>
  );
}
