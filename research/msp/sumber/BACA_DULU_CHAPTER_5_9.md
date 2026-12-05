# MSP Chapter 5–13 — Panduan Belajar Terpadu dari Dasar

Revisi 25 November 2026 (Edisi Lengkap Chapter 5–13: UNPAD, Pendugaan Parameter, Two-Sample Tests Pearson 5e, Papan Tulis, ANOVA UNPAD/Excel Manual, & Regresi Linier Sederhana + Durbin–Watson). Buka **MSP_Chapter_5_9_FINAL.html** di browser (file `msp_chapter_5_9_edisi_terpadu (1).html` disinkronkan identik byte-for-byte). Jika versi lama masih terbuka, muat ulang tab. Untuk paket ZIP (`MSP_Chapter_5_9_PAKET_FINAL.zip`), ekstrak dahulu sebelum membuka HTML.

## Integrasi Terbaru (Phase 6): Chapter 13 Regresi Linier, Chapter 11 UNPAD & Excel Manual, serta Penyempurnaan Teknis

- **Bab Baru: Chapter 13 Regresi Linier Sederhana (`Chapter13 fix.ppt`, 59 slide + `q241`–`q247` + kuis `qz26`–`qz30`):**
  - **5 pelajaran baru terarah:** `ch13-model-ols` (model populasi vs OLS $\hat{Y} = b_0 + b_1 X$, prediksi & bahaya ekstrapolasi), `ch13-variasi-r2-syx` (partisi $\text{SST} = \text{SSR} + \text{SSE}$, koefisien determinasi $r^2$, $S_{YX}$), `ch13-asumsi-residual` (asumsi **L.I.N.E.** & membaca plot residual $e_i = Y_i - \hat{Y}_i$), `ch13-durbin-watson` (uji autokorelasi $D = \sum(e_i - e_{i-1})^2 / \sum e_i^2$, wilayah batas kritis $d_L$ & $d_U$), serta `ch13-inferensi-slope-korelasi` (uji $t$ dan ANOVA $F = t^2$ untuk slope $\beta_1$, 95% CI $\beta_1$, & uji korelasi $t$ bagi $\rho$).
  - **Kalkulator #37 (`reg-simple`) & #38 (`durbin-watson`):** menghitung penuh OLS, tabel ringkasan regresi bergaya Excel, tabel ANOVA regresi, uji $t$/$F$/CI $\beta_1$, scatterplot OLS + plot residual L.I.N.E., peringatan otomatis saat prediksi di luar rentang data (ekstrapolasi), serta uji Durbin–Watson baik dari ringkasan pembilang/penyebut (`Slide 46: D = 1,0049`) maupun deret residual mentah lengkap dengan spektrum $0 \le D \le 4$.
  - **Tabel Offline Durbin–Watson ($\alpha = 0{,}05$, $k = 1\dots 3$):** terintegrasi di menu **Tabel Z, t, F, Q & DW** lengkap dengan pencari $d_L, d_U$ & diagram batas keputusan.
  - **Audit transparansi sumber `Chapter13 fix.ppt`:** Slide 22 menampilkan $\hat{Y} = 317{,}85$ memakai pembulatan manual ($b_0 = 98{,}248$; $b_1 = 0{,}1098$), sedangkan OLS penuh memberi $\hat{Y} = 317{,}78$; Slide 28 keliru menulis $r^2 = -1$ untuk garis turun sempurna (nilai benar: $r = -1$ dan $r^2 = +1$).
- **Ekstensi Chapter 11 UNPAD & Excel Manual (`Chapter11.ppt`, 41 slide + `CHAPTER 11 JUNA MANTAP(Lembar1).csv` + `q240`):**
  - Seluruh 41 slide dek dosen `Chapter11.ppt` tertanam pada arsip **`archive/ch11ppt`** & galeri `Chapter 11`, menonjolkan intuisi awal ANOVA (Slide 4–9), tabel Tukey $\alpha = 5\%$ & $1\%$ (Slide 36–37), serta Modified Levene (Slide 41).
  - Kasus manual Excel `CHAPTER 11 JUNA MANTAP(Lembar1).csv` dikemas menjadi **`q240`**: perbandingan Tukey-Kramer Klub Golf pada $\alpha = 5\%$ ($Q_U = 3{,}773$; $\text{CR} = 16{,}285$; ketiga pasangan signifikan) vs $\alpha = 1\%$ ($Q_U = 5{,}046$; $\text{CR} = 21{,}815$; `Club 2 vs 3` dengan selisih $20{,}2 < 21{,}815$ berbalik menjadi tidak signifikan). Pada berkas CSV asli tercatat dua salah ketik dosen (`F(0,01;2;12) = 8,93` yang semestinya `6,9266`, dan label `df = 112` yang semestinya `df = 12`) yang dijelaskan terbuka pada pembahasan `q240`.
