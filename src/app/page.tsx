import Link from 'next/link';
import {
  ArrowRight, BookOpen, CheckCircle2, ChevronDown, ChevronRight,
  GraduationCap, KeyRound, Lightbulb, ListChecks, Mail, QrCode, Upload,
} from 'lucide-react';
import { SiteHeader } from '@/components/ui/site-header';
import { CHAPTERS, getUasChapters } from '@/config/curriculum';
import { formatRupiah, SITE, site } from '@/config/sites';
import styles from './home.module.css';

const COURSE_ICONS: Record<string, { src: string; alt: string }> = {
  kalkulus: {
    src: '/images/home/icon-kalkulus.png',
    alt: 'Ilustrasi kurva integral dan pensil untuk Kalkulus I',
  },
  'aljabar-linier': {
    src: '/images/home/icon-aljabar.png',
    alt: 'Ilustrasi bidang vektor dan matriks untuk Aljabar Linear',
  },
  msp: {
    src: '/images/home/icon-msp.png',
    alt: 'Ilustrasi kurva distribusi normal untuk Metode Statistika Parametrik',
  },
};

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
      iconAsset: COURSE_ICONS[course.slug] ?? null,
    };
  });

  const highlights = [
    {
      tone: 'teal' as const,
      Icon: Lightbulb,
      title: 'Bahasa jernih & runtut',
      body: 'Analogi sederhana, arti simbol jelas, dan contoh pembahasan langkah demi langkah tanpa lompatan.',
    },
    {
      tone: 'blue' as const,
      Icon: ListChecks,
      title: 'Latihan soal auto-cek',
      body: 'Pilihan ganda, isian numerik, dan benar-salah dengan pemeriksaan instan serta fitur ulang soal salah.',
    },
    {
      tone: 'amber' as const,
      Icon: GraduationCap,
      title: hasUas ? 'Terarah ke persiapan UAS' : 'Siap evaluasi ujian',
      body: hasUas
        ? `Peta ${totalUasChapters} bab sesudah UTS, penanda topik kunci, dan adaptasi arsip soal UAS dalam satu akun.`
        : 'Seluruh bab dan latihan tersusun berurutan dengan pencatatan progres otomatis untuk review ujian.',
    },
  ];

  const activationSteps = [
    {
      num: '1',
      Icon: QrCode,
      title: `Scan QRIS ${price}`,
      body: 'Transfer sekali di halaman pembelian.',
    },
    {
      num: '2',
      Icon: Upload,
      title: 'Verifikasi & kode akses',
      body: 'Unggah bukti, kode langsung dikirim ke email.',
    },
    {
      num: '3',
      Icon: Mail,
      title: `Akses penuh ${site.courses.length} matkul`,
      body: 'Masuk & buka semua catatan serta latihan.',
    },
  ];

  return (
    <>
      <SiteHeader variant="landing" />
      <main className={styles.landing}>
        {/* 1. Fresh Deep Teal Hero + Clean Mascot */}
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
                  <ArrowRight size={18} aria-hidden />
                </Link>
                <Link className={styles.heroSecondaryLink} href="/masuk">
                  <KeyRound size={15} aria-hidden />
                  <span>Masuk / Cek akses</span>
                </Link>
              </div>

              <p className={styles.heroFootnote}>
                <CheckCircle2 size={15} aria-hidden />
                <span>
                  Sekali bayar via QRIS &middot; Buka semua {site.courses.length} mata kuliah
                  {hasUas ? ` · ${totalUasChapters} bab fokus UAS` : ''}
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
                decoding="async"
              />
            </div>
          </div>
        </section>

        {/* 2. Clean 3-Point Value Strip (No Card Boxes, No 01-04 Clutter) */}
        <section id="manfaat" className={styles.valueBand} aria-label="Keunggulan utama belajar">
          <div className="shell">
            <ul className={styles.valueRow}>
              {highlights.map((item) => {
                const Icon = item.Icon;
                return (
                  <li key={item.title} className={styles.valueItem}>
                    <span className={styles.valueIcon} data-tone={item.tone} aria-hidden>
                      <Icon size={20} />
                    </span>
                    <div className={styles.valueText}>
                      <h2>{item.title}</h2>
                      <p>{item.body}</p>
                    </div>
                  </li>
                );
              })}
            </ul>
          </div>
        </section>

        {/* 3. Featured Course Catalog (Main Focus with 2D Vector Icons) */}
        <section id="mata-kuliah" className={styles.catalogBand} aria-labelledby="matkul-title">
          <div className="shell">
            <header className={styles.sectionHead}>
              <p className={styles.sectionEyebrow}>Katalog mata kuliah</p>
              <h2 id="matkul-title">Semua mata kuliah terbuka dalam satu akses.</h2>
              <p>
                Tidak dijual terpisah per bab. Satu kode langsung membuka catatan, pembahasan contoh, dan bank latihan berikut.
              </p>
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
                        width={512}
                        height={480}
                        className={styles.courseIconImg}
                        loading="lazy"
                        decoding="async"
                      />
                    ) : (
                      <span className={styles.courseFallbackIcon} aria-hidden>
                        <BookOpen size={44} />
                      </span>
                    )}
                  </div>

                  <div className={styles.courseBody}>
                    {course.totalChapters > 0 && (
                      <p className={styles.courseMeta} data-color={course.color}>
                        {course.totalChapters} bab{course.uasCount > 0 ? ` · ${course.uasCount} fokus UAS` : ''}
                      </p>
                    )}

                    <h3>{course.title}</h3>
                    <p className={styles.courseSummary}>{course.summary}</p>

                    {course.previewChapters.length > 0 && (
                      <div className={styles.chapterBlock}>
                        <p className={styles.chapterLabel}>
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
              <div className={styles.activationIntro}>
                <p className={styles.sectionEyebrow}>Aktivasi akses</p>
                <h2 id="beli-title">Tiga langkah cepat lewat QRIS.</h2>
              </div>

              <ol className={styles.flowStrip}>
                {activationSteps.map((step, index) => {
                  const Icon = step.Icon;
                  return (
                    <li key={step.num} className={styles.flowStep}>
                      <div className={styles.flowContent}>
                        <span className={styles.flowIcon} aria-hidden>
                          <Icon size={18} />
                        </span>
                        <div className={styles.flowText}>
                          <strong>{step.title}</strong>
                          <span>{step.body}</span>
                        </div>
                      </div>
                      {index < activationSteps.length - 1 && (
                        <ChevronRight size={18} className={styles.flowArrow} aria-hidden />
                      )}
                    </li>
                  );
                })}
              </ol>
            </div>

            <div className={styles.faqSection} aria-labelledby="faq-title">
              <div className={styles.faqHeaderCol}>
                <p className={styles.sectionEyebrow}>Tanya jawab</p>
                <h3 id="faq-title" className={styles.faqHeading}>Pertanyaan sebelum membeli</h3>
                <p className={styles.faqLead}>Ringkasan hal penting soal pembayaran QRIS dan aktivasi kode akses.</p>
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
            </div>
          </div>
        </section>

        {/* 5. Clean, Bold Closing CTA Banner */}
        <section className={styles.closingBand} aria-labelledby="closing-cta-title">
          <div className="shell">
            <div className={styles.closingCard}>
              <div className={styles.closingCopy}>
                <h2 id="closing-cta-title">
                  Belajar lebih tenang, runtut, dan siap hadapi ujian.
                </h2>
                <p>
                  Buka seluruh catatan kuliah, latihan auto-cek, dan persiapan UAS dalam satu akses penuh.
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
