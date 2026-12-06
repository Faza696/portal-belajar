export type WizardGoalId =
  | "mean-1"
  | "mean-2"
  | "proportion"
  | "variance"
  | "categorical"
  | "anova"
  | "regression";

export type SampleSizeBand = "small" | "large";

export type WizardGoal = {
  id: WizardGoalId;
  label: string;
  hint: string;
  needsSampleSize: boolean;
  conditions: readonly {
    id: string;
    label: string;
    detail: string;
  }[];
};

export type TestRecommendation = {
  id: string;
  testName: string;
  distributionBadge: "Z" | "t" | "F" | "χ²";
  chapterLabel: string;
  formula: string;
  formulaLegend: string;
  assumptions: readonly string[];
  smallSampleNote?: string;
  largeSampleNote?: string;
  commonPitfall: string;
  usesNormalCurve: boolean;
  practiceHref: string;
};

export const WIZARD_GOALS: readonly WizardGoal[] = [
  {
    id: "mean-1",
    label: "Rata-rata 1 Populasi",
    hint: "Menguji klaim rataan μ terhadap satu nilai patokan μ₀",
    needsSampleSize: true,
    conditions: [
      { id: "sigma-known", label: "σ populasi diketahui", detail: "Simpangan baku populasi (σ) tertulis jelas di soal" },
      { id: "sigma-unknown", label: "σ tidak diketahui (pakai s)", detail: "Hanya ada simpangan baku sampel (s)" },
    ],
  },
  {
    id: "mean-2",
    label: "Rata-rata 2 Populasi",
    hint: "Membandingkan rataan dua kelompok (μ₁ vs μ₂)",
    needsSampleSize: true,
    conditions: [
      { id: "paired", label: "Sampel berpasangan (paired)", detail: "Subjek sama diukur sebelum-sesudah atau berpasangan alami" },
      { id: "indep-z", label: "Independen & σ₁, σ₂ diketahui", detail: "Dua kelompok terpisah dengan ragam populasi diketahui" },
      { id: "indep-t", label: "Independen & σ tidak diketahui", detail: "Dua kelompok terpisah memakai ragam sampel s₁, s₂" },
    ],
  },
  {
    id: "proportion",
    label: "Proporsi / Persentase",
    hint: "Menguji proporsi kategori sukses (1 atau 2 populasi)",
    needsSampleSize: true,
    conditions: [
      { id: "prop-1", label: "1 Populasi (p vs p₀)", detail: "Satu sampel dengan persentase cacat/setuju tertentu" },
      { id: "prop-2", label: "2 Populasi (p₁ vs p₂)", detail: "Membandingkan tingkat keberhasilan dua kelompok terpisah" },
    ],
  },
  {
    id: "variance",
    label: "Kesamaan 2 Ragam",
    hint: "Menguji apakah keragaman dua kelompok sama (σ₁² vs σ₂²)",
    needsSampleSize: false,
    conditions: [
      { id: "var-f", label: "Perbandingan dua ragam sampel", detail: "Memakai s₁² dan s₂² dari dua populasi normal independen" },
    ],
  },
  {
    id: "categorical",
    label: "Data Kategorik / Tabel Silang",
    hint: "Menguji frekuensi amatan vs harapan pada kategori",
    needsSampleSize: false,
    conditions: [
      { id: "gof", label: "1 variabel (kecocokan pola)", detail: "Mencocokkan distribusi frekuensi dengan proporsi teori" },
      { id: "indep", label: "2 variabel (tabel kontingensi)", detail: "Menguji apakah dua faktor kategorik saling bebas / homogen" },
    ],
  },
  {
    id: "anova",
    label: "Bandingkan ≥ 3 Rata-rata",
    hint: "Menguji kesamaan rataan tiga kelompok atau lebih sekaligus",
    needsSampleSize: false,
    conditions: [
      { id: "one-way", label: "1 faktor pengelompokan", detail: "Misal membandingkan hasil 3 metode belajar atau 4 merek" },
      { id: "two-way", label: "2 faktor (baris × kolom)", detail: "Melihat efek dua faktor sekaligus (dan interaksi bila berulangan)" },
    ],
  },
  {
    id: "regression",
    label: "Hubungan Linier X → Y",
    hint: "Memodelkan garis prediksi Y = b₀ + b₁X dan menguji slope",
    needsSampleSize: false,
    conditions: [
      { id: "ols", label: "Regresi linier sederhana & korelasi", detail: "Satu variabel prediktor numerik X dan satu respon numerik Y" },
    ],
  },
];