- **Verifikasi Paritas `Chapter10.ppt` (`53` slide):** isi seluruh 53 slide `Chapter10.ppt` identik dengan `Chapter 10.pdf` (`ch10pdf`, 53 slide) sehingga tidak diduplikasi secara mubazir.
- **Penyempurnaan Teknis & Matematis Phase 6:** akurasi fungsi Studentized Range `tukeyCDF` untuk $df$ kecil ($\text{galat maks} \le 0{,}00012$ diuji terhadap SciPy pada $df=2\dots 401$, $\alpha=5\%/1\%$) serta kontinuitas mulus $df=400 \to 401$; deduplikasi label `"0"` tumpang-tindih di grafik Lab Eksponensial; variabel warna SVG untuk mode gelap; perbaikan tata letak `.given-line`/`.table-wrap` agar tabel di dalam pembahasan tidak terjepit pada layar `320–390px`; perbaikan tabrakan pangkat `.m-group + sup`; serta penyesuaian label node visual `.concept-node` hero awal.

## Integrasi Sebelumnya (Phase 5): Chapter 10 Buku Pearson 5e (53 Slide) & Chapter 11 ANOVA (48 Slide)

Menyambung integrasi Chapter 10 UNPAD, pembaruan terbaru menambahkan seluruh materi buku *Pearson Prentice Hall 5th Edition* beserta alat hitung interaktifnya:

- **Ekstensi Chapter 10 Pearson (`Chapter 10.pdf`, 53 slide + `q230`–`q233`):**
  - Contoh lengkap **NYSE vs NASDAQ Dividend Yield** untuk pra-uji dua ragam F (dua ekor Pearson **$F_L = 0{,}4154$** dan **$F_U = 2{,}3273$** beserta visualisasi kurva dua ekor pada SVG), **Pooled-Variance t-Test** ($s_p^2 = 1{,}5021$, $t = 2{,}040$), **Paired Data Customer Service** ($D = \text{Sesudah} - \text{Sebelum}$), serta **Two-Proportion Pooled Test** ($Z = -1{,}31$).
  - Tersedia penampil arsip khusus **`archive/ch10pdf`** (`53` slide) dan galeri pendamping di halaman `Chapter 10`.
