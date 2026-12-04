import Link from 'next/link';
import {
  ArrowRight, BookOpen, CheckCircle2, ChevronDown,
  FileCheck2, GraduationCap, KeyRound, ListChecks,
  Mail, QrCode, Upload,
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

  return (
    <>
      <SiteHeader variant="landing" />
      <main className={styles.landing}>
        {/* 1. Hero Ringkas Fokus Konversi */}
        <section className={styles.heroSection} aria-labelledby="portal-title">
          <div className={`shell ${styles.heroGrid}`}>
            <div className={styles.heroCopy}>
              <p className={styles.eyebrow}>
                <span className={styles.eyebrowDot} aria-hidden />
                <span>{site.name} · Satu Paket Akses Penuh</span>
              </p>

              <h1 id="portal-title" className={styles.heroTitle}>
                Paham konsep lebih cepat, siap hadapi latihan dan UAS.
              </h1>

              <p className={styles.heroLead}>
                Catatan kuliah berbahasa jernih, pembahasan hitungan langkah demi langkah tanpa melompat, serta bank soal terverifikasi{hasUas ? ' dan arsip persiapan UAS' : ''} — semuanya terbuka dalam satu akses.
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

              <ul className={styles.heroTrustRow} aria-label="Ringkasan ketentuan akses">
                <li>
                  <CheckCircle2 size={15} aria-hidden />
                  <span>Sekali bayar {price} lewat QRIS</span>
                </li>
                <li>
                  <CheckCircle2 size={15} aria-hidden />
                  <span>Mencakup semua {site.courses.length} mata kuliah</span>
                </li>
                {hasUas && (
                  <li>
                    <CheckCircle2 size={15} aria-hidden />
                    <span>Termasuk peta &amp; arsip soal UAS</span>
                  </li>
                )}
              </ul>
            </div>

            <HeroVisual
              siteKey={SITE}
              courseCount={site.courses.length}
              uasChapterCount={totalUasChapters}
            />
          </div>
        </section>

        {/* 2. Section Manfaat & Alur Belajar */}
        <section id="manfaat" className={`${styles.band} ${styles.bandTinted}`} aria-labelledby="manfaat-title">
          <div className="shell">
            <header className={styles.sectionHead}>
              <p className={styles.sectionEyebrow}>Apa yang kamu dapat</p>
              <h2 id="manfaat-title">Satu paket belajar utuh, tanpa lompat-lompat sumber.</h2>
              <p>
                Seluruh materi disusun mengikuti silabus kuliah dan diperiksa ulang agar kamu bisa fokus memahami alur pengerjaan, bukan menebak langkah yang hilang.
              </p>
            </header>

            <div className={styles.benefitGrid}>
              <article className={styles.benefitCard}>
                <span className={styles.benefitIcon} aria-hidden>
                  <BookOpen size={20} />
                </span>
                <h3>Pemahaman konsep bertahap</h3>
                <p>
                  Setiap subbab dibuka dari intuisi nyata, dilengkapi kamus simbol, kotak rumus utama yang menonjol, serta contoh soal maksimal 4–5 langkah ringkas.
                </p>
                <span className={styles.benefitFoot}>
                  <CheckCircle2 size={14} aria-hidden />
                  <span>Bahasa tutor sebaya &amp; anti jebakan umum</span>
                </span>
              </article>

              <article className={styles.benefitCard}>
                <span className={styles.benefitIcon} aria-hidden>
                  <ListChecks size={20} />
                </span>
                <h3>Bank soal terverifikasi otomatis</h3>
                <p>
                  Uji pemahaman lewat soal pilihan ganda, isian numerik, dan benar-salah dengan pemeriksaan langsung, petunjuk bertahap, dan pembahasan lengkap.
                </p>
                <span className={styles.benefitFoot}>
                  <CheckCircle2 size={14} aria-hidden />
                  <span>Progres &amp; ulang soal salah tersimpan</span>
                </span>
              </article>

              <article className={styles.benefitCard}>
                <span className={`${styles.benefitIcon} ${styles.benefitIconAccent}`} aria-hidden>
                  <GraduationCap size={20} />
                </span>
                <h3>{hasUas ? 'Persiapan & arsip UAS terpadu' : 'Struktur belajar siap ujian'}</h3>
                <p>
                  {hasUas
                    ? 'Setelah akses aktif, kamu langsung mendapatkan peta bab sesudah UTS, penanda Fokus UAS di tiap materi, dan adaptasi arsip soal UAS tahun lalu.'
                    : 'Setelah akses aktif, seluruh bab dan latihan tersusun berurutan sehingga mudah dipakai untuk review rutin maupun persiapan ujian akhir.'}
                </p>
                <span className={styles.benefitFoot}>
                  <CheckCircle2 size={14} aria-hidden />
                  <span>{hasUas ? `Mencakup ${totalUasChapters} bab fokus UAS` : 'Terbuka penuh dalam 1 kode akses'}</span>
                </span>
              </article>
            </div>

            <div className={styles.flowStrip} aria-label="Alur belajar di dalam portal">
              <div className={styles.flowStripHead}>
                <strong>Alur belajar di setiap subbab</strong>
                <span>Dirancang agar cepat dipindai sebelum kuis &amp; ujian</span>
              </div>
              <ol className={styles.flowSteps}>
                <li className={styles.flowStep}>
                  <span className={styles.flowNum}>01</span>
                  <strong>Tangkap intuisi</strong>
                  <p>Pahami konteks masalah nyata sebelum masuk ke simbol formal.</p>
                </li>
                <li className={styles.flowStep}>
                  <span className={styles.flowNum}>02</span>
                  <strong>Bedah rumus utama</strong>
                  <p>Pahami arti tiap notasi dan syarat pakainya dalam satu kotak jelas.</p>
                </li>
                <li className={styles.flowStep}>
                  <span className={styles.flowNum}>03</span>
                  <strong>Ikuti contoh soal</strong>
                  <p>Pelajari langkah perhitungan utuh dan bandingkan jebakan keliru vs tepat.</p>
                </li>
                <li className={styles.flowStep}>
                  <span className={styles.flowNum}>04</span>
                  <strong>Latihan &amp; siap UAS</strong>
                  <p>Kerjakan bank soal otomatis untuk memastikan konsep benar-benar nempel.</p>
                </li>
              </ol>
            </div>
          </div>
        </section>

        {/* 3. Cakupan Mata Kuliah dalam Paket */}
        <section id="mata-kuliah" className={styles.band} aria-labelledby="matkul-title">
          <div className="shell">
            <header className={styles.sectionHead}>
              <p className={styles.sectionEyebrow}>Cakupan paket</p>
              <h2 id="matkul-title">{site.courses.length} mata kuliah dalam satu akses {price}.</h2>
              <p>
                Tidak perlu membeli per bab atau per mata kuliah. Satu kode akses membuka seluruh modul dan latihan di {site.name}.
              </p>
            </header>

            <div className={styles.courseGrid}>
              {courseSummaries.map((course) => (
                <article key={course.slug} className={styles.courseCard} data-color={course.color}>
                  <div className={styles.courseTop}>
                    <span className={styles.courseMarker}>
                      <span className={styles.courseDot} aria-hidden />
                      <span>Termasuk paket</span>
                    </span>
                    {course.totalChapters > 0 && (
                      <span className={styles.courseCount}>
                        {course.totalChapters} bab{course.uasCount > 0 ? ` · ${course.uasCount} UAS` : ''}
                      </span>
                    )}
                  </div>

                  <h3>{course.title}</h3>

                  <p className={styles.courseSummary}>
                    {course.uasCount > 0
                      ? `Materi lengkap dari awal semester hingga ${course.uasCount} bab fokus UAS, dilengkapi latihan terverifikasi.`
                      : 'Materi tersusun per bab dengan penjelasan jernih, ringkasan inti, dan latihan evaluasi otomatis.'}
                  </p>

                  {course.previewChapters.length > 0 && (
                    <ul className={styles.chapterPreview} aria-label={`Contoh cakupan bab ${course.title}`}>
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

        {/* 4. Cara Beli Akses & Pertanyaan Singkat */}
        <section id="cara-beli" className={`${styles.band} ${styles.bandTinted}`} aria-labelledby="beli-title">
          <div className="shell">
            <header className={styles.sectionHead}>
              <p className={styles.sectionEyebrow}>Aktivasi cepat</p>
              <h2 id="beli-title">Tiga langkah membuka akses penuh.</h2>
              <p>
                Pembayaran dilakukan satu kali via QRIS sebesar {price}, diverifikasi admin, lalu kode akses langsung dikirim ke emailmu.
              </p>
            </header>

            <div className={styles.purchaseSplit}>
              <ol className={styles.buySteps}>
                <li className={styles.buyStep}>
                  <span className={styles.buyStepIcon} aria-hidden><QrCode size={19} /></span>
                  <div>
                    <span className={styles.buyStepNum}>LANGKAH 01</span>
                    <strong>Bayar {price} lewat QRIS</strong>
                    <p>Buka halaman pembelian, scan QRIS resmi, lalu simpan tangkapan layar bukti bayar.</p>
                  </div>
                </li>
                <li className={styles.buyStep}>
                  <span className={styles.buyStepIcon} aria-hidden><Upload size={19} /></span>
                  <div>
                    <span className={styles.buyStepNum}>LANGKAH 02</span>
                    <strong>Unggah bukti &amp; isi email</strong>
                    <p>Kirim bukti pembayaran agar admin memverifikasi pesanan dan menyiapkan kode aksesmu.</p>
                  </div>
                </li>
                <li className={styles.buyStep}>
                  <span className={styles.buyStepIcon} aria-hidden><Mail size={19} /></span>
                  <div>
                    <span className={styles.buyStepNum}>LANGKAH 03</span>
                    <strong>Masuk dengan kode akses</strong>
                    <p>Masukkan email dan kode akses dari emailmu di halaman Masuk untuk membuka semua materi &amp; soal.</p>
                  </div>
                </li>
              </ol>

              <aside className={styles.faqCard} aria-labelledby="faq-title">
                <h3 id="faq-title" className={styles.faqHeading}>Pertanyaan sebelum membeli</h3>
                <div className={styles.faqList}>
                  <details open>
                    <summary>
                      <span>Apa saja yang dibuka dengan akses {price}?</span>
                      <ChevronDown size={17} aria-hidden />
                    </summary>
                    <p>
                      Kamu mendapatkan akses penuh ke seluruh {site.courses.length} mata kuliah di {site.name}, lengkap dengan pembahasan contoh langkah demi langkah, bank soal otomatis{hasUas ? ', serta peta materi dan arsip soal UAS' : ''}.
                    </p>
                  </details>
                  <details>
                    <summary>
                      <span>Sudah punya kode akses, masuk lewat mana?</span>
                      <ChevronDown size={17} aria-hidden />
                    </summary>
                    <p>
                      Langsung buka halaman <Link href="/masuk">Masuk / Cek akses</Link> lalu masukkan email pembelian dan kode akses yang kamu terima.
                    </p>
                  </details>
                  <details>
                    <summary>
                      <span>Bagaimana cara memantau status pembayaran saya?</span>
                      <ChevronDown size={17} aria-hidden />
                    </summary>
                    <p>
                      Setelah mengunggah bukti QRIS, kamu akan menerima nomor pesanan yang bisa dicek kapan saja melalui halaman <Link href="/status">Status pesanan</Link>.
                    </p>
                  </details>
                </div>
              </aside>
            </div>
          </div>
        </section>

        {/* 5. Section Penutup / Final Conversion CTA */}
        <section className={styles.closingBand} aria-labelledby="closing-cta-title">
          <div className="shell">
            <div className={styles.closingCard}>
              <div className={styles.closingCopy}>
                <p className={styles.closingEyebrow}>Akses penuh {site.name}</p>
                <h2 id="closing-cta-title">
                  Buka seluruh materi, bank soal, dan persiapan UAS hari ini.
                </h2>
                <p>
                  Cukup {price} sekali bayar untuk belajar lebih tenang dan terstruktur sepanjang semester tanpa pusing mencari catatan terpisah.
                </p>
              </div>
              <div className={styles.closingActions}>
                <Link className={styles.primaryCta} href="/beli">
                  <FileCheck2 size={18} aria-hidden />
                  <span>Beli akses {price}</span>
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
