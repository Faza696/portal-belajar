import Link from 'next/link';
import { ArrowRight, Flame } from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { ReadingDashboard } from '@/components/ui/reading-progress';
import { getUasChapters } from '@/config/curriculum';
import { SITE, site } from '@/config/sites';
import { getMaterialSource } from '@/lib/source';
import { getQuestions } from '@/lib/questions';
import styles from '../learning-workspace.module.css';

export const metadata = { title: 'Dashboard belajar' };

export default async function Dashboard() {
  const pages = (await getMaterialSource()).getPages();
  const hasUas = site.courses.some((course) => getUasChapters(course.slug).length > 0);
  const courses = await Promise.all(site.courses.map(async (course) => ({
    ...course,
    pages: pages.filter((page) => page.slugs[0] === course.slug).map(({ url, data }) => ({ url, title: data.title })),
    hasQuestions: (await getQuestions(course.slug)).length > 0,
    uasChapters: getUasChapters(course.slug).length,
  })));

  return (
    <>
      <SiteHeader />
      <main className={`shell ${styles.workspace}`}>
        <header className={styles.dashboardIntro}>
          <p className={styles.kicker}>{site.name}</p>
          <h1>Dashboard belajar</h1>
          <p>Pilih mata kuliah, lanjutkan bacaan, atau langsung buka jalur cepat UAS.</p>
        </header>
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
        <ReadingDashboard courses={courses} site={SITE} />
      </main>
    </>
  );
}
