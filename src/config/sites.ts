export const SITES = {
  statistika: {
    name: 'Ruang Statistika', productSlug: 'paket-statistika', codePrefix: 'ST', price: 5000,
    qrisImage: '/qris/qris-statistika.png',
    qrisRecipient: 'Vandy Creative Creator',
    courses: [
      {
        slug: 'kalkulus',
        title: 'Kalkulus I',
        color: 'blue',
        summary: 'Fokus UAS 2026 (15 Soal Resmi Dosen): limit trigonometri, aturan rantai, gerak partikel, kecekungan, antiturunan, TDK I & II, substitusi & sifat simetri, TNR integral, pecahan parsial, turunan transenden, serta luas & volume benda putar.',
      },
      {
        slug: 'aljabar-linier',
        title: 'Aljabar Linear',
        color: 'violet',
        summary: 'Pendalaman ruang vektor, kombinasi linear dan basis, rank serta nullitas matriks, hingga transformasi linear dan nilai eigen.',
      },
      {
        slug: 'msp',
        title: 'Metode Statistika Parametrik',
        color: 'teal',
        summary: 'Pendugaan selang kepercayaan, uji hipotesis satu maupun dua sampel, analisis ragam (ANOVA), hingga regresi linear sederhana.',
      },
    ],
  },
  umum: {
    name: 'Ruang Umum', productSlug: 'paket-umum', codePrefix: 'UM', price: 5000,
    qrisImage: '/qris/qris-statistika.png',
    qrisRecipient: 'Vandy Creative Creator',
    courses: [
      {
        slug: 'agama',
        title: 'Pendidikan Agama',
        color: 'emerald',
        summary: 'Konsep dasar keimanan, etika bermasyarakat, serta penerapan nilai keagamaan dalam kehidupan akademik dan sosial.',
      },
      {
        slug: 'ppkn',
        title: 'Pendidikan Kewarganegaraan',
        color: 'blue',
        summary: 'Identitas nasional, konstitusi, hak dan kewajiban warga negara, demokrasi Indonesia, serta ketahanan nasional.',
      },
      {
        slug: 'pancasila',
        title: 'Pancasila',
        color: 'crimson',
        summary: 'Sejarah perumusan, nilai dasar tiap sila, Pancasila sebagai dasar dan ideologi negara, serta studi kasus aktual.',
      },
      {
        slug: 'bahasa-indonesia',
        title: 'Bahasa Indonesia',
        color: 'coral',
        summary: 'Penerapan ejaan baku, penyusunan kalimat efektif, pengembangan paragraf, hingga tata tulis karya ilmiah.',
      },
    ],
  },
} as const;

export const SITE = process.env.SITE === 'umum' ? 'umum' : 'statistika';
export const site = SITES[SITE];
export const normalPracticeCourse = site.courses.find((course) => course.slug === 'msp');
export const formatRupiah = (amount: number) => `Rp ${amount.toLocaleString('id-ID')}`;
