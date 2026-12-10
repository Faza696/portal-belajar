import Image from 'next/image';
import Link from 'next/link';
import {
  ArrowRight, BookOpen, CheckCircle2, ChevronDown,
  Flame, GraduationCap, KeyRound, Lightbulb, ListChecks, QrCode, Upload,
} from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { CHAPTERS, getUasChapters } from '@/config/curriculum';
import { formatRupiah, SITE, site } from '@/config/sites';
import styles from './home.module.css';

const COURSE_ICONS: Record<string, { src: string; alt: string; width: number; height: number }> = {
  kalkulus: {
    src: '/images/home/icon-kalkulus.png',
    alt: 'Ilustrasi kurva integral dan pensil untuk Kalkulus I',
    width: 512,
    height: 483,
  },
  'aljabar-linier': {
    src: '/images/home/icon-aljabar.png',
    alt: 'Ilustrasi bidang vektor dan matriks untuk Aljabar Linear',
    width: 512,
    height: 476,
  },
  msp: {
    src: '/images/home/icon-msp.png',
    alt: 'Ilustrasi kurva distribusi normal untuk Metode Statistika Parametrik',
    width: 512,
    height: 391,
  },
  'bahasa-indonesia': {
    src: '/images/home/umum/icon-bahasa-indonesia.png',
    alt: 'Ilustrasi buku dan pena untuk Bahasa Indonesia',
    width: 640,
    height: 589,
  },
  pancasila: {
    src: '/images/home/umum/icon-pancasila.png',
    alt: 'Ilustrasi perisai Garuda Pancasila untuk Pancasila',
    width: 639,
    height: 640,
  },
  ppkn: {
    src: '/images/home/umum/icon-kewarganegaraan.png',
    alt: 'Ilustrasi bendera dan gedung negara untuk Pendidikan Kewarganegaraan',
    width: 638,
    height: 640,
  },
  agama: {
    src: '/images/home/umum/icon-pai.png',
    alt: 'Ilustrasi kitab dan masjid untuk Pendidikan Agama',
    width: 640,
    height: 625,
  },
};

