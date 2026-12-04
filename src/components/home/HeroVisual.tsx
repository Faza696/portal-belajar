import { BookOpen, CheckCircle2, Flame, Lightbulb, ListChecks } from 'lucide-react';
import styles from '@/app/home.module.css';

export function HeroVisual({ siteKey }: { siteKey: 'statistika' | 'umum' }) {
  if (siteKey === 'statistika') {
    return (
      <div className={styles.previewStack} aria-label="Cuplikan tampilan catatan kuliah dan latihan soal otomatis">
        {/* Top Card: Realistic Mini Lesson Note Preview */}
        <article className={styles.previewNote}>
          <div className={styles.previewNoteBar}>
            <span className={styles.previewCrumb}>
              <BookOpen size={13} aria-hidden />
              <span>MSP · Subbab 9.2</span>
            </span>
            <span className={styles.previewUasPill}>
              <Flame size={11} aria-hidden />
              <span>Fokus UAS</span>
            </span>
          </div>

          <h2 className={styles.previewNoteTitle}>Uji Z Satu Rataan</h2>

          <div className={styles.previewCallout}>
            <span className={styles.previewCalloutPill}>
              <Lightbulb size={12} aria-hidden />
              <span>Bahasa Gampang</span>
            </span>
            <p>
              Sebelum menolak klaim pabrik, ukur dulu selisih sampel memakai &ldquo;penggaris&rdquo; galat baku{' '}
              <span className={styles.previewInlineMath}>&sigma; / &radic;n</span>.
            </p>
          </div>

          <div className={styles.previewCompare}>
            <div className={styles.previewCompareWrong}>
              <strong>Keliru</strong>
              <span>Langsung membagi selisih dengan &sigma; populasi saja.</span>
            </div>
            <div className={styles.previewCompareRight}>
              <strong>Tepat</strong>
              <span>Gunakan &sigma;/&radic;n karena yang diuji adalah rataan sampel.</span>
            </div>
          </div>
        </article>

        {/* Bottom Card: Realistic Auto-Check Exercise Preview */}
        <article className={styles.previewQuiz}>
          <div className={styles.previewQuizHead}>
            <span className={styles.previewQuizBadge}>
              <ListChecks size={13} aria-hidden />
              <span>Latihan No. 3</span>
            </span>
            <span className={styles.previewQuizMeta}>Pilihan ganda · Auto-cek</span>
          </div>

          <p className={styles.previewQuizQuestion}>
            Simpangan baku populasi &sigma; diketahui dan ukuran sampel n = 100. Uji mana yang tepat untuk menguji rataan?
          </p>

          <div className={styles.previewOptions} aria-hidden>
            <div className={styles.previewOption}>
              <span className={styles.previewOptKey}>A</span>
              <span>Uji t satu rataan</span>
            </div>
            <div className={`${styles.previewOption} ${styles.previewOptionCorrect}`}>
              <span className={styles.previewOptKey}>B</span>
              <span>Uji Z satu rataan</span>
              <CheckCircle2 size={15} className={styles.previewOptCheck} />
            </div>
          </div>

          <div className={styles.previewFeedback}>
            <CheckCircle2 size={14} aria-hidden />
            <span>
              <strong>Jawaban benar.</strong> &sigma; diketahui dan n &gt; 30 memenuhi syarat Uji Z.
            </span>
          </div>
        </article>
      </div>
    );
  }

  return (
    <div className={styles.previewStack} aria-label="Cuplikan tampilan catatan kuliah dan latihan soal otomatis">
      <article className={styles.previewNote}>
        <div className={styles.previewNoteBar}>
          <span className={styles.previewCrumb}>
            <BookOpen size={13} aria-hidden />
            <span>Bahasa Indonesia · Bab 2</span>
          </span>
          <span className={styles.previewReadyPill}>Ringkasan Inti</span>
        </div>

        <h2 className={styles.previewNoteTitle}>Kalimat Efektif dalam Karya Ilmiah</h2>

        <div className={styles.previewCallout}>
          <span className={styles.previewCalloutPill}>
            <Lightbulb size={12} aria-hidden />
            <span>Inti Konsep</span>
          </span>
          <p>
            Kalimat efektif memiliki subjek-predikat jelas, hemat kata, dan menjaga kesejajaran bentuk di tiap rincian.
          </p>
        </div>

        <div className={styles.previewCompare}>
          <div className={styles.previewCompareWrong}>
            <strong>Keliru</strong>
            <span>&ldquo;Bagi mahasiswa diharapkan mengumpulkan laporan.&rdquo;</span>
          </div>
          <div className={styles.previewCompareRight}>
            <strong>Tepat</strong>
            <span>&ldquo;Mahasiswa diharapkan mengumpulkan laporan.&rdquo;</span>
          </div>
        </div>
      </article>

      <article className={styles.previewQuiz}>
        <div className={styles.previewQuizHead}>
          <span className={styles.previewQuizBadge}>
            <ListChecks size={13} aria-hidden />
            <span>Latihan No. 2</span>
          </span>
          <span className={styles.previewQuizMeta}>Pilihan ganda · Auto-cek</span>
        </div>

        <p className={styles.previewQuizQuestion}>
          Unsur apa yang hilang bila kalimat diawali kata depan sebelum subjek?
        </p>

        <div className={styles.previewOptions} aria-hidden>
          <div className={styles.previewOption}>
            <span className={styles.previewOptKey}>A</span>
            <span>Keterangan waktu</span>
          </div>
          <div className={`${styles.previewOption} ${styles.previewOptionCorrect}`}>
            <span className={styles.previewOptKey}>B</span>
            <span>Kejelasan subjek kalimat</span>
            <CheckCircle2 size={15} className={styles.previewOptCheck} />
          </div>
        </div>

        <div className={styles.previewFeedback}>
          <CheckCircle2 size={14} aria-hidden />
          <span>
            <strong>Jawaban benar.</strong> Kata depan mengubah subjek menjadi keterangan.
          </span>
        </div>
      </article>
    </div>
  );
}
