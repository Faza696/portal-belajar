import Link from 'next/link';
import { notFound } from 'next/navigation';
import { ChevronRight } from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { BankSoal } from '@/components/latihan/BankSoal';
import { getChapterMeta, humanizeChapterSlug, type ExamScope } from '@/config/curriculum';
import { SITE, site } from '@/config/sites';
import { getQuestions } from '@/lib/questions';
import styles from '../../practice.module.css';

export default async function Practice({
  params,
  searchParams,
}: {
  params: Promise<{ matkul: string; bab?: string[] }>;
  searchParams: Promise<{ fokus?: string }>;
}) {
  const { matkul, bab } = await params;
  const { fokus } = await searchParams;
  const course = site.courses.find(({ slug }) => slug === matkul);
  if (!course || (bab && bab.length > 1)) notFound();

  const path = `/latihan/${course.slug}`;
  const selected = bab?.[0];
  const allQuestions = await getQuestions(course.slug);
  const questions = selected ? allQuestions.filter((question) => question.bab === selected) : allQuestions;
  if (selected && !questions.length) notFound();

  const chapters = new Map<string, { title: string; count: number; ujian?: ExamScope }>();
  for (const question of allQuestions) {
    const chapter = chapters.get(question.bab);
    if (chapter) {
      chapter.count += 1;
    } else {
      const meta = getChapterMeta(course.slug, question.bab);
      chapters.set(question.bab, {
        title: meta ? `Bab ${meta.number} · ${meta.title}` : humanizeChapterSlug(question.bab),
        count: 1,
        ujian: meta?.ujian ?? question.ujian,
      });
    }
  }

  const activeChapter = selected ? chapters.get(selected) : undefined;

  return <><SiteHeader /><main id="konten-utama" className={`shell ${styles.page}`} data-color={course.color}>
    <header className={styles.intro}>
      <nav className={styles.breadcrumb} aria-label="Jejak halaman">
        <Link href="/latihan">Bank soal</Link>
        {selected && <><ChevronRight size={15} aria-hidden /><Link href={path}>{course.title}</Link></>}
      </nav>
      <h1>{activeChapter ? activeChapter.title : course.title}</h1>
      <p>
        {activeChapter?.ujian === 'fondasi-uas' && <span className="fondasi-uas-pill">Fondasi UAS</span>}{' '}
        {activeChapter?.ujian === 'uas' && <span className="uas-pill" style={{ marginRight: '.55rem' }}>Fokus UAS</span>}
        {questions.length ? `${questions.length} soal tersedia` : 'Latihan belum tersedia'}
      </p>
    </header>
    {chapters.size > 0 && <nav className={styles.chapterNav} aria-label="Bab latihan">
      <p className={styles.chapterHeading}>Pilih bab</p>
      <ul className={styles.chapters}>
        <li><Link href={path} aria-current={selected ? undefined : 'page'}>Semua bab</Link></li>
        {Array.from(chapters, ([slug, chapter]) => <li key={slug}>
          <Link href={`${path}/${slug}`} aria-current={slug === selected ? 'page' : undefined}>
            {chapter.title}
            {chapter.ujian === 'fondasi-uas' && <em className="fondasi-uas-pill">Fondasi UAS</em>}
            {chapter.ujian === 'uas' && <em className={styles.uasTag}>UAS</em>}
            <span>{chapter.count} soal</span>
          </Link>
        </li>)}
      </ul>
    </nav>}
    {questions.length > 0 && <BankSoal soal={questions} site={SITE} defaultFokus={fokus} />}
  </main></>;
}
