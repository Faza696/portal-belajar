import Link from 'next/link';
import { ArrowRight, ListChecks } from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { site } from '@/config/sites';
import { getQuestions } from '@/lib/questions';
import styles from './practice.module.css';

export const metadata = { title: 'Bank soal' };

export default async function PracticeIndex() {
  const courses = await Promise.all(site.courses.map(async (course) => ({
    ...course, count: (await getQuestions(course.slug)).length,
  })));

  return <><SiteHeader /><main className={`shell ${styles.page}`}>
    <header className={styles.intro}>
      <h1>Bank soal</h1>
      <p>Pilih mata kuliah untuk membuka latihan dan pembahasannya.</p>
    </header>
    <ul className={styles.courses} aria-label="Mata kuliah">
      {courses.map((course) => <li className={styles.course} key={course.slug} data-color={course.color}>
        <span className={styles.courseIcon}><ListChecks size={21} aria-hidden /></span>
        <h2>{course.title}</h2>
        <p>{course.count ? `${course.count} soal tersedia` : 'Latihan belum tersedia'}</p>
        {course.count > 0 && <Link className={styles.courseLink} href={`/latihan/${course.slug}`} aria-label={`Mulai latihan ${course.title}`}>
          Mulai latihan <ArrowRight size={17} aria-hidden />
        </Link>}
      </li>)}
    </ul>
  </main></>;
}

