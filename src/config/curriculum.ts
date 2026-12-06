export const examScopeLabels = {
  'pra-uts': 'Pra-UTS',
  'fondasi-uas': 'Fondasi UAS',
  uas: 'Fokus UAS',
} as const;

export type ExamScope = keyof typeof examScopeLabels;

export function resolveExamScope(chapterScope?: ExamScope, explicitScope?: ExamScope): ExamScope | undefined {
  if (chapterScope === 'fondasi-uas' && explicitScope === 'pra-uts') return chapterScope;
  return explicitScope ?? chapterScope;
}

export type ChapterMeta = {
  slug: string;
  number: number;
  title: string;
  ujian: ExamScope;
  uasTopics?: string;
};

export const CHAPTERS: Readonly<Record<string, readonly ChapterMeta[]>> = {
  msp: [
    { slug: '01-pendahuluan', number: 1, title: 'Pengantar & Pengumpulan Data', ujian: 'pra-uts' },
    { slug: '02-penyajian-data', number: 2, title: 'Penyajian Data (Tabel & Grafik)', ujian: 'pra-uts' },
    { slug: '03-ukuran-deskriptif', number: 3, title: 'Ukuran Deskriptif Numerik', ujian: 'pra-uts' },
    { slug: '04-peluang-dasar', number: 4, title: 'Peluang Dasar & Teorema Bayes', ujian: 'pra-uts' },
    { slug: '05-sebaran-diskret', number: 5, title: 'Sebaran Peluang Diskret', ujian: 'pra-uts' },
    { slug: '06-sebaran-kontinu', number: 6, title: 'Sebaran Peluang Kontinu', ujian: 'fondasi-uas' },
    { slug: '07-penarikan-sampel', number: 7, title: 'Penarikan Sampel & TLP', ujian: 'fondasi-uas' },
    {
      slug: '08-selang-kepercayaan',
      number: 8,
      title: 'Selang Kepercayaan',
      ujian: 'uas',
      uasTopics: 'Selang kepercayaan rataan (σ diketahui/tidak), proporsi, & ukuran sampel (keluar di UAS 2025 No. 1c).',
    },
    {
      slug: '09-uji-hipotesis-satu-sampel',
      number: 9,
      title: 'Uji Hipotesis Satu Sampel',
      ujian: 'uas',
      uasTopics: 'Konsep H₀/H₁, galat Tipe I/II, uji Z & uji t satu rataan, uji 1 proporsi (keluar di UAS 2025 No. 1a & 3).',
    },
    {
      slug: '10-uji-dua-sampel',
      number: 10,
      title: 'Pendugaan & Uji Dua Sampel',
      ujian: 'uas',
      uasTopics: 'Uji t dua rataan independen, data berpasangan, 2 proporsi, & uji F ragam (keluar di UAS 2025 No. 1b & 1d).',
    },
    {
      slug: '11-analisis-ragam',
      number: 11,
      title: 'Analisis Ragam (ANOVA)',
      ujian: 'uas',
      uasTopics: 'ANOVA satu arah, tabel JK/KT/F, uji lanjut Tukey–Kramer, & ANOVA dua arah (keluar di UAS 2025 No. 2a–2b).',
    },
    {
      slug: '13-regresi-linear-sederhana',
      number: 13,
      title: 'Regresi Linear Sederhana',
      ujian: 'uas',
      uasTopics: 'Model OLS, koefisien determinasi R², diagnostik residual LINE, & inferensi slope.',
    },
  ],
  'aljabar-linier': [
    { slug: '01-prasyarat', number: 1, title: 'Prasyarat SPL, OBE & Determinan', ujian: 'pra-uts' },
    {
      slug: '02-ruang-vektor',
      number: 2,
      title: 'Ruang Vektor & Subruang',
      ujian: 'uas',
      uasTopics: '10 aksioma ruang vektor, penyangkal operasi tak standar, & uji subruang.',
    },
    {
      slug: '03-kombinasi-pembangun-dan-basis',
      number: 3,
      title: 'Kombinasi Linear, Span & Basis',
      ujian: 'uas',
      uasTopics: 'Kombinasi linear, span, bebas/bergantung linear, basis, & dimensi (termasuk pola Kuis II).',
    },
    {
      slug: '04-ruang-terkait-matriks',
      number: 4,
      title: 'Ruang Matriks, Rank & Nullitas',
      ujian: 'uas',
      uasTopics: 'Basis ruang baris, ruang kolom, ruang solusi Ax = 0, & teorema rank–nullitas.',
    },
    {
      slug: '05-transformasi-linear',
      number: 5,
      title: 'Transformasi Linear, Kernel & Range',
      ujian: 'uas',
      uasTopics: 'Uji aditivitas/homogenitas, matriks transformasi, Ker(T), & R(T) (keluar di UAS 2025 A.6–A.8).',
    },
    {
      slug: '06-ruang-hasil-kali-dalam',
      number: 6,
      title: 'Ruang Hasil Kali Dalam & Gram–Schmidt',
      ujian: 'uas',
      uasTopics: 'Aksioma hasil kali dalam, panjang & jarak vektor, ortogonalitas, & Gram–Schmidt (keluar di UAS 2025 A.1–A.3 & B.1).',
    },
    {
      slug: '07-nilai-eigen-dan-diagonalisasi',
      number: 7,
      title: 'Nilai Eigen, Vektor Eigen & Diagonalisasi',
      ujian: 'uas',
      uasTopics: 'Polinom karakteristik, ma & mg, basis ruang eigen, & P⁻¹AP = D (keluar di UAS 2025 A.4–A.5 & B.2).',
    },
  ],
  kalkulus: [
    { slug: '01-himpunan-dan-bilangan-real', number: 1, title: 'Himpunan & Bilangan Real', ujian: 'pra-uts' },
    { slug: '02-fungsi-dan-grafik', number: 2, title: 'Fungsi, Grafik & Trigonometri', ujian: 'pra-uts' },
    { slug: '03-limit-dan-kekontinuan', number: 3, title: 'Limit & Kekontinuan', ujian: 'pra-uts' },
    { slug: '04-turunan-dan-diferensial', number: 4, title: 'Turunan & Diferensial', ujian: 'pra-uts' },
    { slug: '05-aplikasi-turunan', number: 5, title: 'Aplikasi Turunan & Grafik', ujian: 'pra-uts' },
    {
      slug: '06-antiturunan-dan-integral-tentu',
      number: 6,
      title: 'Antiturunan & Integral Tentu',
      ujian: 'uas',
      uasTopics: 'Integral tak tentu, teknik substitusi, jumlah Riemann, & TDK (keluar di UAS 2024 No. 2 & UAS 2025 No. 2).',
    },
    {
      slug: '07-aplikasi-integral',
      number: 7,
      title: 'Aplikasi Integral (Luas & Volume)',
      ujian: 'uas',
      uasTopics: 'Luas di antara dua kurva & volume benda putar sumbu-x, sumbu-y, dan garis x = c (keluar di UAS 2024 No. 4 & UAS 2025 No. 3).',
    },
    {
      slug: '08-fungsi-invers-dan-transenden',
      number: 8,
      title: 'Fungsi Invers & Transenden',
      ujian: 'uas',
      uasTopics: 'Turunan invers, ln, eˣ, aˣ, invers trigonometri, & limit bentuk e (keluar di UAS 2024 No. 1, 3 & UAS 2025 No. 1).',
    },
  ],
};

