import Link from 'next/link';
import {
  ArrowRight, BookOpen, CheckCircle2, ChevronDown,
  KeyRound, Mail, QrCode, Upload,
} from 'lucide-react';
import { HeroVisual } from '@/components/home/HeroVisual';
import { SiteHeader } from '@/components/ui/site-header';
import { CHAPTERS, getUasChapters } from '@/config/curriculum';
import { formatRupiah, SITE, site } from '@/config/sites';
import styles from './home.module.css';

export default function Home() {
  const price = formatRupiah(site.price);
  const hasUas = site.courses.some((course) => getUasChapters(course.slug).length > 0);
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
      title: 'Paham konsep dulu',
      body: 'Tiap subbab dibuka dengan analogi sehari-hari, kamus simbol, dan perbandingan kesalahan umum agar kamu tidak sekadar menghafal.',
    },
    {
      num: '02',
      title: 'Rumus & contoh runtut',
      body: 'Kotak rumus utama terpisah tegas dengan arti tiap notasi, diikuti pembahasan contoh ringkas tanpa lompatan perhitungan.',
    },
    {
      num: '03',
      title: 'Latihan soal auto-cek',
      body: 'Pilihan ganda, isian numerik, dan benar-salah dengan pemeriksaan langsung, petunjuk bertahap, serta fitur ulang soal yang salah.',
    },
    {
      num: '04',
      title: hasUas ? 'Terarah sampai UAS' : 'Siap evaluasi ujian',
      body: hasUas
        ? `Peta ${totalUasChapters} bab sesudah UTS, penanda topik penting di tiap subbab, dan adaptasi arsip soal UAS tahun lalu dalam satu akun.`
        : 'Seluruh bab dan latihan tersusun berurutan dengan pencatatan progres otomatis untuk memudahkan review sebelum ujian.',
    },
  ];

  return (
    <>
      <SiteHeader variant="landing" />
      <main className={styles.landing}>
        {/* 1. Hero Ringkas + Mini-Preview Produk */}
        <section className={styles.heroSection} aria-labelledby="portal-title">
          <div className={`shell ${styles.heroGrid}`}>
            <div className={styles.heroCopy}>
              <p className={styles.eyebrow}>
                {hasUas ? 'Catatan Kuliah · Latihan Otomatis · Persiapan UAS' : 'Catatan Kuliah · Latihan Otomatis · Review Ujian'}
              </p>

              <h1 id="portal-title" className={styles.heroTitle}>
                Paham konsep lebih cepat, siap hadapi latihan dan UAS.
              </h1>

              <p className={styles.heroLead}>
                Materi kuliah berbahasa jernih yang mengikuti silabus kelas, dilengkapi contoh soal terverifikasi dan bank latihan otomatis dalam satu akses penuh.
              </p>

              <div className={styles.heroActions}>
                <Link className={styles.primaryCta} href="/beli">
                  <span>Beli akses {price}</span>
                  <ArrowRight size={18} aria-hidden />
                </Link>
                <Link className={styles.secondaryLink} href="/masuk">
                  <KeyRound size={15} aria-hidden />
                  <span>Masuk / Cek akses</span>
                </Link>
              </div>

              <ul className={styles.heroTrustRow} aria-label="Ketentuan singkat akses">
                <li>
                  <CheckCircle2 size={15} aria-hidden />
                  <span>Sekali bayar via QRIS</span>
                </li>
                <li>
                  <CheckCircle2 size={15} aria-hidden />
                  <span>Buka semua {site.courses.length} mata kuliah</span>
                </li>
                {hasUas && (
                  <li>
                    <CheckCircle2 size={15} aria-hidden />
                    <span>Termasuk peta &amp; arsip UAS</span>
                  </li>
                )}
              </ul>
            </div>

            <HeroVisual siteKey={SITE} />
          </div>
        </section>

        {/* 2. Section Ringkas: Manfaat & Alur Belajar Jadi Satu */}
        <section id="manfaat" className={styles.bandPaper} aria-labelledby="manfaat-title">
          <div className="shell">
            <header className={styles.sectionHead}>
              <p className={styles.sectionEyebrow}>Struktur belajar</p>
              <h2 id="manfaat-title">Dari bingung baca slide sampai siap mengerjakan ujian.</h2>
              <p>
                Setiap subbab dirancang dalam empat tahap yang konsisten supaya mudah dipindai ulang menjelang kuis atau UAS.
              </p>
            </header>

            <ol className={styles.pillarGrid}>
              {studySteps.map((step) => (
                <li key={step.num} className={styles.pillarCard}>
                  <span className={styles.pillarNum}>{step.num}</span>
                  <h3>{step.title}</h3>
                  <p>{step.body}</p>
                </li>
              ))}
            </ol>
          </div>
        </section>

        {/* 3. Cakupan Mata Kuliah yang Spesifik */}
        <section id="mata-kuliah" className={styles.bandSurface} aria-labelledby="matkul-title">
          <div className="shell">
            <header className={styles.sectionHead}>
              <p className={styles.sectionEyebrow}>Cakupan materi</p>
              <h2 id="matkul-title">Mata kuliah yang terbuka dalam satu akses.</h2>
              <p>
                Tidak dijual terpisah per bab. Satu kode membuka seluruh catatan, contoh pembahasan, dan latihan di bawah ini.
              </p>
            </header>

            <div className={styles.courseGrid}>
              {courseSummaries.map((course) => (
                <article key={course.slug} className={styles.courseCard} data-color={course.color}>
                  <div className={styles.courseTop}>
                    <span className={styles.courseIconTile} aria-hidden>
                      <BookOpen size={18} />
                    </span>
                    {course.totalChapters > 0 && (
                      <span className={styles.courseCount}>
                        {course.totalChapters} bab{course.uasCount > 0 ? ` · ${course.uasCount} UAS` : ''}
                      </span>
                    )}
                  </div>

                  <h3>{course.title}</h3>
                  <p className={styles.courseSummary}>{course.summary}</p>

                  {course.previewChapters.length > 0 && (
                    <ul className={styles.chapterPreview} aria-label={`Contoh bab ${course.title}`}>
                      {course.previewChapters.map((chapter) => (
                        <li key={chapter.slug}>
                          <span>Bab {chapter.number} · {chapter.title}</span>
                          {chapter.ujian === 'uas' && <span className={styles.uasMiniTag}>UAS</span>}
                        </li>
                      ))}
                    </ul>
                  )}
                </article>
              ))}
            </div>
          </div>
        </section>

        {/* 4. Cara Beli & Pertanyaan Singkat */}
        <section id="cara-beli" className={styles.bandPaper} aria-labelledby="beli-title">
          <div className="shell">
            <header className={styles.sectionHead}>
              <p className={styles.sectionEyebrow}>Aktivasi akses</p>
              <h2 id="beli-title">Tiga langkah cepat lewat QRIS.</h2>
              <p>
                Bayar sekali sebesar {price}, unggah bukti transfer, lalu masuk memakai kode akses yang dikirim ke emailmu.
              </p>
            </header>

            <div className={styles.purchaseSplit}>
              <ol className={styles.buySteps}>
                <li className={styles.buyStep}>
                  <span className={styles.buyStepIcon} aria-hidden><QrCode size={18} /></span>
                  <div>
                    <span className={styles.buyStepNum}>01 · PEMBAYARAN</span>
                    <strong>Scan QRIS resmi</strong>
                    <p>Buka halaman pembelian, selesaikan transfer, lalu simpan tangkapan layar buktinya.</p>
                  </div>
                </li>
                <li className={styles.buyStep}>
                  <span className={styles.buyStepIcon} aria-hidden><Upload size={18} /></span>
                  <div>
                    <span className={styles.buyStepNum}>02 · VERIFIKASI</span>
                    <strong>Unggah bukti &amp; isi email</strong>
                    <p>Kirim bukti pembayaran lewat formulir singkat agar admin memverifikasi pesananmu.</p>
                  </div>
                </li>
                <li className={styles.buyStep}>
                  <span className={styles.buyStepIcon} aria-hidden><Mail size={18} /></span>
                  <div>
                    <span className={styles.buyStepNum}>03 · AKSES PENUH</span>
                    <strong>Masuk dengan kode akses</strong>
                    <p>Gunakan email dan kode yang diterima di halaman Masuk untuk membuka semua materi dan soal.</p>
                  </div>
                </li>
              </ol>

              <aside className={styles.faqCard} aria-labelledby="faq-title">
                <h3 id="faq-title" className={styles.faqHeading}>Pertanyaan umum</h3>
                <div className={styles.faqList}>
                  <details open>
                    <summary>
                      <span>Apakah satu kode berlaku untuk semua mata kuliah?</span>
                      <ChevronDown size={17} aria-hidden />
                    </summary>
                    <p>
                      Ya. Satu kode akses langsung membuka seluruh catatan kuliah, bank soal otomatis{hasUas ? ', dan peta persiapan UAS' : ''} di {site.name}.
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
          </div>
        </section>

        {/* 5. Penutup / Final Conversion CTA */}
        <section className={styles.closingBand} aria-labelledby="closing-cta-title">
          <div className="shell">
            <div className={styles.closingCard}>
              <div className={styles.closingCopy}>
                <h2 id="closing-cta-title">
                  Belajar lebih tenang dan terarah sepanjang semester.
                </h2>
                <p>
                  Buka catatan kuliah terstruktur, latihan otomatis, dan persiapan ujian dalam satu tempat.
                </p>
              </div>
              <div className={styles.closingActions}>
                <Link className={styles.closingCta} href="/beli">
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
