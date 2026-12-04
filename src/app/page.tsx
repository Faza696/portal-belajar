import Link from 'next/link';
import {
  ArrowRight, ArrowUpRight, BookOpen, BookOpenText, CheckCircle2,
  ChevronDown, ClipboardList, Flame, GraduationCap, ListChecks,
  Mail, QrCode, Sparkles, Upload,
} from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { CourseSyllabusExplorer, type ChapterGroup, type CourseDashboardItem } from '@/components/ui/reading-progress';
import { getChapterMeta, getUasChapters, humanizeChapterSlug } from '@/config/curriculum';
import { formatRupiah, SITE, site } from '@/config/sites';
import { getQuestions } from '@/lib/questions';
import { source } from '@/lib/source';
import styles from './learning-workspace.module.css';

export default async function Home() {
  const pages = source.getPages();
  const first = pages[0];
  const hasUas = site.courses.some((course) => getUasChapters(course.slug).length > 0);

  const courses: (CourseDashboardItem & { chapterCount: number })[] = await Promise.all(site.courses.map(async (course) => {
    const coursePages = pages.filter((page) => page.slugs[0] === course.slug);
    const questionCount = (await getQuestions(course.slug, { publicOnly: true })).length;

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
            ujian: lesson.data.ujian ?? meta?.ujian,
          })),
        };
      })
      .sort((a, b) => (a.number ?? 999) - (b.number ?? 999));

    const orderedPages = chapters.flatMap((chapter) => chapter.lessons);

    return {
      ...course,
      pages: orderedPages,
      chapters,
      chapterCount: chapters.length,
      hasQuestions: questionCount > 0,
      questionCount,
      uasChapters: getUasChapters(course.slug).length,
    };
  }));

  const totalFreeLessons = courses.reduce((sum, c) => sum + c.pages.length, 0);
  const totalFreeQuestions = courses.reduce((sum, c) => sum + (c.questionCount ?? 0), 0);
  const totalUasChapters = courses.reduce((sum, c) => sum + (c.uasChapters ?? 0), 0);
  const price = formatRupiah(site.price);

  return (
    <>
      <SiteHeader />
      <main className={`shell ${styles.workspace}`}>
        {/* Pintarly-inspired vibrant teal/emerald gradient hero */}
        <section className={styles.heroBanner} aria-labelledby="portal-title">
          <div className={styles.heroGlow} aria-hidden />
          <div className={styles.heroText}>
            <span className={styles.heroBadge}>
              <Sparkles size={14} aria-hidden /> Materi kuliah &amp; persiapan UAS
            </span>
            <h1 id="portal-title">{site.name}</h1>
            <p className={styles.heroDescription}>
              Pahami konsep dengan bahasa yang masuk akal, ikuti hitungan baris demi baris tanpa melompat, lalu uji diri dengan soal latihan terverifikasi dan arsip UAS.
            </p>
            <div className={styles.actionRow}>
              <Link className={`action warm ${styles.button}`} href={first?.url ?? '/belajar'}>
                Mulai coba gratis <ArrowRight size={17} aria-hidden />
              </Link>
              {hasUas && (
                <Link className={styles.heroGhostBtn} href="/uas">
                  <Flame size={16} aria-hidden /> Jalur Cepat UAS
                </Link>
              )}
              <a className={styles.heroGhostBtn} href="#cara-beli">
                Beli akses {price}
              </a>
            </div>
          </div>

          {first && (
            <aside className={styles.preview}>
              <div className={styles.previewHeader}>
                <span className={styles.previewPill}>
                  <BookOpenText size={14} aria-hidden /> Contoh gratis
                </span>
                <span className={styles.previewDuration}>{first.data.estimasi_menit} menit</span>
              </div>
              <div>
                <h2 className={styles.previewTitle}>{first.data.title}</h2>
                {first.data.description && <p className={styles.previewDescription}>{first.data.description}</p>}
              </div>
              <div className={styles.previewLinks}>
                <Link href={first.url}>
                  <span>Baca materi sekarang</span>
                  <ArrowUpRight size={16} aria-hidden />
                </Link>
                <Link href={`/latihan/${first.slugs[0]}`}>
                  <span>Coba latihan soal</span>
                  <ArrowUpRight size={16} aria-hidden />
                </Link>
                {hasUas && (
                  <Link href="/uas">
                    <span>Buka peta materi UAS</span>
                    <ArrowUpRight size={16} aria-hidden />
                  </Link>
                )}
              </div>
            </aside>
          )}
        </section>

        {/* Quick stats strip so home feels rich & structured */}
        <section className={styles.statsStrip} aria-label="Ringkasan portal">
          <div className={styles.statCard}>
            <span className={styles.statIcon} data-tone="teal"><GraduationCap size={19} aria-hidden /></span>
            <div>
              <strong>{courses.length} Mata Kuliah</strong>
              <span>Terstruktur dari awal semester sampai UAS</span>
            </div>
          </div>
          <div className={styles.statCard}>
            <span className={styles.statIcon} data-tone="emerald"><BookOpen size={19} aria-hidden /></span>
            <div>
              <strong>{totalFreeLessons} Subbab Gratis</strong>
              <span>Bisa langsung dicoba tanpa login</span>
            </div>
          </div>
          <div className={styles.statCard}>
            <span className={styles.statIcon} data-tone="sky"><ListChecks size={19} aria-hidden /></span>
            <div>
              <strong>{totalFreeQuestions} Soal Gratis</strong>
              <span>Periksa otomatis + pembahasan lengkap</span>
            </div>
          </div>
          {hasUas && (
            <div className={styles.statCard}>
              <span className={styles.statIcon} data-tone="amber"><Flame size={19} aria-hidden /></span>
              <div>
                <strong>{totalUasChapters} Bab Fokus UAS</strong>
                <span>Lengkap dengan adaptasi arsip soal UAS</span>
              </div>
            </div>
          )}
        </section>

        {hasUas && (
          <section className={styles.uasBanner} aria-labelledby="uas-shortcut">
            <div>
              <p className="uas-pill"><Flame size={14} aria-hidden /> Fokus UAS</p>
              <h2 id="uas-shortcut">Sedang mengejar materi UAS?</h2>
              <p>Lihat langsung daftar bab sesudah UTS beserta arsip soal UAS tahun lalu agar belajarmu langsung tepat sasaran.</p>
            </div>
            <Link className="action primary" href="/uas">Buka Peta UAS <ArrowRight size={16} aria-hidden /></Link>
          </section>
        )}

        <section className={styles.section} aria-labelledby="matkul">
          <header className={styles.sectionHeader}>
            <div>
              <h2 id="matkul">Mata kuliah</h2>
              <p className={styles.sectionSub}>Pilih mata kuliah untuk melihat materi dan latihan soalnya.</p>
            </div>
            <Link className={styles.textLink} href="/belajar">Dashboard belajar <ArrowRight size={16} aria-hidden /></Link>
          </header>
          <div className={styles.courseGrid}>
            {courses.map((course) => (
              <article key={course.slug} className={styles.course} data-color={course.color}>
                <div className={styles.courseCardTop}>
                  <div className={styles.iconTile}><BookOpen size={21} aria-hidden /></div>
                  <div className={styles.courseBadges}>
                    {Boolean(course.uasChapters) && (
                      <span className="uas-pill"><Flame size={12} aria-hidden /> {course.uasChapters} bab UAS</span>
                    )}
                  </div>
                </div>
                <h3>{course.title}</h3>
                {course.pages.length || course.questionCount ? (
                  <div className={styles.courseMetaPills}>
                    <span>{course.chapterCount} bab contoh</span>
                    <span>{course.pages.length} subbab gratis</span>
                    <span>{course.questionCount ?? 0} soal gratis</span>
                  </div>
                ) : <p>Materi contoh belum tersedia.</p>}
                <div className={styles.courseLinks}>
                  {course.pages[0] && (
                    <Link className={styles.courseBtnPrimary} href={course.pages[0].url}>
                      Buka materi <ArrowRight size={15} aria-hidden />
                    </Link>
                  )}
                  {course.hasQuestions && (
                    <Link className={styles.courseBtnSecondary} href={`/latihan/${course.slug}`}>
                      <ListChecks size={15} aria-hidden /> Latihan
                    </Link>
                  )}
                </div>
              </article>
            ))}
          </div>
        </section>

        {/* SainsIn-style chapter & subbab path explorer for free lessons */}
        <CourseSyllabusExplorer
          site={SITE}
          courses={courses}
          heading="Daftar materi gratis"
          subheading="Jelajahi subbab contoh per bab tanpa login. Progres bacaanmu tetap tersimpan di perangkat ini."
        />

        <section className={styles.section} id="cara-beli" aria-labelledby="beli-title">
          <header className={styles.sectionHeader}>
            <div>
              <h2 id="beli-title">Cara beli akses penuh</h2>
              <p className={styles.sectionSub}>Satu kali bayar {price} untuk membuka seluruh bab, pembahasan langkah demi langkah, dan bank soal.</p>
            </div>
            <Link className="action primary" href="/beli">Beli akses {price} <ArrowRight size={16} aria-hidden /></Link>
          </header>
          <ol className={styles.steps}>
            <li>
              <span className={styles.stepNum}>1</span>
              <div className={styles.stepIcon}><QrCode size={22} aria-hidden /></div>
              <div>
                <strong>Bayar lewat QRIS</strong>
                <p>Scan QRIS resmi lalu simpan tangkapan layar bukti pembayaran.</p>
              </div>
            </li>
            <li>
              <span className={styles.stepNum}>2</span>
              <div className={styles.stepIcon}><Upload size={22} aria-hidden /></div>
              <div>
                <strong>Unggah bukti pembayaran</strong>
                <p>Isi form singkat dan unggah bukti agar admin segera memverifikasi.</p>
              </div>
            </li>
            <li>
              <span className={styles.stepNum}>3</span>
              <div className={styles.stepIcon}><Mail size={22} aria-hidden /></div>
              <div>
                <strong>Masuk dengan kode akses</strong>
                <p>Masukkan kode yang dikirim ke emailmu untuk membuka seluruh materi.</p>
              </div>
            </li>
          </ol>
        </section>

        <section className={styles.index} aria-labelledby="faq-title">
          <header className={styles.indexIntro}>
            <h2 id="faq-title">Pertanyaan umum</h2>
            <p>Hal yang paling sering ditanyakan sebelum mulai belajar.</p>
          </header>
          <div className={styles.detailsList}>
            <details open>
              <summary>
                <span className={styles.faqIcon}><ClipboardList size={17} aria-hidden /></span>
                <span>Bisakah saya mencoba secara gratis sebelum membeli?</span>
                <ChevronDown size={19} aria-hidden />
              </summary>
              <p>Ya. Kamu bisa langsung membaca subbab contoh gratis dan mengerjakan latihan soal contoh tanpa perlu login atau mendaftar dulu.</p>
            </details>
            <details>
              <summary>
                <span className={styles.faqIcon}><CheckCircle2 size={17} aria-hidden /></span>
                <span>Apakah progres bacaan dan latihan soal tersimpan otomatis?</span>
                <ChevronDown size={19} aria-hidden />
              </summary>
              <p>Ya. Setiap subbab yang kamu tandai selesai dan setiap soal yang kamu periksa otomatis tersimpan di browsermu, lengkap dengan fitur kerjakan ulang soal yang masih salah.</p>
            </details>
          </div>
        </section>
      </main>
      <footer className="site-footer">
        <div className={`shell ${styles.footer}`}>
          <span>{site.name}</span>
          <Link href="/ketentuan">Ketentuan akses</Link>
        </div>
      </footer>
    </>
  );
}
