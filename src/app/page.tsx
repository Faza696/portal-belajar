import Link from 'next/link';
import {
  ArrowRight, BookOpen, CheckCircle2, ChevronDown,
  Flame, GraduationCap, KeyRound, Layers, Lightbulb,
  ListChecks, Mail, QrCode, Sigma, Ticket, Upload,
} from 'lucide-react';
import { CourseArt } from '@/components/home/CourseArt';
import { HeroVisual } from '@/components/home/HeroVisual';
import { SiteHeader } from '@/components/ui/site-header';
import { CHAPTERS, getUasChapters } from '@/config/curriculum';
import { formatRupiah, SITE, site } from '@/config/sites';
import styles from './home.module.css';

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
    };
  });

  const studySteps = [
    {
      num: '01',
      tone: 'sky' as const,
      Icon: Lightbulb,
      title: 'Paham konsep dulu',
      body: 'Tiap subbab dibuka dengan analogi nyata, kamus simbol, dan perbandingan kesalahan umum agar tidak sekadar hafalan.',
    },
    {
      num: '02',
      tone: 'teal' as const,
      Icon: Sigma,
      title: 'Rumus & contoh runtut',
      body: 'Kotak rumus utama terpisah tegas lengkap dengan arti notasi, diikuti pembahasan contoh ringkas tanpa lompatan.',
    },
    {
      num: '03',
      tone: 'emerald' as const,
      Icon: ListChecks,
      title: 'Latihan soal auto-cek',
      body: 'Pilihan ganda, isian numerik, dan benar-salah dengan pemeriksaan instan, petunjuk bertahap, dan ulang soal salah.',
    },
    {
      num: '04',
      tone: 'amber' as const,
      Icon: GraduationCap,
      title: hasUas ? 'Terarah sampai UAS' : 'Siap evaluasi ujian',
      body: hasUas
        ? 'Peta bab sesudah UTS, penanda topik penting di tiap subbab, serta adaptasi arsip soal UAS tahun lalu dalam satu akun.'
        : 'Seluruh bab dan latihan tersusun berurutan dengan pencatatan progres otomatis untuk memudahkan review sebelum ujian.',
    },
  ];

  const trustHighlights = [
    {
      tone: 'teal' as const,
      Icon: BookOpen,
      label: `${site.courses.length} Mata Kuliah Inti`,
      sub: SITE === 'statistika' ? 'Kalkulus, Aljabar, MSP' : 'Lengkap satu semester',
    },
    {
      tone: 'blue' as const,
      Icon: Layers,
      label: totalChapters > 0 ? `${totalChapters} Bab Terstruktur` : 'Materi Runtut Per Bab',
      sub: 'Sesuai silabus perkuliahan',
    },
    hasUas
      ? {
          tone: 'amber' as const,
          Icon: Flame,
          label: `${totalUasChapters} Bab Fokus UAS`,
          sub: 'Peta & adaptasi arsip UAS',
        }
      : {
          tone: 'amber' as const,
          Icon: ListChecks,
          label: 'Latihan Auto-Cek',
          sub: 'Koreksi & pembahasan instan',
        },
    {
      tone: 'emerald' as const,
      Icon: Ticket,
      label: `Sekali Bayar ${price}`,
      sub: 'Akses penuh via QRIS',
    },
  ];

  return (
    <>
      <SiteHeader variant="landing" />
      <main className={styles.landing}>
        {/* 1. Signature Deep Teal Hero Banner with Dot-Grid & Normal Curve Texture */}
        <section className={styles.heroSection} aria-labelledby="portal-title">
          <div className={styles.heroDotPattern} aria-hidden />
          <svg
            className={styles.heroCurveBg}
            viewBox="0 0 1440 520"
            preserveAspectRatio="none"
            aria-hidden
          >
            {/* Fine architectural normal distribution curve silhouettes */}
            <path
              d="M -60 470 C 160 470, 320 420, 480 280 C 610 165, 675 76, 760 76 C 845 76, 910 165, 1040 280 C 1200 420, 1360 470, 1520 470"
              fill="none"
              stroke="rgba(255, 255, 255, 0.12)"
              strokeWidth="2"
            />
            <path
              d="M 120 490 C 310 490, 455 450, 610 340 C 735 250, 815 170, 915 170 C 1015 170, 1095 250, 1220 340 C 1340 425, 1430 475, 1540 490"
              fill="none"
              stroke="rgba(251, 191, 36, 0.18)"
              strokeWidth="1.6"
              strokeDasharray="6 6"
            />
            <line
              x1="0"
              y1="470"
              x2="1440"
              y2="470"
              stroke="rgba(255, 255, 255, 0.1)"
              strokeWidth="1"
            />
            <line
              x1="760"
              y1="56"
              x2="760"
              y2="470"
              stroke="rgba(255, 255, 255, 0.08)"
              strokeWidth="1"
              strokeDasharray="4 6"
            />
          </svg>

          <div className={`shell ${styles.heroGrid}`}>
            <div className={styles.heroCopy}>
              <p className={styles.heroEyebrow}>
                <span className={styles.heroEyebrowDot} aria-hidden />
                <span>{hasUas ? 'Catatan Kuliah · Latihan Otomatis · Persiapan UAS' : 'Catatan Kuliah · Latihan Otomatis · Review Ujian'}</span>
              </p>

              <h1 id="portal-title" className={styles.heroTitle}>
                Paham konsep lebih cepat, siap hadapi{' '}
                <span className={styles.heroHighlight}>
                  {hasUas ? 'latihan dan UAS' : 'kuis dan ujian'}
                  <svg
                    className={styles.heroUnderline}
                    viewBox="0 0 240 16"
                    preserveAspectRatio="none"
                    aria-hidden
                  >
                    <path
                      d="M 4 12 C 62 3, 178 3, 236 11"
                      fill="none"
                      stroke="#fbbf24"
                      strokeWidth="4.5"
                      strokeLinecap="round"
                    />
                  </svg>
                </span>
                .
              </h1>

              <p className={styles.heroLead}>
                Materi kuliah berbahasa jernih yang mengikuti silabus kelas, dilengkapi contoh pembahasan terverifikasi dan bank latihan otomatis dalam satu akses penuh.
              </p>

              <div className={styles.heroActions}>
                <Link className={styles.heroPrimaryCta} href="/beli">
                  <span>Beli akses {price}</span>
                  <ArrowRight size={18} aria-hidden />
                </Link>
                <Link className={styles.heroSecondaryLink} href="/masuk">
                  <KeyRound size={15} aria-hidden />
                  <span>Masuk / Cek akses</span>
                </Link>
              </div>

              <div className={styles.heroMetaNote}>
                <CheckCircle2 size={15} aria-hidden />
                <span>Pembayaran QRIS diverifikasi cepat &middot; Kode akses langsung dikirim ke emailmu.</span>
              </div>
            </div>

            <HeroVisual
              siteKey={SITE}
              uasChapterCount={totalUasChapters}
              courseCount={site.courses.length}
            />
          </div>
        </section>

        {/* 2. Highlight / Trust Strip Anchored Below Hero */}
        <section className={styles.trustSection} aria-label="Ringkasan paket belajar">
          <div className="shell">
            <ul className={styles.trustBar}>
              {trustHighlights.map((item) => {
                const Icon = item.Icon;
                return (
                  <li key={item.label} className={styles.trustItem}>
                    <span className={styles.trustIcon} data-tone={item.tone} aria-hidden>
                      <Icon size={20} />
                    </span>
                    <div className={styles.trustText}>
                      <strong>{item.label}</strong>
                      <span>{item.sub}</span>
                    </div>
                  </li>
                );
              })}
            </ul>
          </div>
        </section>

        {/* 3. Struktur Belajar (Soft Mint Band) */}
        <section id="manfaat" className={styles.bandMint} aria-labelledby="manfaat-title">
          <div className="shell">
            <header className={styles.sectionHead}>
              <p className={styles.sectionEyebrow}>Struktur belajar</p>
              <h2 id="manfaat-title">Dari bingung baca slide sampai siap mengerjakan ujian.</h2>
              <p>
                Setiap subbab disusun dalam empat tahap yang konsisten supaya kamu bisa memindai inti materi dengan cepat sebelum kuis atau UAS.
              </p>
            </header>

            <ol className={styles.pillarGrid}>
              {studySteps.map((step) => {
                const Icon = step.Icon;
                return (
                  <li key={step.num} className={styles.pillarCard} data-tone={step.tone}>
                    <div className={styles.pillarTop}>
                      <span className={styles.pillarIcon} aria-hidden>
                        <Icon size={19} />
                      </span>
                      <span className={styles.pillarNum}>{step.num}</span>
                    </div>
                    <h3>{step.title}</h3>
                    <p>{step.body}</p>
                  </li>
                );
              })}
            </ol>
          </div>
        </section>

        {/* 4. Cakupan Materi / Featured Course Catalog (Crisp White Band) */}
        <section id="mata-kuliah" className={styles.bandWhite} aria-labelledby="matkul-title">
          <div className="shell">
            <header className={styles.sectionHead}>
              <p className={styles.sectionEyebrow}>Katalog mata kuliah</p>
              <h2 id="matkul-title">Semua mata kuliah terbuka dalam satu akses.</h2>
              <p>
                Tidak dijual terpisah per bab. Satu kode membuka seluruh catatan, contoh soal, dan latihan di bawah ini.
              </p>
            </header>

            <div className={styles.courseGrid}>
              {courseSummaries.map((course) => (
                <article key={course.slug} className={styles.courseCard} data-color={course.color}>
                  <div className={styles.courseVisualWrap}>
                    <CourseArt slug={course.slug} />
                    {course.totalChapters > 0 && (
                      <span className={styles.courseCountFloat}>
                        {course.totalChapters} bab{course.uasCount > 0 ? ` · ${course.uasCount} UAS` : ''}
                      </span>
                    )}
                  </div>

                  <div className={styles.courseBody}>
                    <h3>{course.title}</h3>
                    <p className={styles.courseSummary}>{course.summary}</p>

                    {course.previewChapters.length > 0 && (
                      <ul className={styles.chapterPreview} aria-label={`Contoh cakupan bab ${course.title}`}>
                        {course.previewChapters.map((chapter) => (
                          <li key={chapter.slug}>
                            <span className={styles.chapterCode}>Bab {chapter.number}</span>
                            <span className={styles.chapterName}>{chapter.title}</span>
                            {chapter.ujian === 'uas' && <span className={styles.uasMiniTag}>UAS</span>}
                          </li>
                        ))}
                      </ul>
                    )}
                  </div>
                </article>
              ))}
            </div>
          </div>
        </section>

        {/* 5. Aktivasi Akses (Connected 3-Step Flow) & FAQ (Soft Warm Tint Band) */}
        <section id="cara-beli" className={styles.bandWarm} aria-labelledby="beli-title">
          <div className="shell">
            <header className={styles.sectionHead}>
              <p className={styles.sectionEyebrow}>Aktivasi akses</p>
              <h2 id="beli-title">Tiga langkah cepat lewat QRIS.</h2>
              <p>
                Proses aktivasi sederhana: bayar sekali lewat QRIS, unggah bukti, lalu masuk memakai kode yang dikirim ke emailmu.
              </p>
            </header>

            <ol className={styles.stepperGrid}>
              <li className={styles.stepperCard}>
                <div className={styles.stepperHead}>
                  <span className={styles.stepperIcon} data-tone="teal" aria-hidden>
                    <QrCode size={20} />
                  </span>
                  <span className={styles.stepperTag}>Langkah 01</span>
                </div>
                <h3>Scan QRIS resmi</h3>
                <p>Buka halaman pembelian, selesaikan transfer sebesar {price}, lalu simpan bukti pembayarannya.</p>
              </li>

              <li className={styles.stepperCard}>
                <div className={styles.stepperHead}>
                  <span className={styles.stepperIcon} data-tone="amber" aria-hidden>
                    <Upload size={20} />
                  </span>
                  <span className={styles.stepperTag}>Langkah 02</span>
                </div>
                <h3>Unggah bukti &amp; isi email</h3>
                <p>Kirim tangkapan layar bukti bayar lewat formulir singkat agar admin segera memverifikasi pesananmu.</p>
              </li>

              <li className={styles.stepperCard}>
                <div className={styles.stepperHead}>
                  <span className={styles.stepperIcon} data-tone="emerald" aria-hidden>
                    <Mail size={20} />
                  </span>
                  <span className={styles.stepperTag}>Langkah 03</span>
                </div>
                <h3>Masuk dengan kode akses</h3>
                <p>Masukkan email dan kode akses dari emailmu di halaman Masuk untuk membuka semua materi dan latihan.</p>
              </li>
            </ol>

            <aside className={styles.faqPanel} aria-labelledby="faq-title">
              <div className={styles.faqHeaderCol}>
                <p className={styles.sectionEyebrow}>Tanya jawab</p>
                <h3 id="faq-title" className={styles.faqHeading}>Pertanyaan sebelum membeli</h3>
                <p className={styles.faqLead}>Hal utama seputar aktivasi kode dan penggunaan akses.</p>
              </div>

              <div className={styles.faqList}>
                <details open>
                  <summary>
                    <span>Apakah satu kode berlaku untuk semua mata kuliah?</span>
                    <ChevronDown size={17} aria-hidden />
                  </summary>
                  <p>
                    Ya. Satu kode akses langsung membuka seluruh catatan kuliah, latihan soal otomatis{hasUas ? ', dan peta persiapan UAS' : ''} di {site.name}.
                  </p>
                </details>
                <details>
                  <summary>
                    <span>Sudah punya kode akses, masuk lewat mana?</span>
                    <ChevronDown size={17} aria-hidden />
                  </summary>
                  <p>
                    Buka halaman <Link href="/masuk">Masuk / Cek akses</Link> lalu masukkan email pembelian beserta kode aksesmu.
                  </p>
                </details>
                <details>
                  <summary>
                    <span>Bagaimana cara mengecek status verifikasi pembayaran?</span>
                    <ChevronDown size={17} aria-hidden />
                  </summary>
                  <p>
                    Setelah mengunggah bukti QRIS, kamu mendapat nomor pesanan yang bisa dipantau kapan saja melalui <Link href="/status">Status pesanan</Link>.
                  </p>
                </details>
              </div>
            </aside>
          </div>
        </section>

        {/* 6. Signature Deep Teal Bottom CTA Banner */}
        <section className={styles.closingBand} aria-labelledby="closing-cta-title">
          <div className="shell">
            <div className={styles.closingCard}>
              <div className={styles.closingDotPattern} aria-hidden />
              <svg
                className={styles.closingCurveBg}
                viewBox="0 0 1120 280"
                preserveAspectRatio="none"
                aria-hidden
              >
                <path
                  d="M -20 250 C 180 250, 320 210, 470 118 C 565 60, 625 32, 690 32 C 755 32, 815 60, 910 118 C 1020 185, 1080 230, 1160 250"
                  fill="none"
                  stroke="rgba(255, 255, 255, 0.14)"
                  strokeWidth="2"
                />
                <path
                  d="M 140 264 C 310 264, 435 232, 575 162 C 665 118, 720 96, 785 96 C 850 96, 910 118, 1000 162 C 1070 198, 1110 232, 1160 264"
                  fill="none"
                  stroke="rgba(251, 191, 36, 0.22)"
                  strokeWidth="1.5"
                  strokeDasharray="5 5"
                />
              </svg>

              <div className={styles.closingCopy}>
                <span className={styles.closingPill}>
                  <Flame size={13} aria-hidden />
                  <span>Satu akses penuh sepanjang semester</span>
                </span>
                <h2 id="closing-cta-title">
                  Belajar lebih tenang, runtut, dan siap hadapi ujian.
                </h2>
                <p>
                  Buka seluruh catatan kuliah, latihan soal auto-cek, dan peta persiapan UAS dalam satu tempat.
                </p>
              </div>

              <div className={styles.closingActions}>
                <Link className={styles.heroPrimaryCta} href="/beli">
                  <span>Beli akses {price}</span>
                  <ArrowRight size={18} aria-hidden />
                </Link>
                <Link className={styles.closingSecondary} href="/masuk">
                  Sudah punya kode? Masuk / Cek akses
                </Link>
              </div>
            </div>
          </div>
        </section>
      </main>

      <footer className="site-footer">
        <div className={`shell ${styles.footer}`}>
          <span>{site.name}</span>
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
