import Link from 'next/link';
import {
  ArrowRight, BookOpen, CheckCircle2, ChevronDown, ChevronRight,
  GraduationCap, KeyRound, Lightbulb, ListChecks, Mail, QrCode, Upload,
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
      title: 'Bank latihan soal auto-cek',
      body: 'Pilihan ganda, isian numerik, dan benar-salah dengan koreksi instan, petunjuk bertahap, dan ulang soal salah.',
    },
    {
      tone: 'amber' as const,
      Icon: GraduationCap,
      title: hasUas ? 'Terarah ke persiapan UAS' : 'Siap evaluasi ujian',
      body: hasUas
        ? `Peta ${totalUasChapters} bab sesudah UTS, penanda topik yang sering keluar, dan adaptasi arsip soal UAS tahun lalu.`
        : 'Seluruh bab dan latihan tersusun berurutan dengan pencatatan progres otomatis untuk review sebelum ujian.',
    },
  ];

  const activationSteps = [
    {
      num: '1',
      Icon: QrCode,
      title: `Scan QRIS ${price}`,
      body: 'Bayar sekali di halaman pembelian.',
    },
    {
      num: '2',
      Icon: Upload,
      title: 'Unggah bukti bayar',
      body: 'Kode akses dikirim langsung ke email.',
    },
    {
      num: '3',
      Icon: Mail,
      title: `Buka ${site.courses.length} mata kuliah`,
      body: 'Masuk dan mulai baca semua materi.',
    },
  ];

  return (
    <>
      <SiteHeader variant="landing" />
      <main id="konten-utama" className={styles.landing}>
        {/* 1. Signature Deep Forest Emerald Hero + Clean Mascot */}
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
                  {hasUas ? ` · ${totalUasChapters} fokus UAS` : ''}
                </span>
              </p>
            </div>

            <div className={styles.heroMascotWrap}>
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src="/images/home/mascot-hero.png"
                alt={SITE === 'statistika' ? 'Maskot burung hantu Ruang Statistika membawa buku ajar' : 'Maskot belajar portal kuliah'}
                width={960}
                height={916}
                className={styles.heroMascot}
                loading="eager"
                fetchPriority="high"
                decoding="async"
              />
            </div>
          </div>
        </section>

        {/* 2. Warm Editorial Value Band (Asymmetric Split — Zero Cards) */}
        <section id="keunggulan" className={styles.valueBand} aria-labelledby="keunggulan-title">
          <div className={`shell ${styles.valueSplit}`}>
            <div className={styles.valueIntro}>
              <h2 id="keunggulan-title">
                Dirancang khusus buat ritme belajar mahasiswa {SITE === 'statistika' ? 'statistika' : 'kuliah'}.
              </h2>
              <p>
                Bukan sekadar ringkasan slide dosen—setiap subbab disusun agar kamu paham logika di balik rumus sebelum masuk ke latihan.
              </p>
            </div>

            <ul className={styles.valueList}>
              {highlights.map((item) => {
                const Icon = item.Icon;
                return (
                  <li key={item.title} className={styles.valueItem}>
                    <span className={styles.valueIcon} data-tone={item.tone} aria-hidden="true">
                      <Icon size={20} />
                    </span>
                    <div className={styles.valueText}>
                      <h3>{item.title}</h3>
                      <p>{item.body}</p>
                    </div>
                  </li>
                );
              })}
            </ul>
          </div>
        </section>

        {/* 3. Featured Course Catalog (Crisp White Band + Real 2D Vector Icons) */}
        <section id="mata-kuliah" className={styles.catalogBand} aria-labelledby="matkul-title">
          <div className="shell">
            <header className={styles.catalogHead}>
              <div>
                <h2 id="matkul-title">Semua mata kuliah terbuka dalam satu akses.</h2>
                <p>
                  Tidak dijual terpisah per bab. Satu kode langsung membuka catatan kuliah, contoh pembahasan, dan latihan di bawah ini.
                </p>
              </div>
              <Link className={styles.catalogInlineCta} href="/beli">
                <span>Lihat cara beli ({price})</span>
                <ArrowRight size={16} aria-hidden="true" />
              </Link>
            </header>

            <div className={styles.courseGrid}>
              {courseSummaries.map((course) => (
                <article key={course.slug} className={styles.courseCard} data-color={course.color}>
                  <div className={styles.courseStage} data-color={course.color}>
                    {course.iconAsset ? (
                      /* eslint-disable-next-line @next/next/no-img-element */
                      <img
                        src={course.iconAsset.src}
                        alt={course.iconAsset.alt}
                        width={course.iconAsset.width}
                        height={course.iconAsset.height}
                        className={styles.courseIconImg}
                        loading="lazy"
                        decoding="async"
                      />
                    ) : (
                      <span className={styles.courseFallbackIcon} aria-hidden="true">
                        <BookOpen size={44} />
                      </span>
                    )}
                  </div>

                  <div className={styles.courseBody}>
                    <div className={styles.courseTitleRow}>
                      <h3>{course.title}</h3>
                      {course.totalChapters > 0 && (
                        <span className={styles.courseCountPill} data-color={course.color}>
                          {course.totalChapters} bab{course.uasCount > 0 ? ` · ${course.uasCount} UAS` : ''}
                        </span>
                      )}
                    </div>

                    <p className={styles.courseSummary}>{course.summary}</p>

                    {course.previewChapters.length > 0 && (
                      <div className={styles.chapterBlock}>
                        <p className={styles.chapterLabel}>
                          {course.uasCount > 0 ? 'Sorotan bab fokus UAS' : 'Sorotan cakupan bab'}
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
                  </div>
                </article>
              ))}
            </div>
          </div>
        </section>

        {/* 4. Compact Horizontal QRIS Flow + Clean 2-Column FAQ */}
        <section id="cara-beli" className={styles.activationBand} aria-labelledby="beli-title">
          <div className="shell">
            <div className={styles.activationBox}>
              <div className={styles.activationHeader}>
                <h2 id="beli-title">Tiga langkah cepat aktivasi lewat QRIS.</h2>
                <Link className={styles.activationAction} href="/beli">
                  <span>Beli akses {price}</span>
                  <ArrowRight size={16} aria-hidden="true" />
                </Link>
              </div>

              <ol className={styles.flowStrip}>
                {activationSteps.map((step, index) => {
                  const Icon = step.Icon;
                  return (
                    <li key={step.num} className={styles.flowStep}>
                      <div className={styles.flowContent}>
                        <span className={styles.flowIcon} aria-hidden="true">
                          <Icon size={18} />
                        </span>
                        <div className={styles.flowText}>
                          <strong>{step.title}</strong>
                          <span>{step.body}</span>
                        </div>
                      </div>
                      {index < activationSteps.length - 1 && (
                        <ChevronRight size={18} className={styles.flowArrow} aria-hidden="true" />
                      )}
                    </li>
                  );
                })}
              </ol>
            </div>

            <div className={styles.faqSection} aria-labelledby="faq-title">
              <div className={styles.faqHeaderCol}>
                <h2 id="faq-title" className={styles.faqHeading}>Pertanyaan sebelum membeli</h2>
                <p className={styles.faqLead}>Ringkasan hal penting soal pembayaran QRIS, pengiriman kode, dan masa aktif akses.</p>
              </div>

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
          </div>
        </section>

        {/* 5. High-Contrast Forest Emerald Closing CTA Banner */}
        <section className={styles.closingBand} aria-labelledby="closing-cta-title">
          <div className="shell">
            <div className={styles.closingCard}>
              <div className={styles.closingCopy}>
                <h2 id="closing-cta-title">
                  Belajar lebih tenang, runtut, dan siap hadapi ujian.
                </h2>
                <p>
                  Buka seluruh catatan kuliah, latihan auto-cek, dan persiapan UAS dalam satu akses penuh tanpa biaya langganan bulanan.
                </p>
              </div>

              <div className={styles.closingActions}>
                <Link className={styles.heroPrimaryCta} href="/beli">
                  <span>Beli akses {price}</span>
                  <ArrowRight size={18} aria-hidden="true" />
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
