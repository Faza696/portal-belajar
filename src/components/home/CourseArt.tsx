import styles from '@/app/home.module.css';

export function CourseArt({ slug }: { slug: string }) {
  if (slug === 'kalkulus') {
    return (
      <div className={`${styles.courseArt} ${styles.courseArtBlue}`} aria-hidden>
        <svg viewBox="0 0 360 124" className={styles.courseArtSvg} preserveAspectRatio="xMidYMid slice">
          <defs>
            <linearGradient id="calcFill" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#2563eb" stopOpacity="0.34" />
              <stop offset="100%" stopColor="#2563eb" stopOpacity="0.04" />
            </linearGradient>
          </defs>
          {/* Graph grid */}
          <g stroke="currentColor" strokeOpacity="0.1" strokeWidth="1">
            <line x1="24" y1="24" x2="336" y2="24" />
            <line x1="24" y1="54" x2="336" y2="54" />
            <line x1="24" y1="84" x2="336" y2="84" />
            <line x1="92" y1="14" x2="92" y2="106" />
            <line x1="176" y1="14" x2="176" y2="106" />
            <line x1="260" y1="14" x2="260" y2="106" />
          </g>
          {/* Shaded area under curve [a, b] */}
          <path
            d="M 96 100 L 96 64 C 128 32, 166 26, 200 48 C 224 64, 242 54, 260 36 L 260 100 Z"
            fill="url(#calcFill)"
          />
          {/* Integral slice bars inside shaded area */}
          <g stroke="#2563eb" strokeOpacity="0.26" strokeWidth="1" strokeDasharray="3 3">
            <line x1="130" y1="42" x2="130" y2="100" />
            <line x1="164" y1="35" x2="164" y2="100" />
            <line x1="198" y1="47" x2="198" y2="100" />
            <line x1="232" y1="53" x2="232" y2="100" />
          </g>
          {/* Bound lines a & b */}
          <line x1="96" y1="62" x2="96" y2="100" stroke="#1d4ed8" strokeWidth="1.8" />
          <line x1="260" y1="35" x2="260" y2="100" stroke="#1d4ed8" strokeWidth="1.8" />
          {/* Main smooth curve y = f(x) */}
          <path
            d="M 28 92 C 58 88, 76 80, 96 64 C 128 32, 166 26, 200 48 C 224 64, 242 54, 260 36 C 282 18, 308 18, 334 30"
            fill="none"
            stroke="#1d4ed8"
            strokeWidth="2.6"
            strokeLinecap="round"
          />
          {/* Axes */}
          <line x1="24" y1="100" x2="338" y2="100" stroke="currentColor" strokeOpacity="0.35" strokeWidth="1.5" />
          <line x1="42" y1="14" x2="42" y2="108" stroke="currentColor" strokeOpacity="0.35" strokeWidth="1.5" />
          {/* Points & labels */}
          <circle cx="96" cy="64" r="3.8" fill="#1d4ed8" />
          <circle cx="260" cy="36" r="3.8" fill="#1d4ed8" />
          <text x="96" y="114" textAnchor="middle" fontSize="10" fontWeight="700" fill="#1d4ed8">a</text>
          <text x="260" y="114" textAnchor="middle" fontSize="10" fontWeight="700" fill="#1d4ed8">b</text>
          <text x="178" y="80" textAnchor="middle" fontSize="11" fontWeight="800" fill="#1e40af">∫ f(x) dx</text>
        </svg>
      </div>
    );
  }

  if (slug === 'aljabar-linier') {
    return (
      <div className={`${styles.courseArt} ${styles.courseArtViolet}`} aria-hidden>
        <svg viewBox="0 0 360 124" className={styles.courseArtSvg} preserveAspectRatio="xMidYMid slice">
          <defs>
            <linearGradient id="algSpan" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#6366f1" stopOpacity="0.3" />
              <stop offset="100%" stopColor="#8b5cf6" stopOpacity="0.08" />
            </linearGradient>
          </defs>
          {/* Orthogonal grid */}
          <g stroke="currentColor" strokeOpacity="0.1" strokeWidth="1">
            <line x1="24" y1="26" x2="216" y2="26" />
            <line x1="24" y1="52" x2="216" y2="52" />
            <line x1="24" y1="78" x2="216" y2="78" />
            <line x1="24" y1="104" x2="216" y2="104" />
            <line x1="48" y1="14" x2="48" y2="112" />
            <line x1="90" y1="14" x2="90" y2="112" />
            <line x1="132" y1="14" x2="132" y2="112" />
            <line x1="174" y1="14" x2="174" y2="112" />
          </g>
          {/* Parallelogram span(u, v) */}
          <polygon points="62,98 148,82 184,30 98,46" fill="url(#algSpan)" stroke="#7c3aed" strokeOpacity="0.35" strokeDasharray="3 3" />
          {/* Origin axes */}
          <line x1="34" y1="98" x2="206" y2="98" stroke="currentColor" strokeOpacity="0.32" strokeWidth="1.4" />
          <line x1="62" y1="16" x2="62" y2="110" stroke="currentColor" strokeOpacity="0.32" strokeWidth="1.4" />
          {/* Vector u */}
          <line x1="62" y1="98" x2="146" y2="82" stroke="#4f46e5" strokeWidth="2.5" strokeLinecap="round" />
          <polygon points="150,81 140,78 142,87" fill="#4f46e5" />
          {/* Vector v */}
          <line x1="62" y1="98" x2="97" y2="48" stroke="#7c3aed" strokeWidth="2.5" strokeLinecap="round" />
          <polygon points="99,44 91,50 99,55" fill="#7c3aed" />
          {/* Resultant u + v */}
          <line x1="62" y1="98" x2="181" y2="32" stroke="#6d28d9" strokeWidth="1.8" strokeDasharray="4 3" />
          <circle cx="184" cy="30" r="3.6" fill="#6d28d9" />
          <text x="150" y="96" fontSize="10" fontWeight="800" fill="#4f46e5">u</text>
          <text x="82" y="42" fontSize="10" fontWeight="800" fill="#7c3aed">v</text>

          {/* Clean Matrix Card on right */}
          <g transform="translate(232, 24)">
            <rect x="0" y="0" width="104" height="76" rx="10" fill="currentColor" fillOpacity="0.05" stroke="#7c3aed" strokeOpacity="0.28" />
            <path d="M 22 16 H 15 V 60 H 22" fill="none" stroke="#6d28d9" strokeWidth="2" strokeLinecap="round" />
            <path d="M 82 16 H 89 V 60 H 82" fill="none" stroke="#6d28d9" strokeWidth="2" strokeLinecap="round" />
            <text x="36" y="34" textAnchor="middle" fontSize="11.5" fontWeight="800" fill="#4f46e5">1</text>
            <text x="68" y="34" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="currentColor" opacity="0.65">0</text>
            <text x="36" y="54" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="currentColor" opacity="0.65">0</text>
            <text x="68" y="54" textAnchor="middle" fontSize="11.5" fontWeight="800" fill="#7c3aed">λ</text>
          </g>
        </svg>
      </div>
    );
  }

  if (slug === 'msp') {
    return (
      <div className={`${styles.courseArt} ${styles.courseArtTeal}`} aria-hidden>
        <svg viewBox="0 0 360 124" className={styles.courseArtSvg} preserveAspectRatio="xMidYMid slice">
          <defs>
            <linearGradient id="mspCenter" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#0d9488" stopOpacity="0.32" />
              <stop offset="100%" stopColor="#0d9488" stopOpacity="0.04" />
            </linearGradient>
          </defs>
          {/* Graph grid */}
          <g stroke="currentColor" strokeOpacity="0.1" strokeWidth="1">
            <line x1="24" y1="26" x2="336" y2="26" />
            <line x1="24" y1="54" x2="336" y2="54" />
            <line x1="24" y1="82" x2="336" y2="82" />
          </g>
          {/* Tail rejection regions in soft amber */}
          <path d="M 28 96 C 52 96, 72 92, 92 78 L 106 66 L 106 96 Z" fill="#f59e0b" fillOpacity="0.28" />
          <path d="M 254 66 L 268 78 C 288 92, 308 96, 332 96 L 254 96 Z" fill="#f59e0b" fillOpacity="0.28" />
          {/* Central 1-alpha confidence interval fill */}
          <path
            d="M 106 96 L 106 66 C 132 42, 154 20, 180 20 C 206 20, 228 42, 254 66 L 254 96 Z"
            fill="url(#mspCenter)"
          />
          {/* Bell curve */}
          <path
            d="M 28 96 C 58 96, 78 90, 106 66 C 132 42, 154 20, 180 20 C 206 20, 228 42, 254 66 C 282 90, 302 96, 332 96"
            fill="none"
            stroke="#0f766e"
            strokeWidth="2.6"
            strokeLinecap="round"
          />
          {/* Mean center line & critical bounds */}
          <line x1="180" y1="16" x2="180" y2="96" stroke="#0f766e" strokeWidth="1.4" strokeDasharray="3 3" />
          <line x1="106" y1="64" x2="106" y2="96" stroke="#d97706" strokeWidth="1.6" />
          <line x1="254" y1="64" x2="254" y2="96" stroke="#d97706" strokeWidth="1.6" />
          {/* Baseline */}
          <line x1="22" y1="96" x2="338" y2="96" stroke="currentColor" strokeOpacity="0.35" strokeWidth="1.4" />
          {/* Confidence interval bracket */}
          <path d="M 108 106 V 111 H 252 V 106" fill="none" stroke="#0f766e" strokeWidth="1.6" />
          <text x="180" y="76" textAnchor="middle" fontSize="10.5" fontWeight="800" fill="#0f766e">1 − α</text>
          <text x="180" y="119" textAnchor="middle" fontSize="9.5" fontWeight="700" fill="#0f766e">Selang Kepercayaan (μ)</text>
        </svg>
      </div>
    );
  }

  /* Fallback structured academic SVG for SITE=umum courses */
  const toneClass =
    slug === 'agama' ? styles.courseArtTeal :
    slug === 'ppkn' ? styles.courseArtRose :
    slug === 'pancasila' ? styles.courseArtAmber :
    styles.courseArtBlue;

  return (
    <div className={`${styles.courseArt} ${toneClass}`} aria-hidden>
      <svg viewBox="0 0 360 124" className={styles.courseArtSvg} preserveAspectRatio="xMidYMid slice">
        <g stroke="currentColor" strokeOpacity="0.1" strokeWidth="1">
          <line x1="24" y1="30" x2="336" y2="30" />
          <line x1="24" y1="62" x2="336" y2="62" />
          <line x1="24" y1="94" x2="336" y2="94" />
        </g>
        <rect x="44" y="24" width="128" height="76" rx="10" fill="currentColor" fillOpacity="0.06" stroke="currentColor" strokeOpacity="0.22" />
        <line x1="60" y1="44" x2="148" y2="44" stroke="currentColor" strokeOpacity="0.45" strokeWidth="3" strokeLinecap="round" />
        <line x1="60" y1="60" x2="132" y2="60" stroke="currentColor" strokeOpacity="0.25" strokeWidth="2.5" strokeLinecap="round" />
        <line x1="60" y1="74" x2="118" y2="74" stroke="currentColor" strokeOpacity="0.25" strokeWidth="2.5" strokeLinecap="round" />
        <rect x="192" y="34" width="124" height="56" rx="10" fill="currentColor" fillOpacity="0.09" stroke="currentColor" strokeOpacity="0.28" />
        <circle cx="218" cy="62" r="11" fill="currentColor" fillOpacity="0.2" />
        <line x1="238" y1="56" x2="298" y2="56" stroke="currentColor" strokeOpacity="0.4" strokeWidth="2.5" strokeLinecap="round" />
        <line x1="238" y1="68" x2="282" y2="68" stroke="currentColor" strokeOpacity="0.24" strokeWidth="2.5" strokeLinecap="round" />
      </svg>
    </div>
  );
}
