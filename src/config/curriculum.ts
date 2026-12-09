export const examScopeLabels = {
  'pra-uts': 'Pra-UTS',
  'fondasi-uas': 'Fondasi UAS',
  uas: 'Fokus UAS',
} as const;

export type ExamScope = keyof typeof examScopeLabels;

export function resolveExamScope(chapterScope?: ExamScope, explicitScope?: ExamScope): ExamScope | undefined {
  return chapterScope ?? explicitScope;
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
    {
      slug: '07-penarikan-sampel',
      number: 7,
      title: 'Penarikan Sampel & TLP',
      ujian: 'uas',
      uasTopics: 'Metode sampling, sebaran rataan & proporsi sampel, serta Teorema Limit Pusat (CLT).',
    },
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
    { slug: '01-pengantar-matriks', number: 1, title: 'Pengantar Matriks', ujian: 'pra-uts' },
    { slug: '02-determinan', number: 2, title: 'Determinan', ujian: 'pra-uts' },
    { slug: '03-spl-obe-dan-cramer', number: 3, title: 'SPL, OBE & Cramer', ujian: 'pra-uts' },
    { slug: '04-invers-matriks', number: 4, title: 'Invers Matriks', ujian: 'pra-uts' },
    { slug: '05-vektor-ruang-2-dan-3', number: 5, title: 'Vektor di Ruang 2 dan Ruang 3', ujian: 'pra-uts' },
    { slug: '06-ruang-vektor', number: 6, title: 'Ruang Vektor & Subruang', ujian: 'pra-uts' },
    { slug: '07-kombinasi-span-dan-basis', number: 7, title: 'Kombinasi Linear, Span & Basis', ujian: 'pra-uts' },
    { slug: '08-ruang-terkait-matriks', number: 8, title: 'Ruang Matriks, Rank & Nullitas', ujian: 'pra-uts' },
    {
      slug: '09-transformasi-linear',
      number: 9,
      title: 'Transformasi Linear, Kernel & Range',
      ujian: 'uas',
      uasTopics: 'Uji aditivitas/homogenitas, matriks transformasi, Ker(T), & R(T) (keluar di UAS 2025 A.6–A.8).',
    },
    {
      slug: '10-ruang-hasil-kali-dalam',
      number: 10,
      title: 'Ruang Hasil Kali Dalam & Gram–Schmidt',
      ujian: 'uas',
      uasTopics: 'Aksioma hasil kali dalam, panjang & jarak vektor, ortogonalitas, & Gram–Schmidt (keluar di UAS 2025 A.1–A.3 & B.1).',
    },
    {
      slug: '11-nilai-eigen-dan-diagonalisasi',
      number: 11,
      title: 'Nilai Eigen, Vektor Eigen & Diagonalisasi',
      ujian: 'uas',
      uasTopics: 'Polinom karakteristik, ma & mg, basis ruang eigen, & P⁻¹AP = D (keluar di UAS 2025 A.4–A.5 & B.2).',
    },
  ],
  // Kontrak Label Final UAS Kalkulus 2026 (15 Soal Resmi Dosen Halaman 1+2+3
  // = 12 pilar topik): Bab 3-8 dan Bab 10 adalah Fokus UAS. Label subbab
  // tetap dibaca dinamis dari frontmatter konten bila bab tidak terdaftar
  // di sini.
  kalkulus: [
    { slug: '01-himpunan-dan-bilangan-real', number: 1, title: 'Himpunan & Bilangan Real', ujian: 'pra-uts' },
    { slug: '02-fungsi-dan-grafik', number: 2, title: 'Fungsi, Grafik & Trigonometri', ujian: 'pra-uts' },
    {
      slug: '03-limit-dan-kekontinuan',
      number: 3,
      title: 'Limit & Kekontinuan',
      ujian: 'uas',
      uasTopics: 'Limit Fungsi Trigonometri: limit dasar sin x/x & (1 − cos x)/x, manipulasi identitas, dan substitusi sudut.',
    },
    {
      slug: '04-turunan-dan-diferensial',
      number: 4,
      title: 'Turunan & Diferensial',
      ujian: 'uas',
      uasTopics: 'Aturan Rantai (termasuk komposisi 3 lapis), Gerak Partikel s(t), v(t), a(t), dan Turunan Tingkat Tinggi.',
    },
    {
      slug: '05-aplikasi-turunan',
      number: 5,
      title: 'Aplikasi Turunan & Grafik',
      ujian: 'uas',
      uasTopics: 'Monoton & Kecekungan (Uji Turunan Kedua): tanda f′ dan f″, titik belok, dan klasifikasi ekstrem lokal.',
    },
    {
      slug: '06-antiturunan-dan-integral-tentu',
      number: 6,
      title: 'Antiturunan & Integral Tentu',
      ujian: 'uas',
      uasTopics: 'Antiturunan Umum, Integral Tentu, TDK I & II, Substitusi & Sifat Simetri ∫₀¹ f(x) dx = ∫₀¹ f(1−x) dx, TNR Integral, dan Teknik Pecahan Parsial.',
    },
    {
      slug: '07-aplikasi-integral',
      number: 7,
      title: 'Aplikasi Integral (Luas & Volume)',
      ujian: 'uas',
      uasTopics: 'Luas Antara Dua Kurva & Volume Benda Putar (Metode Cincin/Kulit Tabung).',
    },
    {
      slug: '08-fungsi-invers-dan-transenden',
      number: 8,
      title: 'Fungsi Invers & Transenden',
      ujian: 'uas',
      uasTopics: 'Logaritma Natural, Eksponensial Natural (e^u), Eksponensial & Logaritma Umum (a^x), Invers Fungsi Trigonometri (arctan), dan Cheat Sheet Rumus Final.',
    },
    {
      slug: '10-simulasi-uas',
      number: 10,
      title: 'Simulasi UAS',
      ujian: 'uas',
      uasTopics: 'Simulasi UAS (15 Soal Resmi Dosen Halaman 1+2+3): limit trigonometri, aturan rantai, gerak partikel, kecekungan, antiturunan, TDK I & II, substitusi, sifat simetri, TNR integral, pecahan parsial, turunan transenden, dan volume benda putar.',
    },
  ],
  'bahasa-indonesia': [
    { slug: '01-identitas-dan-ejaan', number: 1, title: 'Identitas Bahasa & EYD V', ujian: 'pra-uts' },
    { slug: '02-diksi-dan-kalimat-efektif', number: 2, title: 'Diksi, Istilah, & Kalimat Efektif', ujian: 'pra-uts' },
    { slug: '03-pengembangan-paragraf', number: 3, title: 'Pengembangan Paragraf', ujian: 'uas', uasTopics: 'Gagasan utama, kalimat topik, kesatuan, kohesi, dan koherensi paragraf.' },
    { slug: '04-karya-tulis-ilmiah', number: 4, title: 'Karya Tulis Ilmiah', ujian: 'uas', uasTopics: 'Hakikat KTI, abstrak, pendahuluan, tinjauan pustaka, dan metode penelitian.' },
    { slug: '05-etika-akademik-dan-publikasi', number: 5, title: 'Etika Akademik & Publikasi', ujian: 'uas', uasTopics: 'Plagiarisme, teknik parafrase, sitasi, jurnal bereputasi, dan korespondensi akademik.' },
  ],
  pancasila: [
    { slug: '01-pengantar-sejarah-dan-kearifan-lokal', number: 1, title: 'Pengantar, Sejarah, & Kearifan Lokal', ujian: 'pra-uts' },
    { slug: '02-dasar-negara-ideologi-dan-filsafat', number: 2, title: 'Dasar Negara, Ideologi, & Filsafat', ujian: 'pra-uts' },
    { slug: '03-nilai-ketuhanan-kemanusiaan-dan-persatuan', number: 3, title: 'Ketuhanan, Kemanusiaan, & Integrasi', ujian: 'pra-uts' },
    { slug: '04-etika-demokrasi-dan-keadilan-sosial', number: 4, title: 'Etika, Demokrasi, & Keadilan Sosial', ujian: 'uas', uasTopics: 'Sistem etika Pancasila, demokrasi permusyawaratan, dan penguasaan negara Pasal 33 UUD 1945.' },
    { slug: '05-pengembangan-ilmu-dan-antikorupsi', number: 5, title: 'Pengembangan Ilmu & Antikorupsi', ujian: 'uas', uasTopics: 'Pancasila sebagai dasar etika IPTEK, sumber historis, dan pencegahan konflik kepentingan.' },
  ],
  ppkn: [
    { slug: '01-identitas-dan-integrasi-nasional', number: 1, title: 'Identitas & Integrasi Nasional', ujian: 'pra-uts' },
    { slug: '02-konstitusi-hak-kewajiban-dan-sjsn', number: 2, title: 'Konstitusi, Hak-Kewajiban, & SJSN', ujian: 'pra-uts' },
    { slug: '03-demokrasi-dan-negara-hukum', number: 3, title: 'Demokrasi Pancasila & Negara Hukum', ujian: 'uas', uasTopics: 'Demokrasi substantif, budaya demokrasi, unsur penegakan hukum, dan sektor pembangunan hukum.' },
    { slug: '04-wawasan-nusantara-dan-ketahanan-nasional', number: 4, title: 'Wawasan Nusantara & Ketahanan Nasional', ujian: 'uas', uasTopics: 'Deklarasi Djuanda 1957, UNCLOS 1982, Astagatra, TAHG nonmiliter, dan bela negara.' },
    { slug: '05-partisipasi-pemuda-dan-ketahanan-kampus', number: 5, title: 'Partisipasi Pemuda & Pencegahan Narkoba', ujian: 'uas', uasTopics: 'Partisipasi bermakna pemuda, Tangga Hart, dan desain program pencegahan berbasis bukti.' },
  ],
  agama: [
    { slug: '01-konsep-ketuhanan-dan-manusia', number: 1, title: 'Konsep Ketuhanan, Manusia, & Alam', ujian: 'pra-uts' },
    { slug: '02-iman-islam-ihsan-dan-sumber-ajaran', number: 2, title: 'Iman, Islam, Ihsan & Sumber Hukum', ujian: 'pra-uts' },
    { slug: '03-ibadah-mahdhah-dan-istiqamah', number: 3, title: 'Ibadah Mahdhah & Istiqamah', ujian: 'uas', uasTopics: 'Prinsip ibadah mahdhah vs ghairu mahdhah serta strategi menjaga istiqamah.' },
    { slug: '04-peran-masjid-dan-islam-di-indonesia', number: 4, title: 'Peran Masjid & Islam di Indonesia', ujian: 'uas', uasTopics: 'Fungsi historis-kontemporer masjid serta moderasi dan akulturasi Islam di Nusantara.' },
    { slug: '05-islam-dan-isu-kontemporer', number: 5, title: 'Islam & Isu Kontemporer', ujian: 'uas', uasTopics: 'Integrasi nilai Islam dengan ilmu, etika sosial, dan tantangan peradaban modern.' },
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