- **Bab Baru: Chapter 11 Analisis Varians — ANOVA (`Chapter 11.pdf`, 48 slide + `q234`–`q239`):**
  - **4 pelajaran baru terarah:** `ch11-desain-partisi` (*Completely Randomized Design*, Grand Mean double-overline $\overline{\overline{X}}$, dekomposisi $\text{SST} = \text{SSA} + \text{SSW}$), `ch11-anova-satu-arah` (One-Way ANOVA $F = \text{MSA}/\text{MSW}$ & tabel Excel *ANOVA: Single Factor*), `ch11-tukey-levene` (uji lanjut **Tukey-Kramer** $Q_U$ & cek homogenitas ragam **Modified Levene / Brown–Forsythe**), serta `ch11-anova-dua-arah` (**Two-Way ANOVA** $r \times c \times n'$ dengan penyebut tunggal $\text{MSE}$, uji wajib Interaksi $AB$ dahulu, dan pembacaan grafik interaksi sejajar vs bersilangan).
  - **Kalkulator #35 (`anova-oneway`)** mendukung input kelompok dinamis (`3–12` kelompok), preset **Data Klub Golf (Slide 11–23)** dan **4 Pemasok (`q236`)**, tabel Ringkasan ANOVA, matriks **Tukey-Kramer**, dan uji **Modified Levene** otomatis.
  - **Kalkulator #36 (`anova-twoway`)** mendukung preset **Pembotolan $2\times 3\times 3$ (`q238`, ada interaksi)** dan **Pelatihan $3\times 3\times 4$ (`q239`, tanpa interaksi)**.
  - **Tabel Offline `Studentized Range Q_U`:** terintegrasi di menu **Tabel Z, t, F & Q** bersama pencari interaktif $Q_U(\alpha; c, df_{\text{within}})$ untuk $\alpha = 0{,}05$ dan $0{,}01$.

## Integrasi Sebelumnya: Chapter 10 (Pengujian Hipotesis PPTX + Papan Tulis UNPAD)

Menu **Ch 10 · Uji Lanjutan & PR** dan **Papan Tulis UNPAD** menyatukan seluruh 26 slide `Pengujian Hipotesis.pptx` (yang bersampul *"Chapter IX"* di berkas dosen namun berurutan kronologis sebagai lanjutan Chapter 9) bersama 7 halaman foto papan tulis `materi dan pengerjaan soal.pdf` (serta zoom resolusi tinggi sisi kiri/kanan pada Hal. 6–7):

- **4 pelajaran Chapter 10** (`ch10-uji-1pop-unpad`, `ch10-uji-2pop-mean`, `ch10-uji-ragam-f`, `ch10-uji-berpasangan`), mencakup Galat Jenis I ($\alpha$) & II ($\beta$), uji Z/t/proporsi satu populasi, uji Z dua populasi independen, percabangan pra-uji F ke *t-Pooled* vs *t-Welch*, dan uji *t* berpasangan.
- **Seluruh 9 PR / Kasus PPTX + 1 Pra-uji F (`q220`–`q229`)** dikerjakan lengkap sesuai urutan wajib papan tulis UNPAD Hal. 6–7: *Diketahui & Ditanya → [Pra-uji F jika 2 populasi dengan $\sigma_1^2, \sigma_2^2$ tak diketahui] → a) $H_0$ & $H_1$ → b) Taraf signifikansi $\alpha$ → c) Wilayah kritik & kurva berarsir SVG → d) Statistik uji → e) Kesimpulan kontekstual*, lengkap dengan self-check jawaban dan preset langsung ke Laboratorium.
- **Audit matematis terbuka pada sumber dosen:**
  - *Slide 9 (`q220`):* angka Rp475 ribu adalah batas wilayah kritik (menyiratkan $\alpha \approx 22{,}66\%$), bukan rata-rata sampel observasi; kalkulator menampilkan peringatan khusus saat preset `q220` dimuat.
  - *Slide 10 (`q221`):* nilai $p \approx 1{,}54 \times 10^{-8}$ sangat kecil, bukan tepat 0.
  - *Slide 22 (`q228`):* wilayah kritik dua arah berpasangan menggunakan kata hubung *"atau"* ($t < -2{,}262$ atau $t > +2{,}262$), bukan *"dan"*.
  - *Papan Tulis Hal. 6–7 CS 02 (`q227` Extra Joss vs Kratingdaeng):* pembilang $\bar{x}_1 - \bar{x}_2 = 40 - 44 = -4$ (bukan $+4$), nilai kritis satu arah kiri $-t_{0{,}05; 25} = -1{,}708$ (bukan $-2{,}06$), sehingga keputusannya **Tolak $H_0$**; selain itu "gagal menolak $H_0$" pada uji F hanyalah asumsi kerja lanjutan, bukan bukti matematis kedua ragam identik.
- **Kalkulator #34 (`Uji F kesamaan dua ragam`)** dan tab **Tabel Z, t, F & Q** offline yang membandingkan kurva F miring ke kanan ($F \ge 0$), pembacaan $F_L$ & $F_U$ dua sisi vs konvensi papan tulis UNPAD $F_\alpha$, serta aturan rasio $\ge 1$.
- **Materi Chapter 5 & Chapter 6 dipertahankan tidak berubah** (terjaga kunci integritas SHA256).

## Ringkasan Isi Panduan Saat Ini

