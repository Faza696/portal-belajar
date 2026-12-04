import Link from 'next/link';
import { ArrowRight, ArrowUpRight, BookOpen, BookOpenText, ChevronDown, ClipboardList, Flame, Mail, QrCode, Upload } from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { getChapterMeta, getUasChapters } from '@/config/curriculum';
import { formatRupiah, site } from '@/config/sites';
import { getQuestions } from '@/lib/questions';
import { source } from '@/lib/source';
import styles from './learning-workspace.module.css';

export default async function Home() {
  const pages = source.getPages();
  const first = pages[0];
  const hasUas = site.courses.some((course) => getUasChapters(course.slug).length > 0);
  const courses = await Promise.all(site.courses.map(async (course) => ({
    ...course,
    pages: pages.filter((page) => page.slugs[0] === course.slug),
    questionCount: (await getQuestions(course.slug, { publicOnly: true })).length,
    uasCount: getUasChapters(course.slug).length,
  })));
  const chapters = (lessons: typeof pages) => {
    const grouped = new Map<string, typeof pages>();
    for (const lesson of lessons) {
      const chapter = lesson.slugs[1] ?? '';
      const group = grouped.get(chapter);
      if (group) group.push(lesson);
      else grouped.set(chapter, [lesson]);
    }
    return grouped;
  };
  const price = formatRupiah(site.price);

  return (
    <>
      <SiteHeader />
      <main className={`shell ${styles.workspace}`}>
        <section className={styles.hero} aria-labelledby="portal-title">
          <div className={styles.heroText}>
            <p className={styles.kicker}>Materi kuliah &amp; persiapan UAS</p>
            <h1 id="portal-title">{site.name}</h1>
            <p className={styles.heroDescription}>Pahami konsep dengan bahasa yang masuk akal, ikuti hitungan baris demi baris tanpa melompat, lalu uji diri dengan soal latihan dan arsip UAS.</p>
            <div className={styles.actionRow}>
              <Link className={`action primary ${styles.button}`} href={first?.url ?? '/belajar'}>Coba gratis <ArrowRight size={17} aria-hidden /></Link>
              {hasUas && <Link className={`action ${styles.button}`} href="/uas"><Flame size={16} aria-hidden /> Jalur Cepat UAS</Link>}
              <a className={`action ${styles.button}`} href="#cara-beli">Beli akses {price}</a>
            </div>
          </div>
          {first && <aside className={styles.preview}>
            <div className={styles.previewHeader}><BookOpenText size={21} aria-hidden /> <span>Contoh gratis</span></div>
            <div>
              <h2 className={styles.previewTitle}>{first.data.title}</h2>
              {first.data.description && <p className={styles.previewDescription}>{first.data.description}</p>}
            </div>
            <div className={styles.previewLinks}>
              <Link href={first.url}>Baca materi <ArrowUpRight size={16} aria-hidden /></Link>
              <Link href={`/latihan/${first.slugs[0]}`}>Lihat latihan <ArrowUpRight size={16} aria-hidden /></Link>
              {hasUas && <Link href="/uas">Peta materi UAS <ArrowUpRight size={16} aria-hidden /></Link>}
            </div>
          </aside>}
        </section>

        {hasUas && (
          <section className={styles.uasBanner} aria-labelledby="uas-shortcut">
            <div>
              <p className="uas-pill"><Flame size={14} aria-hidden /> Fokus UAS</p>
              <h2 id="uas-shortcut">Sedang mengejar materi UAS?</h2>
              <p>Lihat langsung daftar bab sesudah UTS (Aljabar Linier mulai Ruang Vektor, Kalkulus Bab 6–8, MSP Bab 8–13) beserta arsip soal UAS tahun lalu.</p>
            </div>
            <Link className="action primary" href="/uas">Buka Peta UAS <ArrowRight size={16} aria-hidden /></Link>
          </section>
        )}

        <section className={styles.section} aria-labelledby="matkul">
          <header className={styles.sectionHeader}>
            <h2 id="matkul">Mata kuliah</h2>
            <Link className={styles.textLink} href="/belajar">Dashboard belajar <ArrowRight size={16} aria-hidden /></Link>
          </header>
          <div className={styles.courseGrid}>
            {courses.map((course) => (
              <article key={course.slug} className={styles.course} data-color={course.color}>
                <div className={styles.courseCardTop}>
                  <div className={styles.iconTile}><BookOpen size={21} aria-hidden /></div>
                  {course.uasCount > 0 && <span className="uas-pill">{course.uasCount} bab UAS</span>}
                </div>
                <h3>{course.title}</h3>
                {course.pages.length || course.questionCount ? (
                  <p>{chapters(course.pages).size} bab contoh · {course.pages.length} subbab gratis · {course.questionCount} soal gratis</p>
                ) : <p>Materi contoh belum tersedia.</p>}
                {course.pages[0] && <Link className={styles.textLink} href={course.pages[0].url}>Buka materi <ArrowRight size={16} aria-hidden /></Link>}
              </article>
            ))}
          </div>
        </section>

        {courses.some((course) => course.pages.length > 0) && (
          <section className={styles.index} aria-labelledby="daftar-materi">
            <header className={styles.indexIntro}>
              <h2 id="daftar-materi">Daftar materi gratis</h2>
              <p>Buka daftar subbab contoh yang bisa dibaca tanpa login.</p>
            </header>
            <div className={styles.detailsList}>
              {courses.filter((course) => course.pages.length > 0).map((course) => (
                <details key={course.slug} data-color={course.color}>
                  <summary><span className={styles.courseDot} /> {course.title}<ChevronDown size={19} aria-hidden /></summary>
                  {[...chapters(course.pages)].map(([chapter, lessons]) => {
                    const meta = getChapterMeta(course.slug, chapter);
                    const heading = meta ? `Bab ${meta.number} · ${meta.title}` : `Bab ${Number.parseInt(chapter, 10) || chapter}`;
                    return (
                      <div key={chapter} className={styles.chapter}>
                        <h3>{heading}</h3>
                        <ul>{lessons.map((lesson) => <li key={lesson.url}><Link href={lesson.url}>{lesson.data.title}</Link></li>)}</ul>
                      </div>
                    );
                  })}
                </details>
              ))}
            </div>
          </section>
        )}

        <section className={styles.section} id="cara-beli" aria-labelledby="beli-title">
          <header className={styles.sectionHeader}>
            <h2 id="beli-title">Cara beli akses</h2>
            <Link className={styles.textLink} href="/beli">Beli akses {price} <ArrowRight size={16} aria-hidden /></Link>
          </header>
          <ol className={styles.steps}>
            <li><QrCode size={22} aria-hidden /><span><strong>Bayar lewat QRIS</strong><br />Simpan bukti pembayaran.</span></li>
            <li><Upload size={22} aria-hidden /><span><strong>Unggah bukti</strong><br />Admin memeriksa pembayaranmu.</span></li>
            <li><Mail size={22} aria-hidden /><span><strong>Masuk dengan kode</strong><br />Gunakan kode yang dikirim ke email.</span></li>
          </ol>
        </section>

        <section className={styles.index} aria-labelledby="faq-title">
          <h2 id="faq-title">Pertanyaan umum</h2>
          <div className={styles.detailsList}>
            <details>
              <summary><ClipboardList size={19} aria-hidden /> Bisakah saya mencoba secara gratis?<ChevronDown size={19} aria-hidden /></summary>
              <p>Ya. Buka materi dan latihan contoh langsung dari halaman ini.</p>
            </details>
          </div>
        </section>
      </main>
      <footer className="site-footer"><div className={`shell ${styles.footer}`}><span>{site.name}</span><Link href="/ketentuan">Ketentuan akses</Link></div></footer>
    </>
  );
}