const RECOMMENDATIONS: Readonly<Record<string, TestRecommendation>> = {
  "mean-1:sigma-known": {
    id: "mean-1:sigma-known",
    testName: "Uji Z Satu Rataan",
    distributionBadge: "Z",
    chapterLabel: "Bab 9 · Uji Hipotesis Satu Sampel",
    formula: "Z_hitung = (x̄ − μ₀) / (σ / √n)",
    formulaLegend: "x̄ = rataan sampel, μ₀ = nilai patokan H₀, σ = simpangan baku populasi, n = ukuran sampel.",
    assumptions: [
      "Simpangan baku populasi σ diketahui pasti.",
      "Sampel acak sederhana yang saling bebas.",
      "Populasi berdistribusi normal, atau n ≥ 30 (aman berkat Teorema Limit Pusat).",
    ],
    smallSampleNote: "Karena n < 30, pastikan soal menyatakan populasi asal berdistribusi normal agar distribusi Z tetap sah.",
    largeSampleNote: "Dengan n ≥ 30, Teorema Limit Pusat menjamin rataan sampel mendekati normal meski bentuk populasi tidak disebut.",
    commonPitfall: "Jangan tertukar memasukkan simpangan baku sampel s ke rumus Z jika σ tidak ada, dan selalu bagi α dengan 2 saat H₁ memakai tanda ≠.",
    usesNormalCurve: true,
    practiceHref: "/latihan/msp/09-uji-hipotesis-satu-sampel?fokus=uas",
  },
  "mean-1:sigma-unknown": {
    id: "mean-1:sigma-unknown",
    testName: "Uji t Satu Rataan",
    distributionBadge: "t",
    chapterLabel: "Bab 9 · Uji Hipotesis Satu Sampel",
    formula: "t_hitung = (x̄ − μ₀) / (s / √n),   db = n − 1",
    formulaLegend: "s = simpangan baku sampel, db = derajat bebas (n − 1) untuk membaca tabel t.",
    assumptions: [
      "Simpangan baku populasi σ tidak diketahui, sehingga diganti s.",
      "Sampel acak dari populasi yang mendekati normal (terutama saat n < 30).",
    ],
    smallSampleNote: "Pada n < 30, kurva t punya ekor lebih gemuk dibanding kurva Z; pakai nilai kritis t pada db = n − 1, jangan pakai tabel Z.",
    largeSampleNote: "Meski n ≥ 30 membuat kurva t makin dekat ke Z, tetap gunakan tabel t dengan db = n − 1 sesuai standar hitungan kuliah.",
    commonPitfall: "Banyak mahasiswa lupa mengurangi n dengan 1 untuk derajat bebas (db), atau keliru membandingkan t_hitung dengan nilai Z = 1,96.",
    usesNormalCurve: false,
    practiceHref: "/latihan/msp/09-uji-hipotesis-satu-sampel?fokus=uas",
  },
  "mean-2:paired": {
    id: "mean-2:paired",
    testName: "Uji t Data Berpasangan (Paired)",
    distributionBadge: "t",
    chapterLabel: "Bab 10 · Pendugaan & Uji Dua Sampel",
    formula: "t_hitung = (d̄ − d₀) / (s_d / √n),   db = n − 1",
    formulaLegend: "dᵢ = x₁ᵢ − x₂ᵢ (selisih tiap pasangan), d̄ = rataan selisih, s_d = simpangan baku selisih, n = banyak pasangan.",
    assumptions: [
      "Kedua pengamatan berasal dari objek yang sama atau pasangan yang terikat (misal sebelum vs sesudah).",
      "Selisih dᵢ berdistribusi mendekati normal (atau jumlah pasangan n ≥ 30).",
    ],
    smallSampleNote: "Dengan n < 30 pasangan, pastikan sebaran selisih dᵢ tidak memiliki pencilan ekstrem sebelum memakai uji t.",
    largeSampleNote: "Dengan n ≥ 30 pasangan, selisih rataan d̄ cukup stabil untuk langsung diuji memakai distribusi t dengan db = n − 1.",
    commonPitfall: "Jebakan klasik: memperlakukan data sebelum-sesudah sebagai dua sampel independen (db = 2n − 2), padahal seharusnya diringkas jadi 1 kolom selisih (db = n − 1).",
    usesNormalCurve: false,
    practiceHref: "/latihan/msp/10-uji-dua-sampel?fokus=uas",
  },
  "mean-2:indep-z": {
    id: "mean-2:indep-z",
    testName: "Uji Z Dua Rataan Independen",
    distributionBadge: "Z",
    chapterLabel: "Bab 10 · Pendugaan & Uji Dua Sampel",
    formula: "Z_hitung = [(x̄₁ − x̄₂) − d₀] / √(σ₁²/n₁ + σ₂²/n₂)",
    formulaLegend: "σ₁², σ₂² = ragam masing-masing populasi; pembilang membandingkan selisih rataan sampel dengan klaim d₀.",
    assumptions: [
      "Kedua sampel diambil terpisah dan saling bebas.",
      "Ragam kedua populasi (σ₁² dan σ₂²) sama-sama diketahui.",
    ],
    smallSampleNote: "Jika n₁ < 30 atau n₂ < 30, kedua populasi harus diketahui berdistribusi normal.",
    largeSampleNote: "Saat n₁ ≥ 30 dan n₂ ≥ 30, ragam kedua kelompok di penyebut tetap DIJUMLAHKAN (bukan dikurangi) walaupun pembilangnya selisih.",
    commonPitfall: "Sering keliru mengurangkan ragam di penyebut menjadi σ₁²/n₁ − σ₂²/n₂. Ragam gabungan dua variabel bebas selalu dijumlahkan!",
    usesNormalCurve: true,
    practiceHref: "/latihan/msp/10-uji-dua-sampel?fokus=uas",
  },
  "mean-2:indep-t": {
    id: "mean-2:indep-t",
    testName: "Uji t Dua Rataan Independen",
    distributionBadge: "t",
    chapterLabel: "Bab 10 · Pendugaan & Uji Dua Sampel",
    formula: "σ₁² = σ₂² (Pooled): t = (x̄₁ − x̄₂) / (s_p √(1/n₁ + 1/n₂)),  db = n₁ + n₂ − 2",
    formulaLegend: "s_p² = [(n₁−1)s₁² + (n₂−1)s₂²] / (n₁ + n₂ − 2). Jika ragam dianggap tak sama (Welch), gunakan penyebut √(s₁²/n₁ + s₂²/n₂).",
    assumptions: [
      "Dua kelompok acak yang saling bebas (tidak berpasangan).",
      "Cek apakah ragam populasi diasumsikan sama (pooled t) atau berbeda (Welch t) — biasanya lewat uji F lebih dulu.",
    ],
    smallSampleNote: "Untuk n₁, n₂ < 30, kedua populasi perlu mendekati normal; cek kesamaan ragam dulu jika soal belum memberi keterangan.",
    largeSampleNote: "Pada sampel besar, hasil uji t pooled dan Welch biasanya berdekatan, tetapi tetap ikuti asumsi ragam sama/berbeda yang tertulis di soal.",
    commonPitfall: "Menggabungkan langsung s₁ dan s₂ tanpa kuadrat, atau memakai s_p ketika soal justru menyatakan ragam kedua kelompok tidak sama.",
    usesNormalCurve: false,
    practiceHref: "/latihan/msp/10-uji-dua-sampel?fokus=uas",
  },
  "proportion:prop-1": {
    id: "proportion:prop-1",
    testName: "Uji Z Satu Proporsi",
    distributionBadge: "Z",
    chapterLabel: "Bab 9 · Uji Hipotesis Satu Sampel",
    formula: "Z_hitung = (p̂ − p₀) / √(p₀(1 − p₀) / n)",
    formulaLegend: "p̂ = x / n (proporsi sampel), p₀ = proporsi patokan pada H₀.",
    assumptions: [
      "Data biner (sukses/gagal) dari sampel acak independen.",
      "Syarat kecukupan normal: n·p₀ ≥ 5 dan n(1 − p₀) ≥ 5 (atau ≥ 10 pada buku tertentu).",
    ],
    smallSampleNote: "Hati-hati jika n kecil sehingga n·p₀ < 5: hampiran kurva normal untuk proporsi menjadi kurang akurat.",
    largeSampleNote: "Dengan n ≥ 30 dan n·p₀ serta n(1 − p₀) cukup besar, uji Z satu proporsi aman digunakan.",
    commonPitfall: "Tertukar memakai p̂ di penyebut! Pada uji hipotesis (berbeda dari selang kepercayaan), penyebut wajib memakai p₀ dari H₀.",
    usesNormalCurve: true,
    practiceHref: "/latihan/msp/09-uji-hipotesis-satu-sampel?fokus=uas",
  },
  "proportion:prop-2": {
    id: "proportion:prop-2",
    testName: "Uji Z Dua Proporsi Independen",
    distributionBadge: "Z",
    chapterLabel: "Bab 10 · Pendugaan & Uji Dua Sampel",
    formula: "Z_hitung = (p̂₁ − p̂₂) / √[p̂_g(1 − p̂_g)(1/n₁ + 1/n₂)]",
    formulaLegend: "p̂_g = (x₁ + x₂) / (n₁ + n₂) adalah proporsi gabungan (pooled) di bawah anggapan H₀: p₁ = p₂.",
    assumptions: [
      "Dua sampel acak independen berisi data kategorik biner.",
      "Semua jumlah sukses dan gagal harapan (n₁p̂_g, n₁(1−p̂_g), n₂p̂_g, n₂(1−p̂_g)) minimal 5.",
    ],
    smallSampleNote: "Pastikan n₁ dan n₂ cukup besar agar setiap sel sukses dan gagal memenuhi syarat minimal 5.",
    largeSampleNote: "Untuk menguji H₀: p₁ = p₂, hitung proporsi gabungan p̂_g lebih dulu sebelum menghitung galat baku di penyebut.",
    commonPitfall: "Menggunakan p̂₁ dan p̂₂ terpisah di penyebut saat menguji H₀: p₁ = p₂; itu rumus selang kepercayaan, bukan rumus uji hipotesis!",
    usesNormalCurve: true,
    practiceHref: "/latihan/msp/10-uji-dua-sampel?fokus=uas",
  },
  "variance:var-f": {
    id: "variance:var-f",
    testName: "Uji F Kesamaan Dua Ragam",
    distributionBadge: "F",
    chapterLabel: "Bab 10 · Pendugaan & Uji Dua Sampel",
    formula: "F_hitung = s₁² / s₂²,   db₁ = n₁ − 1,  db₂ = n₂ − 1",
    formulaLegend: "s₁² diletakkan sebagai pembilang (biasanya ragam sampel yang lebih besar untuk uji dua arah).",
    assumptions: [
      "Kedua populasi asal harus berdistribusi normal (uji F sangat sensitif terhadap ketidaknormalan).",
      "Kedua sampel diambil secara acak dan saling bebas.",
    ],
    commonPitfall: "Memasukkan simpangan baku s tanpa dikuadratkan ke rasio F, atau terbalik menukar db pembilang (db₁) dan db penyebut (db₂).",
    usesNormalCurve: false,
    practiceHref: "/latihan/msp/10-uji-dua-sampel?fokus=uas",
  },
  "categorical:gof": {
    id: "categorical:gof",
    testName: "Uji Chi-Square Kebaikan Suai (Goodness-of-Fit)",
    distributionBadge: "χ²",
    chapterLabel: "Bab 10 · Pendugaan & Uji Dua Sampel",
    formula: "χ²_hitung = Σ (Oᵢ − Eᵢ)² / Eᵢ,   db = k − 1 − m",
    formulaLegend: "Oᵢ = frekuensi amatan, Eᵢ = n·pᵢ (frekuensi harapan), k = banyak kategori, m = jumlah parameter yang diduga.",
    assumptions: [
      "Data berupa cacahan frekuensi (bukan persentase) pada k kategori saling lepas.",
      "Setiap frekuensi harapan Eᵢ ≥ 5 (gabungkan kategori bila ada yang kurang dari 5).",
    ],
    commonPitfall: "Memasukkan nilai persentase/proporsi ke dalam Oᵢ dan Eᵢ alih-alih jumlah frekuensi (n·pᵢ), serta selalu menguji ekor kanan saja.",
    usesNormalCurve: false,
    practiceHref: "/latihan/msp/10-uji-dua-sampel?fokus=uas",
  },
  "categorical:indep": {
    id: "categorical:indep",
    testName: "Uji Chi-Square Independensi / Homogenitas",
    distributionBadge: "χ²",
    chapterLabel: "Bab 10 · Pendugaan & Uji Dua Sampel",
    formula: "χ²_hitung = Σ (Oᵢⱼ − Eᵢⱼ)² / Eᵢⱼ,   Eᵢⱼ = (Total Baris i × Total Kolom j) / N",
    formulaLegend: "db = (r − 1)(c − 1), dengan r = jumlah baris kategori dan c = jumlah kolom kategori.",
    assumptions: [
      "Pengamatan independen tercatat dalam tabel kontingensi r × c.",
      "Minimal 80% sel punya Eᵢⱼ ≥ 5 dan tidak boleh ada sel dengan Eᵢⱼ < 1.",
    ],
    commonPitfall: "Lupa mengurangi masing-masing r dan c dengan 1 saat menghitung db, atau memakai uji dua arah padahal Chi-Square selalu uji ekor kanan.",
    usesNormalCurve: false,
    practiceHref: "/latihan/msp/10-uji-dua-sampel?fokus=uas",
  },
  "anova:one-way": {
    id: "anova:one-way",
    testName: "ANOVA Satu Arah (+ Uji Lanjut Tukey–Kramer)",
    distributionBadge: "F",
    chapterLabel: "Bab 11 · Analisis Ragam (ANOVA)",
    formula: "F_hitung = KTP / KTG = [JKP/(k − 1)] / [JKG/(N − k)]",
    formulaLegend: "KTP = kuadrat tengah perlakuan (antar kelompok), KTG = kuadrat tengah galat (dalam kelompok), db₁ = k − 1, db₂ = N − k.",
    assumptions: [
      "Setiap kelompok independen dan berdistribusi mendekati normal.",
      "Ragam antar kelompok homogen (sama).",
    ],
    commonPitfall: "Jika H₀ ditolak (F_hitung > F_tabel), ANOVA hanya menyatakan ada minimal satu pasang berbeda—lanjutkan dengan Tukey–Kramer untuk tahu pasangan mana!",
    usesNormalCurve: false,
    practiceHref: "/latihan/msp/11-analisis-ragam?fokus=uas",
  },
  "anova:two-way": {
    id: "anova:two-way",
    testName: "ANOVA Dua Arah (Two-Way ANOVA)",
    distributionBadge: "F",
    chapterLabel: "Bab 11 · Analisis Ragam (ANOVA)",
    formula: "F_A = KT_A / KTG,   F_B = KT_B / KTG,   F_AB = KT_AB / KTG",
    formulaLegend: "Masing-masing faktor A, faktor B, dan interaksi AB dibagi dengan kuadrat tengah galat (KTG).",
    assumptions: [
      "Respon numerik berasal dari kombinasi r taraf faktor A dan c taraf faktor B secara acak.",
      "Ragam setiap sel sama dan sisaan berdistribusi normal.",
    ],
    commonPitfall: "Langsung menafsirkan efek utama A atau B padahal uji interaksi AB signifikan; jika interaksi signifikan, efek faktor A bergantung pada taraf faktor B.",
    usesNormalCurve: false,
    practiceHref: "/latihan/msp/11-analisis-ragam?fokus=uas",
  },
  "regression:ols": {
    id: "regression:ols",
    testName: "Regresi Linier Sederhana (OLS) & Uji Slope t",
    distributionBadge: "t",
    chapterLabel: "Bab 13 · Regresi Linear Sederhana",
    formula: "t_hitung = b₁ / SE(b₁),   db = n − 2",
    formulaLegend: "b₁ = S_xy / S_xx (kemiringan garis ŷ = b₀ + b₁x), SE(b₁) = s_e / √S_xx, dengan s_e = √[JKG / (n − 2)].",
    assumptions: [
      "Penuhi asumsi LINE pada residual: Linear, Independen, Normal, dan Equal variance (homoskedastis).",
      "Periksa juga koefisien determinasi R² = JKR / JKT untuk mengukur proporsi variasi Y yang dijelaskan oleh X.",
    ],
    commonPitfall: "Memakai db = n − 1 padahal regresi sederhana menduga 2 parameter (b₀ dan b₁) sehingga db = n − 2, atau mengira korelasi tinggi otomatis berarti sebab-akibat.",
    usesNormalCurve: false,
    practiceHref: "/latihan/msp/13-regresi-linear-sederhana?fokus=uas",
  },
};

export function resolveRecommendation(goalId: WizardGoalId, conditionId: string): TestRecommendation | null {
  return RECOMMENDATIONS[`${goalId}:${conditionId}`] ?? null;
}
