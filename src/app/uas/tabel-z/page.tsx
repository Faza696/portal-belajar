import Link from 'next/link';
import { notFound } from 'next/navigation';
import { ArrowLeft } from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { UasNormalTool } from '@/components/uas/uas-normal-tool';
import { normalPracticeCourse } from '@/config/sites';
import styles from '../uas.module.css';

export const metadata = {
  title: 'Latihan kurva normal dan Tabel Z',
  description: 'Latihan membaca kurva normal dan Tabel Z dengan pembahasan langkah demi langkah.',
  openGraph: { title: 'Latihan kurva normal dan Tabel Z', description: 'Latihan membaca kurva normal dan Tabel Z dengan pembahasan langkah demi langkah.' },
};

export default function NormalPracticePage() {
  if (!normalPracticeCourse) notFound();

  return (
    <>
      <SiteHeader />
      <main id="konten-utama" className={`shell ${styles.page}`}>
        <Link className={styles.returnLink} href={`/uas#uas-${normalPracticeCourse.slug}`}>
          <ArrowLeft size={16} aria-hidden /> Kembali ke peta UAS
        </Link>
        <UasNormalTool />
      </main>
    </>
  );
}
