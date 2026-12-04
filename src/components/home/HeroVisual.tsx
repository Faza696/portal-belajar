import styles from '@/app/home.module.css';

export function HeroVisual({ siteKey, courseCount, uasChapterCount }: {
  siteKey: 'statistika' | 'umum';
  courseCount: number;
  uasChapterCount: number;
}) {
  if (siteKey === 'statistika') {
    return (
      <figure className={styles.visualFrame} aria-label="Pratinjau visual struktur modul dan kurva uji hipotesis Ruang Statistika">
        <div className={styles.visualTopBar}>
          <div className={styles.visualDots} aria-hidden>
            <span />
            <span />
            <span />
          </div>
          <span className={styles.visualCaptionTop}>Modul 9.2 · Uji Z Satu Rataan</span>
          <span className={styles.visualTag}>Paket Penuh</span>
        </div>

        <div className={styles.visualCanvas}>
          <div className={styles.visualMetaRow}>
            <span>Kurva Normal Baku N(0, 1)</span>
            <span className={styles.visualMono}>α = 0,05 · Dua Sisi</span>
          </div>

          <svg
            className={styles.visualSvg}
            viewBox="0 0 440 205"
            role="img"
            aria-label="Diagram kurva normal baku dengan daerah penolakan ekor kiri dan kanan di batas minus 1,96 dan plus 1,96 serta titik Z hitung minus 2,00"
          >
            {/* Subtle horizontal reference grid */}
            <g className={styles.svgGrid}>
              <line x1="24" y1="36" x2="416" y2="36" />
              <line x1="24" y1="78" x2="416" y2="78" />
              <line x1="24" y1="120" x2="416" y2="120" />
            </g>

            {/* Left rejection tail (z < -1.96) */}
            <path
              className={styles.svgTailFill}
              d="M 28 162 C 52 162, 74 159, 96 146 L 116 130 L 116 162 Z"
            />
            {/* Right rejection tail (z > +1.96) */}
            <path
              className={styles.svgTailFill}
              d="M 324 130 L 344 146 C 366 159, 388 162, 412 162 L 324 162 Z"
            />

            {/* Main acceptance area subtle fill */}
            <path
              className={styles.svgBodyFill}
              d="M 116 162 L 116 130 C 148 96, 178 36, 220 36 C 262 36, 292 96, 324 130 L 324 162 Z"
            />

            {/* Bell curve stroke */}
            <path
              className={styles.svgCurve}
              d="M 28 162 C 60 162, 84 156, 116 130 C 148 96, 178 36, 220 36 C 262 36, 292 96, 324 130 C 356 156, 380 162, 412 162"
            />

            {/* Baseline axis */}
            <line className={styles.svgAxis} x1="20" y1="162" x2="420" y2="162" />

            {/* Mean center line */}
            <line className={styles.svgCenterLine} x1="220" y1="30" x2="220" y2="162" />

            {/* Critical value vertical lines */}
            <line className={styles.svgCritLine} x1="116" y1="112" x2="116" y2="162" />
            <line className={styles.svgCritLine} x1="324" y1="112" x2="324" y2="162" />

            {/* Observed Z_hitung = -2.00 marker inside left tail */}
            <line className={styles.svgObsLine} x1="100" y1="74" x2="100" y2="162" />
            <circle className={styles.svgObsDot} cx="100" cy="144" r="4.5" />

            {/* Callout badge for Z_hitung */}
            <g transform="translate(36, 48)">
              <rect className={styles.svgCalloutBg} x="0" y="0" width="108" height="24" rx="6" />
              <text className={styles.svgCalloutText} x="54" y="15.5" textAnchor="middle">
                Z = −2,00 (Tolak H₀)
              </text>
            </g>

            {/* Center region label */}
            <text className={styles.svgRegionLabel} x="220" y="114" textAnchor="middle">
              1 − α = 95%
            </text>
            <text className={styles.svgRegionSub} x="220" y="130" textAnchor="middle">
              Daerah gagal tolak H₀
            </text>

            {/* Tail labels */}
            <text className={styles.svgTailLabel} x="68" y="151" textAnchor="middle">α/2</text>
            <text className={styles.svgTailLabel} x="366" y="151" textAnchor="middle">α/2</text>

            {/* Axis labels */}
            <text className={styles.svgTickText} x="116" y="180" textAnchor="middle">−1,96</text>
            <text className={styles.svgTickTextBold} x="220" y="180" textAnchor="middle">0 (μ₀)</text>
            <text className={styles.svgTickText} x="324" y="180" textAnchor="middle">+1,96</text>
            <text className={styles.svgAxisHint} x="220" y="197" textAnchor="middle">
              Statistik Uji Z = (X̄ − μ₀) / (σ / √n)
            </text>
          </svg>
        </div>

        <div className={styles.visualFormulaRow}>
          <div className={styles.visualFormulaCode}>
            <span className={styles.visualFormulaLabel}>Langkah 5 · Hitungan Terverifikasi</span>
            <code>Z = (2,84 − 3,00) / (0,8 / √100) = −2,00</code>
          </div>
          <span className={styles.visualResultBadge}>p = 0,0456</span>
        </div>

        <div className={styles.visualFooterGrid}>
          <div className={styles.visualFootStat}>
            <strong>{courseCount} Matkul</strong>
            <span>Kalkulus, Aljabar, MSP</span>
          </div>
          <div className={styles.visualFootStat}>
            <strong>{uasChapterCount} Bab UAS</strong>
            <span>Peta &amp; arsip soal UAS</span>
          </div>
          <div className={styles.visualFootStat}>
            <strong>Auto-Cek</strong>
            <span>Latihan + pembahasan</span>
          </div>
        </div>
      </figure>
    );
  }

  return (
    <figure className={styles.visualFrame} aria-label="Pratinjau visual struktur modul belajar terstruktur">
      <div className={styles.visualTopBar}>
        <div className={styles.visualDots} aria-hidden>
          <span />
          <span />
          <span />
        </div>
        <span className={styles.visualCaptionTop}>Alur Modul Terstruktur</span>
        <span className={styles.visualTag}>Paket Penuh</span>
      </div>

      <div className={styles.visualCanvas}>
        <div className={styles.visualMetaRow}>
          <span>Kerangka Belajar Per Subbab</span>
          <span className={styles.visualMono}>4 Tahap Terukur</span>
        </div>

        <svg
          className={styles.visualSvg}
          viewBox="0 0 440 205"
          role="img"
          aria-label="Diagram alur belajar empat tahap: pemetaan konsep, ringkasan inti, latihan soal otomatis, dan kesiapan ujian"
        >
          <g className={styles.svgGrid}>
            <line x1="24" y1="54" x2="416" y2="54" />
            <line x1="24" y1="106" x2="416" y2="106" />
            <line x1="24" y1="158" x2="416" y2="158" />
          </g>

          {/* Connecting path */}
          <path
            className={styles.svgCurve}
            d="M 64 148 C 120 148, 134 114, 174 114 C 214 114, 230 78, 276 78 C 322 78, 336 48, 384 48"
          />

          {/* Step nodes */}
          <circle className={styles.svgObsDot} cx="64" cy="148" r="7" />
          <circle className={styles.svgObsDot} cx="174" cy="114" r="7" />
          <circle className={styles.svgObsDot} cx="276" cy="78" r="7" />
          <circle className={styles.svgObsDot} cx="384" cy="48" r="8" />

          <text className={styles.svgTickTextBold} x="64" y="176" textAnchor="middle">1. Konsep</text>
          <text className={styles.svgTickTextBold} x="174" y="142" textAnchor="middle">2. Inti Materi</text>
          <text className={styles.svgTickTextBold} x="276" y="106" textAnchor="middle">3. Latihan</text>
          <text className={styles.svgTickTextBold} x="384" y="76" textAnchor="middle">4. Siap Ujian</text>
        </svg>
      </div>

      <div className={styles.visualFooterGrid}>
        <div className={styles.visualFootStat}>
          <strong>{courseCount} Matkul</strong>
          <span>Tersusun rapi per bab</span>
        </div>
        <div className={styles.visualFootStat}>
          <strong>Ringkas</strong>
          <span>Mudah dipindai mata</span>
        </div>
        <div className={styles.visualFootStat}>
          <strong>Auto-Cek</strong>
          <span>Latihan + pembahasan</span>
        </div>
      </div>
    </figure>
  );
}
