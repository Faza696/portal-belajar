import Link from 'next/link';
import { ArrowRight, BookOpen, CheckCircle2, Flame, Layers, ListChecks, Sparkles, Target } from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { LearningProfilePanel } from '@/components/ui/learning-profile-panel';
import { ReadingDashboard, type ChapterGroup, type CourseDashboardItem } from '@/components/ui/reading-progress';
import { getChapterMeta, getUasChapters, humanizeChapterSlug, resolveExamScope } from '@/config/curriculum';
import { normalPracticeCourse, SITE, site } from '@/config/sites';
import { getMaterialSource } from '@/lib/source';
import { getQuestions } from '@/lib/questions';
import styles from '../learning-workspace.module.css';

export const metadata = { title: 'Dashboard belajar' };

export default async function Dashboard() {
  const pages = (await getMaterialSource()).getPages();
  const hasUas = site.courses.some((course) => getUasChapters(course.slug).length > 0);

  const courses: CourseDashboardItem[] = await Promise.all(site.courses.map(async (course) => {
    const coursePages = pages.filter((page) => page.slugs[0] === course.slug);
    const questionCount = (await getQuestions(course.slug)).length;

    const grouped = new Map<string, typeof coursePages>();
    for (const lesson of coursePages) {
      const chapterSlug = lesson.slugs[2] ?? lesson.slugs[1] ?? '';
      const group = grouped.get(chapterSlug);
      if (group) group.push(lesson);
      else grouped.set(chapterSlug, [lesson]);
    }

    const chapters: ChapterGroup[] = [...grouped.entries()]
      .map(([chapterSlug, lessons]) => {
        const meta = getChapterMeta(course.slug, chapterSlug);
        const parsedNum = Number.parseInt(chapterSlug, 10);
        const number = meta?.number ?? (Number.isInteger(parsedNum) && parsedNum > 0 ? parsedNum : undefined);
        const sortedLessons = [...lessons].sort((a, b) => (a.data.urutan ?? 999) - (b.data.urutan ?? 999));
        return {
          slug: chapterSlug,
          number,
          title: meta ? meta.title : humanizeChapterSlug(chapterSlug).replace(/^Bab \d+\s*·\s*/, ''),
          ujian: meta?.ujian ?? sortedLessons[0]?.data.ujian,
          lessons: sortedLessons.map((lesson) => ({
            title: lesson.data.title,
            url: lesson.url,
            urutan: lesson.data.urutan,
            estimasiMenit: lesson.data.estimasi_menit,
            ujian: resolveExamScope(meta?.ujian, lesson.data.ujian),
          })),
        };
      })
      .sort((a, b) => (a.number ?? 999) - (b.number ?? 999));

    const orderedPages = chapters.flatMap((chapter) => chapter.lessons);

    return {
      ...course,
      pages: orderedPages,
      chapters,
      hasQuestions: questionCount > 0,
      questionCount,
      uasChapters: getUasChapters(course.slug).length,
    };
  }));

  const totalSubbab = courses.reduce((sum, c) => sum + c.pages.length, 0);
  const totalQuestions = courses.reduce((sum, c) => sum + (c.questionCount ?? 0), 0);

  return (
    <>
      <SiteHeader />
      <main className={`shell ${styles.workspace}`}>
        <section className={styles.dashboardHero} aria-labelledby="dash-title">
          <div className={styles.heroGlow} aria-hidden />
          <div className={styles.dashboardHeroText}>
            <span className={styles.heroBadge}><Sparkles size={14} aria-hidden /> {site.name}</span>
            <h1 id="dash-title">Dashboard belajar</h1>
            <p>Pilih mata kuliah, pantau progres tiap bab, dan lanjutkan bacaan atau latihan tepat dari titik terakhir.</p>
            <div className={styles.actionRow}>
              {courses[0]?.pages[0] && (
                <Link className={`action warm ${styles.button}`} href={courses[0].pages[0].url}>
                  Mulai belajar <ArrowRight size={16} aria-hidden />
                </Link>
              )}
              {hasUas && (
                <Link className={styles.heroGhostBtn} href="/uas">
                  <Flame size={15} aria-hidden /> Jalur Cepat UAS
                </Link>
              )}
            </div>
          </div>
          <div className={styles.heroMiniStats}>
            <div className={styles.heroMiniStat}>
              <BookOpen size={18} aria-hidden />
              <strong>{totalSubbab}</strong>
              <span>Subbab siap baca</span>
            </div>
            <div className={styles.heroMiniStat}>
              <ListChecks size={18} aria-hidden />
              <strong>{totalQuestions}</strong>
              <span>Soal latihan</span>
            </div>
          </div>
        </section>

        {hasUas && (
          <section className={styles.uasBanner} aria-labelledby="dash-uas">
            <div>
              <p className="uas-pill"><Flame size={14} aria-hidden /> Jalur Cepat UAS</p>
              <h2 id="dash-uas">Langsung ke materi yang keluar di UAS</h2>
              <p>Lihat bab sesudah UTS per mata kuliah dan kerjakan soal latihan bertanda Fokus UAS.</p>
            </div>
            <Link className="action primary" href="/uas">Buka Peta UAS <ArrowRight size={16} aria-hidden /></Link>
          </section>
        )}

        {normalPracticeCourse && (
          <section className={styles.section} aria-labelledby="dash-peta-uas-msp">
            <div className={styles.sectionHeader}>
              <div>
                <p className="uas-pill"><Target size={14} aria-hidden /> Peta Belajar UAS</p>
                <h2 id="dash-peta-uas-msp">Peta Belajar UAS (Berdasarkan Pola UTS)</h2>
                <p className={styles.sectionSub}>Berdasarkan naskah UTS MSP dari dosen pengampu: materi yang sudah keluar di UTS, konsep UTS yang tetap menjadi fondasi UAS, dan prioritas utama belajar UAS.</p>
              </div>
              <Link className={styles.textLink} href={`/uas#uas-${normalPracticeCourse.slug}`}>Lihat bab UAS MSP <ArrowRight size={16} aria-hidden /></Link>
            </div>
            <div className={styles.examMapGrid}>
              <article className={styles.examMapCard}>
                <h3><CheckCircle2 size={17} aria-hidden /> Sudah keluar di UTS</h3>
                <ul>
                  <li>Variabel acak diskrit vs kontinu</li>
                  <li>Kovariansi dan portofolio</li>
                  <li>Binomial</li>
                  <li>Poisson</li>
                  <li>Hipergeometrik (termasuk faktor koreksi populasi terbatas)</li>
                  <li>Normal, Z-score, dan invers normal</li>
                  <li>QQ-Plot</li>
                  <li>Seragam kontinu</li>
                  <li>Eksponensial</li>
                </ul>
              </article>
              <article className={styles.examMapCard}>
                <h3><Layers size={17} aria-hidden /> Fondasi UTS yang wajib dikuasai untuk UAS</h3>
                <ul>
                  <li>Transformasi Z-score dan cara membaca Tabel Z</li>
                  <li>Kovariansi (fondasi korelasi dan regresi)</li>
                  <li>Konsep variabel acak dan sampel</li>
                </ul>
                <Link className={styles.textLink} href="/uas/tabel-z">Berlatih membaca Tabel Z <ArrowRight size={16} aria-hidden /></Link>
              </article>
              <article className={styles.examMapCard}>
                <h3><Flame size={17} aria-hidden /> Prioritas utama UAS</h3>
                <ul>
                  <li>Distribusi sampling dan teorema limit pusat (CLT)</li>
                  <li>Estimasi interval kepercayaan</li>
                  <li>Uji hipotesis 1 dan 2 populasi</li>
                  <li>Uji Chi-Square dan proporsi</li>
                  <li>ANOVA</li>
                  <li>Regresi dan korelasi</li>
                </ul>
              </article>
            </div>
          </section>
        )}

        <LearningProfilePanel site={SITE} />
        <ReadingDashboard courses={courses} site={SITE} />
      </main>
    </>
  );
}