- **9 bekal fondasi awal** dan **54 pelajaran terarah** (Chapter 5–9 + 6 topik Pendugaan Parameter UNPAD + 4 topik Chapter 10 UNPAD + 4 topik ANOVA Pearson/UNPAD + 5 topik Chapter 13 Regresi Linier Sederhana & Durbin–Watson).
- **247 butir latihan soal** beserta pembahasan bertahap dan rubrik; **174 soal** dilengkapi tombol preset langsung ke Laboratorium.
- **30 pertanyaan kuis diagnostik** lintas bab (termasuk 5 soal Chapter 10/Pra-uji F, 5 soal Chapter 11 ANOVA, dan 5 soal Chapter 13 Regresi & Durbin–Watson).
- **38 alat laboratorium statistik**, dari kombinasi, peluang diskret/kontinu, interval kepercayaan, ukuran sampel, uji satu & dua populasi, Uji F kesamaan ragam, One-Way ANOVA (+ Tukey-Kramer $\alpha=5\%/1\%$ + Levene), Two-Way ANOVA (+ Interaksi AB), hingga Regresi Linier Sederhana (#37 OLS + Plot Residual) & Uji Autokorelasi Durbin–Watson (#38).
- **Simulasi interaktif** (CLT, cakupan CI, kurva $t$ vs $Z$, Binomial vs Poisson), **Kasus Terpadu**, pencarian global (`Ctrl+K`), kamus istilah, catatan & cadangan JSON, pembesar teks, mode gelap, serta dukungan cetak hitam-putih (otomatis membuka pembahasan aktif).
- **481 gambar slide kuliah + 11 aset foto papan tulis dosen** (termasuk crop kiri/kanan Hal. 6–7, 53 slide `Chapter 10.pdf`, 48 slide `Chapter 11.pdf`, 41 slide `Chapter11.ppt` UNPAD, dan 59 slide `Chapter13 fix.ppt`) tertanam 100% luring dalam berkas HTML tunggal.

## Materi Dosen Pendugaan Parameter (Chapter 8+)

Menu **Pendugaan Parameter** tetap terhubung ke Chapter 8 dengan 35 slide tambahan yang membahas sifat penduga tak bias, selisih dua mean ($\sigma$ diketahui, *t-pooled*, *t-Welch*), selisih berpasangan, dan selisih dua proporsi. Pada karton, $+14$ adalah $B - A$; pada contoh dua proporsi, urutan kontrol − perlakuan menghasilkan interval negatif $[ -0,4301 ; -0,0499 ]$.

## Penyelesaian audit terakhir

Tombol **Hitung contoh ini dengan angka yang sama** pada pelajaran kini memuat data contoh dan arah perhitungannya secara otomatis. Label pada kalkulator menunjukkan asal contoh. Jika angka diubah atau direset ke bawaan alat, label ikut berubah sehingga hasil tidak disalahartikan sebagai jawaban contoh semula.

Pelajaran SE memiliki perbandingan langsung untuk dua ukuran sampel. Pelajaran p-value membandingkan ekor kiri, kanan, dan dua sisi dari statistik Z yang sama. Kedua bantuan ini memakai angka contoh tanpa mengarang data tambahan. Pencarian utama juga menemukan istilah kamus dan langsung membuka definisi yang dipilih.

Keadaan buka/tutup pembahasan dipulihkan sesudah cetak, termasuk jika browser memicu persiapan cetak lebih dari sekali. Berkas HTML dan ZIP diganti setelah penulisan selesai; paket hanya dibuat setelah laporan pemeriksaan sesuai versi HTML terbaru.

## Perbaikan fungsi pada revisi ini

Kalkulator Normal, sampling, Uniform, dan Eksponensial menyediakan pilihan di antara, kurang dari, atau lebih dari batas. Kombinasi dihitung dengan aritmetika bilangan bulat tepat dalam batas alat, termasuk memilih nol objek. Hasil kuis yang sudah tidak sesuai setelah jawaban diubah disembunyikan sampai diperiksa kembali. Filter status latihan langsung diperbarui setelah penilaian. Pembesaran teks dapat dipakai di ponsel dan turut memperbesar materi fondasi.

## Mulai dari fondasi yang disusun ulang

Halaman awal kini mengarah ke **Fondasi: belajar berurutan**. Sembilan bekal menjelaskan unit pengamatan dan sasaran pertanyaan; data mentah menjadi mean, varians, SD, dan SE; aturan peluang; asal distribusi dan Binomial; luas kurva; seluruh kemungkinan sampel kecil; interval kepercayaan; p-value; serta satu soal utuh dari cerita sampai kesimpulan.

Setiap bekal mempunyai cek pemahaman dengan alasan untuk semua pilihan. Hasil cek fondasi bersifat latihan dan tidak disimpan sebagai nilai. Progres tersimpan tetap untuk 41 pelajaran Chapter 5–9; tidak disamakan dengan penyelesaian sembilan bekal tambahan.

**Dari data mentah** menerima 2–100 pengamatan, dipisahkan titik koma atau baris baru. Alat menunjukkan setiap penyimpangan dan kuadratnya, lalu membandingkan varians populasi dengan varians sampel. Contoh dua kelompok dengan mean sama menunjukkan bahwa penyebarannya bisa berbeda. Hasil alat ini tidak otomatis disimpan.

**Bantu pilih metode** membedakan mencari peluang, menaksir, menguji, dan merencanakan ukuran sampel. Setiap pilihan menjelaskan alasan dan asumsi, disertai tautan materi dan alat yang sesuai. Pilihan ini tidak menggantikan pemeriksaan data atau rancangan.

Seluruh 41 pelajaran mendapat judul yang lebih langsung, soal contoh berupa cerita lengkap, tautan bekal yang diperlukan, dan bagian syarat penggunaan. Dua puluh pembahasan Chapter 9 ditulis ulang bertahap. Soal yang sebelumnya bergantung pada soal lain kini menyertakan datanya sendiri. Pemetaan topik latihan dan tampilan pecahan juga diperbaiki.

## Isi dan bantuan lainnya

Materi inti kini mengikuti urutan: cerita sederhana → kapan digunakan → arti simbol dan angka contoh → rumus dalam kata-kata → langkah hitung → arti jawaban → cek pemahaman. Seluruh 41 pelajaran dilengkapi penjelasan dasar ini. Catatan konsep yang lebih padat tetap tersedia dalam bagian yang dapat dibuka setelah memahami dasar.

Bagian **Mulai dari nol & kamus** menjelaskan operasi matematika, persen, akar, pangkat, tanda pada rumus, dan 46 istilah statistik dengan contoh. Penjelasan membedakan SD dan SE, nilai sampel dan nilai populasi, serta p-value dan taraf keputusan.

Bagian **Tabel Z dan t** menyediakan tabel dan pencarian angka tanpa internet, termasuk luas kiri/kanan, nilai Z dari peluang, serta nilai kritis t dari ukuran sampel dan tingkat kepercayaan. Penjelasan menunjukkan mengapa confidence 95% dua sisi menggunakan luas kiri 0,975.

Kalkulator menampilkan alasan perhitungan dengan angka yang sedang dimasukkan. Soal mempunyai bantuan **Bingung mulai dari mana?** yang menghubungkan pertanyaan dengan konsepnya. Hasil contoh dijelaskan kembali dalam konteks cerita, bukan hanya dicantumkan sebagai angka akhir.

## Isi panduan

- 9 bekal fondasi tambahan dan 41 pelajaran Chapter 5–9 yang saling terhubung.
- 211 butir latihan dengan pembahasan dan petunjuk konsep; termasuk latihan sumber dan pengayaan. Jumlah ini menghitung butir, bukan subsoal; beberapa konsep diulang untuk latihan.
- 10 pertanyaan kuis yang diperiksa otomatis. Penilaian pada bank latihan dilakukan sendiri.
- 26 alat perhitungan, dari kombinasi sampai uji hipotesis.
- Simulasi rata-rata sampel dan cakupan interval kepercayaan.
- Kasus pengisian kopi yang menghubungkan lima chapter.
- 254 gambar slide sumber: 219 slide sebelumnya dan 35 slide Pendugaan Parameter.
- Pencarian, pembesaran teks, catatan, progres, cadangan, dan cetak bagian aktif.

## Urutan belajar yang disarankan

1. Mulai dari **Fondasi: belajar berurutan**. Gunakan kamus untuk istilah, dan **Dari data mentah** untuk melihat asal perhitungan.
2. Baca pelajaran sesuai urutan chapter. Mulai dari cerita, lalu cocokkan simbol dengan angka contoh.
3. Ikuti langkah hitung satu per satu. Baca bagian **Jadi, apa arti jawabannya?** sebelum melanjutkan.
4. Jawab pertanyaan **Cek: sudah masuk akal?**, kemudian buka alasannya.
5. Coba latihan terkait. Jika buntu, buka bantuan awal sebelum membaca pembahasan lengkap.
6. Ubah angka di kalkulator untuk melihat perubahan hasil. Cari angka Z/t langsung di panduan.
7. Catat inti konsep dengan kalimat sendiri. Setelah kelima chapter, kerjakan kasus terpadu dan kuis.

Pencarian ada pada tombol di atas atau Ctrl+K. Pencarian mencakup kamus, materi dasar tambahan, pelajaran, dan pertanyaan latihan. Kamus memiliki kolom pencarian sendiri. Di ponsel, gunakan tombol menu untuk membuka navigasi.

## Input, hasil, dan asumsi

Masukkan desimal dengan koma atau titik, tanpa pemisah ribuan. Contoh: 0,05 atau 0.05. Perhitungan menggunakan presisi penuh; contoh dan tabel dapat menggunakan angka yang dibulatkan, sehingga hasil antara bisa sedikit berbeda.

Syarat model dijelaskan bersama konsepnya. Uji proporsi dengan jumlah harapan kurang dari 5 tidak diberi keputusan otomatis. Interval Wald pada kondisi lemah diberi peringatan dan penjelasan dasar alternatifnya. Kalkulator audit mengikuti koreksi populasi terbatas pada slide; perhitungan total selisih memakai rata-rata dan SD selisih berpasangan.

Simulasi mengambil sampel acak baru, sehingga hasilnya dapat berubah setiap dijalankan.

## Catatan, cadangan, dan cetak

Catatan, tanda paham, dan penilaian latihan disimpan di browser. Lokasi berkas atau browser yang berbeda dapat mempunyai penyimpanan berbeda. Unduh cadangan melalui **Catatan & progres** sebelum memindahkan berkas atau membersihkan data browser.

Pemulihan menampilkan pratinjau dahulu. Tombol **Terapkan cadangan** mengganti data tersimpan dengan isi cadangan yang dipilih. Cadangan memakai struktur edisi baru. Cadangan sebelumnya yang memuat 35 pelajaran tetap dapat dipulihkan; enam pelajaran tambahan akan belum ditandai. Data edisi gabungan lama tidak dihapus; gunakan versi lama untuk membaca cadangan dengan struktur lama.

HTML berisi materi, gambar, tabel, dan fungsi belajar tanpa unduhan font atau skrip. Materi inti dan alat bantu dapat digunakan offline. Tautan referensi eksternal memerlukan internet jika dibuka.

**Cetak** mencetak bagian yang sedang ditampilkan dan membuka pembahasan bagian itu selama pencetakan. Pada bank soal, yang dicetak adalah halaman hasil filter saat itu, bukan seluruh 247 soal sekaligus. Pembagian halaman mengikuti browser dan printer; gunakan kertas A4.

## Pemeriksaan dan sumber

Materi dan fitur diperiksa secara otomatis dan visual di Chromium pada Windows: kelengkapan 9 bekal, 54 pelajaran Chapter 5–13, 247 soal & 174 preset, 30 soal kuis diagnostik, 38 kalkulator interaktif (termasuk One-Way/Two-Way ANOVA, Tukey-Kramer α=5%/1%, Regresi OLS + Residual, & Durbin–Watson), tabel Z, t, F, Studentized Range Q_U (α=5%/1%), & Durbin–Watson (α=5%), pencarian, catatan dan cadangan, simulasi, 481 slide + 11 aset papan tulis, penggunaan luring penuh, cetak hitam-putih dari mode gelap, serta lebar layar 320–1440 piksel. Kunci SHA256 memastikan seluruh materi & soal Chapter 5–6 tidak berubah. Pengujian tersebut tidak mencakup semua perangkat atau seluruh kemungkinan input.

Bahan utama: panduan dan lembar latihan Chapter 5–6, PDF gabungan Chapter 7–8, PDF Chapter 9, `Chapter 10.pdf` / `Chapter10.ppt` (Pearson 5e, 53 slide identik), `Chapter 11.pdf` (Pearson 5e ANOVA, 48 slide), `Chapter11.ppt` (UNPAD ANOVA, 41 slide), `CHAPTER 11 JUNA MANTAP(Lembar1).csv` (bedah Excel Klub Golf & Levene), `Chapter13 fix.ppt` (Pearson 5e Regresi Linier Sederhana, 59 slide), serta `Chapter07.ppt`, `Chapter08.ppt`, `Chapter09.ppt`, `Pendugaan parameter.ppt`, `Pengujian Hipotesis.pptx` (26 slide), dan `materi dan pengerjaan soal.pdf` (7 hal. papan tulis) di folder kerja. Atribusi slide dipertahankan. Soal pengayaan bukan klaim soal ujian resmi.

Referensi pendukung: [NIST: interval mean](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm), [NIST: interval proporsi](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm), dan [Penn State: inferensi satu sampel](https://online.stat.psu.edu/stat200/Lesson08).