export function humanizeChapterSlug(chapterSlug: string): string {
  const num = Number.parseInt(chapterSlug, 10);
  const words = chapterSlug.replace(/^\d+-/, '').replaceAll('-', ' ');
  const label = words ? words.charAt(0).toUpperCase() + words.slice(1) : chapterSlug;
  return Number.isInteger(num) && num > 0 ? `Bab ${num} · ${label}` : label;
}

const chapterIndex = new Map<string, ChapterMeta>(
  Object.entries(CHAPTERS).flatMap(([courseSlug, chapters]) =>
    chapters.map((chapter) => [`${courseSlug}/${chapter.slug}`, chapter] as const)),
);

const uasChaptersCache = new Map<string, readonly ChapterMeta[]>(
  Object.entries(CHAPTERS).map(([courseSlug, chapters]) => [
    courseSlug,
    chapters.filter((chapter) => chapter.ujian === 'uas'),
  ]),
);

export function getChapterMeta(courseSlug: string, chapterSlug: string): ChapterMeta | undefined {
  return chapterIndex.get(`${courseSlug}/${chapterSlug}`);
}

export function getUasChapters(courseSlug: string): readonly ChapterMeta[] {
  return uasChaptersCache.get(courseSlug) ?? [];
}

export function formatChapterSidebarLabel(courseSlug: string, chapterSlug: string): string {
  const meta = getChapterMeta(courseSlug, chapterSlug);
  if (!meta) return humanizeChapterSlug(chapterSlug);
  if (meta.ujian === 'fondasi-uas') return `Bab ${meta.number} · ${meta.title} [Fondasi UAS]`;
  return meta.ujian === 'uas' ? `Bab ${meta.number} · ${meta.title} [UAS]` : `Bab ${meta.number} · ${meta.title}`;
}
