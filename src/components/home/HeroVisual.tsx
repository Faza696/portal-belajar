import { BarChart3, Layers } from 'lucide-react';
import styles from '@/app/home.module.css';

export function HeroVisual({ siteKey, courseCount, uasChapterCount }: {
  siteKey: 'statistika' | 'umum';
  courseCount: number;
  uasChapterCount: number;
}) {
  if (siteKey === 'statistika') {
    const bars = [
      { x: 46, y: 146, h: 16, peak: false },
      { x: 84, y: 132, h: 30, peak: false },
      { x: 122, y: 108, h: 54, peak: false },
      { x: 160, y: 74, h: 88, peak: true },
      { x: 198, y: 48, h: 114, peak: true },
      { x: 236, y: 74, h: 88, peak: true },
      { x: 274, y: 108, h: 54, peak: false },
      { x: 312, y: 132, h: 30, peak: false },
      { x: 350, y: 146, h: 16, peak: false },
    ];

    return (
      <figure className={styles.visualFrame} aria-label="Ilustrasi distribusi data, kurva normal, dan boxplot Ruang Statistika">
        <div className={styles.visualHeader}>
          <div className={styles.visualTitleGroup}>
            <span className={styles.visualIcon} aria-hidden>
              <BarChart3 size={16} />
            </span>
            <span className={styles.visualTitle}>Visualisasi Distribusi Data</span>
          </div>
          <span className={styles.visualSubtleTag}>Statistika · Kalkulus · Aljabar</span>
        </div>

        <div className={styles.visualCanvas}>
          <svg
            className={styles.visualSvg}
            viewBox="0 0 430 236"
            role="img"
            aria-label="Histogram distribusi frekuensi dengan kurva kepadatan normal di atasnya dan diagram boxplot di bawah sumbu"
          >
            {/* Subtle horizontal guide lines */}
            <g className={styles.svgGrid}>
              <line x1="28" y1="42" x2="402" y2="42" />
              <line x1="28" y1="82" x2="402" y2="82" />
              <line x1="28" y1="122" x2="402" y2="122" />
            </g>

            {/* Histogram bars */}
            {bars.map((bar, idx) => (
              <rect
                key={idx}
                x={bar.x}
                y={bar.y}
                width="30"
                height={bar.h}
                rx="6"
                className={bar.peak ? styles.svgBarPeak : styles.svgBarBase}
              />
            ))}

            {/* Soft density area under curve */}
            <path
              className={styles.svgCurveFill}
              d="M 34 162 C 88 162, 126 124, 162 76 C 182 50, 198 34, 213 34 C 228 34, 244 50, 264 76 C 300 124, 338 162, 392 162 Z"
            />

            {/* Smooth normal density curve */}
            <path
              className={styles.svgCurve}
              d="M 34 162 C 88 162, 126 124, 162 76 C 182 50, 198 34, 213 34 C 228 34, 244 50, 264 76 C 300 124, 338 162, 392 162"
            />

            {/* Center mean vertical dashed guide */}
            <line className={styles.svgCenterLine} x1="213" y1="26" x2="213" y2="162" />
            <circle className={styles.svgPeakDot} cx="213" cy="34" r="4.5" />

            {/* Baseline axis */}
            <line className={styles.svgAxis} x1="24" y1="162" x2="406" y2="162" />

            {/* Clean standard deviation ticks */}
            <text className={styles.svgTick} x="99" y="179" textAnchor="middle">−2σ</text>
            <text className={styles.svgTick} x="156" y="179" textAnchor="middle">−1σ</text>
            <text className={styles.svgTickStrong} x="213" y="179" textAnchor="middle">μ</text>
            <text className={styles.svgTick} x="270" y="179" textAnchor="middle">+1σ</text>
            <text className={styles.svgTick} x="327" y="179" textAnchor="middle">+2σ</text>

            {/* Boxplot summary aligned below the distribution */}
            <g transform="translate(0, 196)">
              {/* Whisker horizontal line */}
              <line className={styles.svgBoxWhisker} x1="80" y1="14" x2="346" y2="14" />
              {/* Whisker end caps */}
              <line className={styles.svgBoxWhisker} x1="80" y1="7" x2="80" y2="21" />
              <line className={styles.svgBoxWhisker} x1="346" y1="7" x2="346" y2="21" />
              {/* IQR box (Q1 to Q3) */}
              <rect className={styles.svgBoxIqr} x="156" y="4" width="114" height="20" rx="5" />
              {/* Median line */}
              <line className={styles.svgBoxMedian} x1="213" y1="4" x2="213" y2="24" />
              {/* Subtle labels */}
              <text className={styles.svgBoxLabel} x="156" y="36" textAnchor="middle">Q1</text>
              <text className={styles.svgBoxLabelStrong} x="213" y="36" textAnchor="middle">Median</text>
              <text className={styles.svgBoxLabel} x="270" y="36" textAnchor="middle">Q3</text>
            </g>
          </svg>
        </div>

        <div className={styles.visualFooter}>
          <div className={styles.visualMetric}>
            <strong>{courseCount} Mata Kuliah</strong>
            <span>Materi runtut per subbab</span>
          </div>
          <div className={styles.visualMetric}>
            <strong>{uasChapterCount} Bab UAS</strong>
            <span>Peta &amp; arsip soal UAS</span>
          </div>
          <div className={styles.visualMetric}>
            <strong>Auto-Cek</strong>
            <span>Latihan + pembahasan</span>
          </div>
        </div>
      </figure>
    );
  }

  const progressBars = [
    { x: 58, y: 120, h: 52, label: 'Bab 1', active: false },
    { x: 136, y: 94, h: 78, label: 'Bab 2', active: false },
    { x: 214, y: 68, h: 104, label: 'Bab 3', active: true },
    { x: 292, y: 44, h: 128, label: 'Bab 4', active: true },
  ];

  return (
    <figure className={styles.visualFrame} aria-label="Ilustrasi alur progres pembelajaran terstruktur">
      <div className={styles.visualHeader}>
        <div className={styles.visualTitleGroup}>
          <span className={styles.visualIcon} aria-hidden>
            <Layers size={16} />
          </span>
          <span className={styles.visualTitle}>Struktur Progres Belajar</span>
        </div>
        <span className={styles.visualSubtleTag}>{courseCount} Mata Kuliah</span>
      </div>

      <div className={styles.visualCanvas}>
        <svg
          className={styles.visualSvg}
          viewBox="0 0 430 220"
          role="img"
          aria-label="Diagram batang kenaikan penguasaan materi dari bab awal hingga kesiapan ujian"
        >
          <g className={styles.svgGrid}>
            <line x1="32" y1="48" x2="398" y2="48" />
            <line x1="32" y1="92" x2="398" y2="92" />
            <line x1="32" y1="136" x2="398" y2="136" />
          </g>

          {progressBars.map((bar) => (
            <g key={bar.label}>
              <rect
                x={bar.x}
                y={bar.y}
                width="54"
                height={bar.h}
                rx="8"
                className={bar.active ? styles.svgBarPeak : styles.svgBarBase}
              />
              <text className={styles.svgTickStrong} x={bar.x + 27} y="192" textAnchor="middle">
                {bar.label}
              </text>
            </g>
          ))}

          <path
            className={styles.svgCurve}
            d="M 85 110 C 122 104, 134 90, 163 84 C 194 77, 212 64, 241 58 C 272 52, 290 38, 319 34"
          />
          <circle className={styles.svgPeakDot} cx="319" cy="34" r="5" />

          <line className={styles.svgAxis} x1="28" y1="172" x2="402" y2="172" />
        </svg>
      </div>

      <div className={styles.visualFooter}>
        <div className={styles.visualMetric}>
          <strong>{courseCount} Mata Kuliah</strong>
          <span>Runtut per bab &amp; subbab</span>
        </div>
        <div className={styles.visualMetric}>
          <strong>Ringkas</strong>
          <span>Mudah dipindai cepat</span>
        </div>
        <div className={styles.visualMetric}>
          <strong>Auto-Cek</strong>
          <span>Latihan + pembahasan</span>
        </div>
      </div>
    </figure>
  );
}