export default function Home() {
  const price = formatRupiah(site.price);
  const hasUas = site.courses.some((course) => getUasChapters(course.slug).length > 0);
  const totalChapters = site.courses.reduce(
    (sum, course) => sum + (CHAPTERS[course.slug]?.length ?? 0),
    0,
  );
  const totalUasChapters = site.courses.reduce(
    (sum, course) => sum + getUasChapters(course.slug).length,
    0,
  );

  const courseSummaries = site.courses.map((course) => {
    const syllabus = CHAPTERS[course.slug] ?? [];
    const uasList = getUasChapters(course.slug);
    const previewChapters = uasList.length > 0 ? uasList.slice(0, 3) : syllabus.slice(0, 3);
    return {
      ...course,
      totalChapters: syllabus.length,
      uasCount: uasList.length,
      previewChapters,
      iconAsset: COURSE_ICONS[course.slug] ?? null,
    };
  });

  // For Ruang Statistika (3 courses), highlight MSP as a full-width horizontal lead feature
  // and pair Kalkulus I + Aljabar Linear side-by-side for dynamic editorial rhythm.
  const featuredCourse =
    SITE === 'statistika'
      ? courseSummaries.find((course) => course.slug === 'msp') ?? null
      : null;
  const secondaryCourses = featuredCourse
    ? courseSummaries.filter((course) => course.slug !== featuredCourse.slug)
    : courseSummaries;

  const mascot =
    SITE === 'umum'
      ? { src: '/images/home/umum/mascot-umum.png', width: 734, height: 900 }
      : { src: '/images/home/mascot-hero.png', width: 960, height: 916 };

  const highlights = [
    {
      tone: 'emerald' as const,
      Icon: Lightbulb,
      title: 'Bahasa jernih & runtut',
      body: 'Analogi konkret, kamus simbol yang langsung terbaca, serta pembahasan contoh tanpa lompatan hitungan.',
    },
    {
      tone: 'blue' as const,
      Icon: ListChecks,
      title: 'Latihan soal auto-cek',
      body: 'Pilihan ganda, isian numerik, dan benar-salah dengan koreksi instan, petunjuk bertahap, dan ulang soal salah.',
    },
    {
      tone: 'amber' as const,
      Icon: GraduationCap,
      title: hasUas ? 'Terarah ke persiapan UAS' : 'Siap evaluasi ujian',
      body: hasUas
        ? `Peta ${totalUasChapters} bab sesudah UTS, penanda topik yang sering keluar, dan adaptasi arsip soal UAS tahun lalu.`
        : 'Seluruh bab dan latihan tersusun berurutan dengan pencatatan progres otomatis sebelum ujian.',
    },
  ];

  const activationSteps = [
    {
      num: '1',
      Icon: QrCode,
      title: `Scan QRIS ${price}`,
      body: 'Selesaikan transfer sekali bayar di halaman pembelian.',
    },
    {
      num: '2',
      Icon: Upload,
      title: 'Unggah bukti bayar',
      body: 'Verifikasi cepat, kode akses dikirim langsung ke email.',
    },
    {
      num: '3',
      Icon: BookOpen,
      title: `Buka ${site.courses.length} mata kuliah`,
      body: 'Masuk dengan kode dan baca seluruh catatan serta latihan.',
    },
  ];

  return (
    <>
      <SiteHeader variant="landing" />
      <main id="konten-utama" className={styles.landing}>
        {/* 1. Editorial Warm Hero + Expressive Deep Emerald Arch Stage for Mascot */}
        <section className={styles.heroSection} aria-labelledby="portal-title">
          <div className={`shell ${styles.heroGrid}`}>
            <div className={styles.heroCopy}>
              <h1 id="portal-title" className={styles.heroTitle}>
                Paham konsep lebih cepat, siap hadapi{' '}
                <span className={styles.heroHighlight}>
                  {hasUas ? 'latihan dan UAS' : 'kuis dan ujian'}
                </span>
                .
              </h1>

              <p className={styles.heroLead}>
                Catatan kuliah berbahasa jernih sesuai silabus kelas, lengkap dengan contoh soal terverifikasi dan bank latihan auto-cek dalam satu akses penuh.
              </p>

              <div className={styles.heroActions}>
                <Link className={styles.heroPrimaryCta} href="/beli">
                  <span>Beli akses {price}</span>
                  <ArrowRight size={18} aria-hidden="true" />
                </Link>
                <Link className={styles.heroSecondaryLink} href="/masuk">
                  <KeyRound size={15} aria-hidden="true" />
                  <span>Masuk / Cek akses</span>
                </Link>
              </div>

              <p className={styles.heroFootnote}>
                <CheckCircle2 size={16} aria-hidden="true" />
                <span>
                  Sekali bayar via QRIS &middot; {site.courses.length} mata kuliah
                  {totalChapters > 0 ? ` (${totalChapters} bab)` : ''}
                  {hasUas ? (
                    <>
                      {' · '}
                      <Link href="/uas" className={styles.heroFootnoteLink}>
                        {totalUasChapters} fokus UAS
                      </Link>
                    </>
                  ) : ''}
                </span>
              </p>
            </div>

            <div className={styles.heroStage}>
              <div className={styles.heroArch} aria-hidden="true" />
              <div className={styles.heroAccentDisk} aria-hidden="true" />
              <Image
                src={mascot.src}
                alt={SITE === 'statistika' ? 'Maskot burung hantu Ruang Statistika membawa buku ajar' : 'Maskot Jelly Ruang Umum membawa buku ajar'}
                width={mascot.width}
                height={mascot.height}
                sizes={SITE === 'umum' ? '(max-width: 734px) 100vw, 734px' : '(max-width: 960px) 100vw, 960px'}
                className={styles.heroMascot}
                priority
              />
            </div>
          </div>
        </section>

        {/* 2. Open Editorial Value Columns (No Boxes, Color-Keyed Top Rules) */}
        <section id="keunggulan" className={styles.valueBand} aria-labelledby="keunggulan-title">
          <div className="shell">
            <div className={styles.valueLeadRow}>
              <h2 id="keunggulan-title">
                Dirancang buat ritme belajar mahasiswa {SITE === 'statistika' ? 'statistika' : 'kuliah'}.
              </h2>
              <p>
                Bukan sekadar ringkasan slide dosen—setiap subbab dibangun supaya kamu paham logika di balik rumus sebelum mengerjakan soal.
              </p>
            </div>

            <ul className={styles.valueColumns}>
              {highlights.map((item) => {
                const Icon = item.Icon;
                return (
                  <li key={item.title} className={styles.valueCol} data-tone={item.tone}>
                    <div className={styles.valueColHead}>
                      <span className={styles.valueIcon} data-tone={item.tone} aria-hidden="true">
                        <Icon size={19} />
                      </span>
                      <h3>{item.title}</h3>
                    </div>
                    <p>{item.body}</p>
                  </li>
                );
              })}
            </ul>
          </div>
        </section>

        {/* 3. Dynamic Editorial Course Showcase (1 Wide Spotlight + 2 Tinted Pair) */}
        <section id="mata-kuliah" className={styles.catalogBand} aria-labelledby="matkul-title">
          <div className="shell">
            <header className={styles.catalogHead}>
              <h2 id="matkul-title">Semua mata kuliah terbuka dalam satu akses.</h2>
              <p>
                Tidak dijual terpisah per bab. Satu kode langsung membuka catatan, pembahasan contoh, dan bank latihan di bawah ini.
              </p>
            </header>

            {/* Full-width Horizontal Spotlight for MSP (Primary Core Course) */}
            {featuredCourse && (
              <article className={styles.spotlightCourse} data-color={featuredCourse.color}>
                <div className={styles.spotlightArt}>
                  {featuredCourse.iconAsset && (
                    <Image
                      src={featuredCourse.iconAsset.src}
                      alt={featuredCourse.iconAsset.alt}
                      width={featuredCourse.iconAsset.width}
                      height={featuredCourse.iconAsset.height}
                      sizes="(max-width: 512px) 100vw, 512px"
                      className={styles.spotlightImg}
                    />
                  )}
                </div>

                <div className={styles.spotlightBody}>
                  <div className={styles.spotlightMeta}>
                    <h3>{featuredCourse.title}</h3>
                    <span className={styles.courseMetaText} data-color={featuredCourse.color}>
                      {featuredCourse.totalChapters} bab &middot; {featuredCourse.uasCount} fokus UAS
                    </span>
                  </div>

                  <p className={styles.courseSummary}>{featuredCourse.summary}</p>

                  {featuredCourse.previewChapters.length > 0 && (
                    <div className={styles.spotlightChapters}>
                      <p className={styles.chapterHeading}>Fokus bab UAS</p>
                      <ul className={styles.chapterInlineList} aria-label={`Cakupan bab ${featuredCourse.title}`}>
                        {featuredCourse.previewChapters.map((chapter) => (
                          <li key={chapter.slug}>
                            <span className={styles.chapterNum}>Bab {chapter.number}</span>
                            <span className={styles.chapterTitle}>{chapter.title}</span>
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              </article>
            )}

            {/* Bridge row: clear next-step actions toward the study dashboard & UAS map */}
            <div className={styles.catalogLinks}>
              <Link className={styles.catalogLink} href="/belajar">
                <BookOpen size={15} aria-hidden="true" />
                <span>Lanjutkan di dashboard belajar</span>
                <ArrowRight size={14} aria-hidden="true" />
              </Link>
              {hasUas && (
                <Link className={styles.catalogLinkUas} href="/uas">
                  <Flame size={14} aria-hidden="true" />
                  <span>Jalur cepat UAS</span>
                </Link>
              )}
            </div>

            {/* Asymmetric Paired Subject Panels */}
            <div className={featuredCourse ? styles.pairedCourses : styles.multiCourses}>
              {secondaryCourses.map((course) => (
                <article key={course.slug} className={styles.subjectPanel} data-color={course.color}>
                  <div className={styles.subjectTop}>
                    <div className={styles.subjectTitleGroup}>
                      <h3>{course.title}</h3>
                      {course.totalChapters > 0 && (
                        <p className={styles.courseMetaText} data-color={course.color}>
                          {course.totalChapters} bab{course.uasCount > 0 ? ` · ${course.uasCount} fokus UAS` : ''}
                        </p>
                      )}
                    </div>

                    <div className={styles.subjectArt}>
                      {course.iconAsset ? (
                        <Image
                          src={course.iconAsset.src}
                          alt={course.iconAsset.alt}
                          width={course.iconAsset.width}
                          height={course.iconAsset.height}
                          sizes="(max-width: 512px) 100vw, 512px"
                          className={styles.subjectImg}
                        />
                      ) : (
                        <span className={styles.subjectFallback} aria-hidden="true">
                          <BookOpen size={36} />
                        </span>
                      )}
                    </div>
                  </div>

                  <p className={styles.courseSummary}>{course.summary}</p>

                  {course.previewChapters.length > 0 && (
                    <div className={styles.chapterBlock}>
                      <p className={styles.chapterHeading}>
                        {course.uasCount > 0 ? 'Fokus bab UAS' : 'Cakupan bab'}
                      </p>
                      <ul className={styles.chapterList} aria-label={`Cakupan bab ${course.title}`}>
                        {course.previewChapters.map((chapter) => (
                          <li key={chapter.slug}>
                            <span className={styles.chapterNum}>Bab {chapter.number}</span>
                            <span className={styles.chapterTitle}>{chapter.title}</span>
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </article>
              ))}
            </div>
          </div>
        </section>

        {/* 4. Open Horizontal QRIS Activation Ribbon (No Boxed Steps or Dashed Lines) */}
        <section id="cara-beli" className={styles.qrisRibbon} aria-labelledby="beli-title">
          <div className="shell">
            <div className={styles.qrisHeader}>
              <h2 id="beli-title">Aktivasi cepat lewat QRIS dalam 3 langkah.</h2>
              <p>Bayar sekali sebesar {price}, tanpa langganan bulanan.</p>
            </div>

            <ol className={styles.qrisSteps}>
              {activationSteps.map((step) => {
                const Icon = step.Icon;
                return (
                  <li key={step.num} className={styles.qrisStep}>
                    <div className={styles.qrisStepMark}>
                      <span className={styles.qrisStepNum}>{step.num}</span>
                      <span className={styles.qrisStepIcon} aria-hidden="true">
                        <Icon size={18} />
                      </span>
                    </div>
                    <h3>{step.title}</h3>
                    <p>{step.body}</p>
                  </li>
                );
              })}
            </ol>
          </div>
        </section>

        {/* 5. Integrated Two-Zone Finale: FAQ (Left) + Deep Emerald Closing CTA (Right) */}
        <section className={styles.finaleBand} aria-labelledby="faq-title">
          <div className={`shell ${styles.finaleGrid}`}>
            <div className={styles.faqColumn}>
              <h2 id="faq-title" className={styles.faqHeading}>Pertanyaan sebelum membeli</h2>

              <div className={styles.faqList}>
                <details open>
                  <summary>
                    <span>Apakah satu kode berlaku untuk semua mata kuliah?</span>
                    <ChevronDown size={17} aria-hidden="true" />
                  </summary>
                  <p>
                    Ya. Satu kode akses langsung membuka seluruh catatan kuliah, latihan soal otomatis{hasUas ? ', dan peta persiapan UAS' : ''} di{' '}
                    <span translate="no">{site.name}</span>.
                  </p>
                </details>
                <details>
                  <summary>
                    <span>Sudah punya kode akses, masuk lewat mana?</span>
                    <ChevronDown size={17} aria-hidden="true" />
                  </summary>
                  <p>
                    Buka halaman <Link href="/masuk">Masuk / Cek akses</Link> lalu masukkan email pembelian beserta kode aksesmu.
                  </p>
                </details>
                <details>
                  <summary>
                    <span>Bagaimana cara mengecek status verifikasi pembayaran?</span>
                    <ChevronDown size={17} aria-hidden="true" />
                  </summary>
                  <p>
                    Setelah mengunggah bukti QRIS, kamu mendapat nomor pesanan yang bisa dipantau kapan saja melalui <Link href="/status">Status pesanan</Link>.
                  </p>
                </details>
              </div>
            </div>

            <aside className={styles.finaleCta} aria-labelledby="closing-cta-title">
              <h2 id="closing-cta-title">
                Siap belajar lebih tenang dan terarah?
              </h2>
              <p>
                Buka catatan kuliah, contoh pembahasan, dan latihan auto-cek untuk seluruh mata kuliah dalam satu akses penuh.
              </p>
              <div className={styles.finaleActions}>
                <Link className={styles.finalePrimaryCta} href="/beli">
                  <span>Beli akses {price}</span>
                  <ArrowRight size={18} aria-hidden="true" />
                </Link>
                <Link className={styles.finaleSecondary} href="/masuk">
                  Sudah punya kode? Masuk / Cek akses
                </Link>
              </div>
            </aside>
          </div>
        </section>
      </main>

      <footer className="site-footer">
        <div className={`shell ${styles.footer}`}>
          <span translate="no">{site.name}</span>
          <div className={styles.footerLinks}>
            <Link href="/masuk">Masuk</Link>
            <Link href="/status">Status pesanan</Link>
            <Link href="/ketentuan">Ketentuan akses</Link>
          </div>
        </div>
      </footer>
    </>
  );
}
