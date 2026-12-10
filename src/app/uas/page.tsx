import Link from 'next/link';
import { ArrowRight, BookOpen, CheckCircle2, Flame, Lock, Sparkles } from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { UasToolsHub } from '@/components/uas/uas-tools-hub';
import { getUasChapters } from '@/config/curriculum';
import { formatRupiah, normalPracticeCourse, site } from '@/config/sites';
import { getQuestions } from '@/lib/questions';
import { getAuthorizedMaterialSource, getMaterialSource } from '@/lib/source';
import styles from './uas.module.css';

const uasDescription = normalPracticeCourse
  ? 'Peta materi sesudah UTS, simulator kurva normal, dan latihan soal UAS untuk seluruh mata kuliah.'
  : 'Peta materi sesudah UTS dan latihan soal UAS untuk seluruh mata kuliah.';

export const metadata = {
  title: 'Jalur Cepat UAS',
  description: uasDescription,
  openGraph: {
    type: 'website',
    title: 'Jalur Cepat UAS',
    description: uasDescription,
  },
};

export default async function UasHubPage() {
  const authorized = Boolean(await getAuthorizedMaterialSource());
  const materialSource = await getMaterialSource();
  const allPages = materialSource.getPages();
  const price = formatRupiah(site.price);

  const courses = await Promise.all(
    site.courses.map(async (course) => {
      const uasChapters = getUasChapters(course.slug);
      const uasChapterSlugs = new Set(uasChapters.map((chapter) => chapter.slug));
      const coursePages = allPages.filter((page) => page.slugs[0] === course.slug);
      const questions = await getQuestions(course.slug);
      const uasQuestions = questions.filter((q) => q.ujian === 'uas');
      const pastExamCount = uasQuestions.filter((q) => /\buas\b/i.test(q.sumber)).length;
      const extraUasPages = coursePages
        .filter((page) => !uasChapterSlugs.has(page.slugs[2] ?? '') && page.data.ujian === 'uas')
        .sort((a, b) => (Number.parseInt(a.slugs[2] ?? '', 10) || 999) - (Number.parseInt(b.slugs[2] ?? '', 10) || 999) || (a.data.urutan ?? 999) - (b.data.urutan ?? 999));

      return {
        ...course,
        uasChapters: uasChapters.map((chapter) => ({
          ...chapter,
          lessons: coursePages
            .filter((page) => page.slugs[2] === chapter.slug)
            .sort((a, b) => (a.data.urutan ?? 999) - (b.data.urutan ?? 999)),
          questionCount: uasQuestions.filter((q) => q.bab === chapter.slug).length,
        })),
        extraUasPages,
        uasQuestionCount: uasQuestions.length,
        foundationCount: questions.filter((question) => question.ujian === 'fondasi-uas').length,
        pastExamCount,
      };
    }),
  );

  const activeCourses = courses.filter((course) => course.uasChapters.length > 0);

  return (
    <>
      <SiteHeader />
      <main id="konten-utama" className={`shell ${styles.page}`}>
        <section className={styles.hero} aria-labelledby="uas-title">
          <div className={styles.heroGlow} aria-hidden />
          <div className={styles.heroContent}>
            <span className={styles.kicker}><Flame size={14} aria-hidden /> Jalur Cepat UAS</span>
            <h1 id="uas-title">Fokus Materi Sesudah UTS</h1>
            <p className={styles.lead}>
              Seluruh bab dari awal semester tetap tersedia lengkap, sedangkan halaman ini mengumpulkan bab yang diujikan di UAS beserta arsip soal UAS tahun lalu agar kamu bisa langsung belajar ke sasaran.
            </p>
          </div>
          <aside className={styles.accessCard}>
            {authorized ? (
              <>
                <span className={styles.accessBadge}><Sparkles size={13} aria-hidden /> Akses penuh aktif</span>
                <h2>Semua materi UAS terbuka</h2>
                <p>Semua subbab UAS yang sudah terbit dan latihan arsip UAS bisa langsung kamu buka.</p>
                <div className={styles.actions}>
                  <Link className="action primary" href="/belajar">Dashboard belajar <ArrowRight size={16} aria-hidden /></Link>
                  <Link className="action" href="/latihan">Semua latihan</Link>
                </div>
              </>
            ) : (
              <>
                <span className={styles.accessBadge}><Flame size={13} aria-hidden /> Paket lengkap UAS</span>
                <h2>Buka seluruh materi &amp; soal UAS</h2>
                <p>Aktifkan akses {site.name} ({price}) untuk membuka pembahasan langkah demi langkah dan soal arsip UAS.</p>
                <div className={styles.actions}>
                  <Link className="action warm" href="/beli">Beli akses {price} <ArrowRight size={16} aria-hidden /></Link>
                  <Link className="action" href="/masuk">Punya kode? Masuk</Link>
                </div>
              </>
            )}
          </aside>
        </section>

        {activeCourses.length === 0 ? (
          <div className={styles.emptyState}>
            <h2>Peta UAS belum tersedia</h2>
            <p>Materi UAS untuk {site.name} akan muncul di halaman ini setelah silabusnya diunggah.</p>
          </div>
        ) : (
          activeCourses.map((course) => (
            <section key={course.slug} className={styles.courseSection} data-color={course.color} aria-labelledby={`uas-${course.slug}`}>
              <header className={styles.courseHead}>
                <div className={styles.courseTitleRow}>
                  <span className={styles.iconTile}><BookOpen size={20} aria-hidden /></span>
                  <div>
                    <h2 id={`uas-${course.slug}`}>{course.title}</h2>
                    <p className={styles.courseMeta}>
                      {course.uasChapters.length} bab UAS · {course.uasQuestionCount} soal latihan UAS
                      {course.pastExamCount > 0 ? ` (${course.pastExamCount} adaptasi arsip UAS)` : ''}
                    </p>
                  </div>
                </div>
                <div className={styles.courseActions}>
                  {course.slug === normalPracticeCourse?.slug && (
                    <>
                      <Link className="action" href="/uas/tabel-z">Simulator Tabel Z <ArrowRight size={16} aria-hidden /></Link>
                      <Link className="action" href="/uas/tabel-z?alat=pilih-uji">Peta Pilih Uji</Link>
                    </>
                  )}
                  {course.extraUasPages.map((lesson) => (
                    <Link key={lesson.url} className="action" href={lesson.url}>
                      {lesson.data.title} <ArrowRight size={15} aria-hidden />
                    </Link>
                  ))}
                  {course.foundationCount > 0 && (
                    <Link className="action" href={`/latihan/${course.slug}?fokus=fondasi-uas`}>Latihan Fondasi UAS ({course.foundationCount})</Link>
                  )}
                  {course.uasQuestionCount > 0 && (
                    <Link className="action primary" href={`/latihan/${course.slug}?fokus=uas`}>
                      Latihan UAS {course.title} <ArrowRight size={16} aria-hidden />
                    </Link>
                  )}
                </div>
              </header>

              <div className={styles.chapterGrid}>
                {course.uasChapters.map((chapter) => (
                  <article key={chapter.slug} className={styles.chapterCard}>
                    <div className={styles.chapterTop}>
                      <span className={styles.chapterNum}>Bab {chapter.number}</span>
                      <div className={styles.chapterPills}>
                        {chapter.lessons.length > 0 && (
                          <span className={styles.readyPill}>{chapter.lessons.length} subbab siap</span>
                        )}
                        <span className="uas-pill"><Flame size={11} aria-hidden /> Fokus UAS</span>
                      </div>
                    </div>
                    <h3>{chapter.title}</h3>
                    {chapter.uasTopics && <p className={styles.topics}>{chapter.uasTopics}</p>}

                    {chapter.lessons.length > 0 ? (
                      <ul className={styles.lessonList}>
                        {chapter.lessons.map((lesson) => (
                          <li key={lesson.url}>
                            <Link href={lesson.url}>
                              <span className={styles.lessonDot} aria-hidden><CheckCircle2 size={14} /></span>
                              <span>{lesson.data.urutan ? `${chapter.number}.${lesson.data.urutan} ` : ''}{lesson.data.title}</span>
                              <ArrowRight size={14} className={styles.lessonArrow} aria-hidden />
                            </Link>
                          </li>
                        ))}
                      </ul>
                    ) : (
                      <p className={styles.statusNote}>
                        {authorized ? 'Subbab sedang disiapkan dalam antrean produksi UAS.' : <><Lock size={13} aria-hidden style={{ display: 'inline', verticalAlign: '-2px', marginRight: '4px' }} />Masuk untuk membuka subbab bab ini, atau pantau produksi UAS terbaru.</>}
                      </p>
                    )}
                  </article>
                ))}
              </div>
            </section>
          ))
        )}
        {normalPracticeCourse && (
          <section id="simulator-kurva-normal" className={styles.simulatorSection} aria-label="Alat bantu interaktif UAS MSP">
            <UasToolsHub embedded />
          </section>
        )}
      </main>
    </>
  );
}
