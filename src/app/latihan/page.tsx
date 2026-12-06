import Link from 'next/link';
import { ArrowRight, Flame, ListChecks } from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { getUasChapters } from '@/config/curriculum';
import { site } from '@/config/sites';
import { getQuestions } from '@/lib/questions';
import styles from './practice.module.css';

export const metadata = {
  title: 'Bank soal',
  description: 'Bank soal pilihan ganda dengan pembahasan langkah demi langkah untuk seluruh mata kuliah.',
  openGraph: { title: 'Bank soal', description: 'Latihan soal dengan pembahasan langkah demi langkah untuk seluruh mata kuliah.' },
};

export default async function PracticeIndex() {
  const courses = await Promise.all(site.courses.map(async (course) => {
    const questions = await getQuestions(course.slug);
    return {
      ...course,
      count: questions.length,
      foundationCount: questions.filter((q) => q.ujian === 'fondasi-uas').length,
      uasCount: questions.filter((q) => q.ujian === 'uas').length,
      hasUasChapters: getUasChapters(course.slug).length > 0,
    };
  }));
  const totalQuestions = courses.reduce((sum, c) => sum + c.count, 0);

  return <><SiteHeader /><main id="konten-utama" className={`shell ${styles.page}`}>
    <header className={styles.heroBanner}>
      <div>
        <span className={styles.heroPill}><ListChecks size={14} aria-hidden /> Latihan Terverifikasi</span>
        <h1>Bank soal {site.name}</h1>
        <p>Uji pemahamanmu per bab dengan pemeriksaan otomatis, petunjuk bertahap, dan pembahasan langkah demi langkah.</p>
      </div>
      <div className={styles.heroStat}>
        <strong>{totalQuestions}</strong>
        <span>soal tersedia lintas mata kuliah</span>
      </div>
    </header>
    <ul className={styles.courses} aria-label="Mata kuliah">
      {courses.map((course) => <li className={styles.course} key={course.slug} data-color={course.color}>
        <div className={styles.courseTop}>
          <span className={styles.courseIcon}><ListChecks size={21} aria-hidden /></span>
          {course.foundationCount > 0 && <Link href={`/latihan/${course.slug}?fokus=fondasi-uas`} className="fondasi-uas-pill">{course.foundationCount} soal Fondasi UAS</Link>}
          {course.uasCount > 0 && <span className="uas-pill"><Flame size={12} aria-hidden /> {course.uasCount} soal UAS</span>}
        </div>
        <h2>{course.title}</h2>
        <p>{course.count ? `${course.count} soal siap dikerjakan` : 'Latihan belum tersedia'}</p>
        {course.count > 0 && <Link className={styles.courseLink} href={`/latihan/${course.slug}`} aria-label={`Mulai latihan ${course.title}`}>
          Mulai latihan <ArrowRight size={16} aria-hidden />
        </Link>}
      </li>)}
    </ul>
  </main></>;
}
