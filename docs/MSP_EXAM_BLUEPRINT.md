# MSP Exam Blueprint — Acuan Kalibrasi Soal dan Materi MSP

Dokumen ini adalah acuan kalibrasi (blueprint) untuk seluruh materi MSP (Metode Statistika / Statistika) di portal belajar. Sumbernya adalah **naskah asli UTS MSP dari dosen pengampu** yang baru diterima pemilik. Pola soal pada naskah UTS tersebut dipakai sebagai patokan gaya soal dosen, terutama untuk menyusun dan merombak bab-bab pasca-UTS (materi UAS) pada batch-batch berikutnya.

Portal ini adalah portal belajar untuk persiapan **UAS**. Karena itu blueprint ini tidak berhenti sebagai satu halaman pembahasan soal UTS yang terpisah: pola UTS dijadikan standar penulisan untuk semua bab MSP selanjutnya.

## 1. DNA dan Gaya Soal Dosen

### 1.1 Selalu terbagi dua bagian

Soal ujian dosen selalu terbagi menjadi dua bagian dengan karakter yang berbeda:

- **Bagian I — Konseptual/Esai.** Menguji *kenapa* suatu rumus atau transformasi dipakai, bukan sekadar *bagaimana* menghitungnya. Cakupan khasnya:
  - alasan di balik pemakaian rumus/transformasi (misal latar belakang Z-score);
  - perbandingan asumsi antar metode (misal Binomial vs Poisson vs Hipergeometrik);
  - cara membaca grafik (misal QQ-Plot: pola normal vs menceng kanan/kiri);
  - interpretasi praktis di dunia bisnis/manajemen (misal makna tanda kovariansi pada return investasi).
- **Bagian II — Hitungan Terapan.** Berbentuk studi kasus nyata dengan konteks bisnis/teknis yang konkret, misalnya:
  - investasi/saham (portofolio dua saham);
  - quality control e-commerce;
  - laboratorium farmasi;
  - garansi produk LED;
  - server cloud (waktu respons dan waktu antar kejadian).
  
  Anak soal disusun bertahap dari yang langsung ke yang lebih menuntut, termasuk:
  - **soal invers**, misalnya mencari batas $X$ dari persentil $Z$ (batas garansi 5% pada soal normal);
  - **faktor koreksi populasi terbatas (FKT)** pada ragam hipergeometrik.

### 1.2 Petunjuk nilai tabel terbatas

Ujian menyertakan petunjuk nilai tabel yang terbatas (misalnya hanya beberapa nilai $z$ yang diberikan). Akibatnya mahasiswa wajib paham cara **memanipulasi luas kurva dan simetri** kurva normal — komplemen luas, luas dua sisi dari simetri, dan membaca tabel secara terbalik (dari luas/persentil ke nilai $z$) — bukan bergantung penuh pada kalkulator atau software.

Implikasi untuk penulisan materi: setiap pembahasan normal/Z-score harus melatih manipulasi luas dan simetri secara manual, bukan hanya menampilkan hasil dari software.

## 2. Batas Tegas Materi UTS vs Fokus UAS

### 2.1 Sudah keluar di UTS

Materi berikut sudah diujikan pada UTS MSP:

- Variabel acak diskrit vs kontinu;
- Kovariansi dan portofolio;
- Binomial;
- Poisson;
- Hipergeometrik (termasuk faktor koreksi populasi terbatas);
- Normal, Z-score, dan invers normal;
- QQ-Plot;
- Seragam kontinu;
- Eksponensial.

### 2.2 Fokus utama UAS (pasca-UTS)

Materi pasca-UTS yang menjadi fokus utama UAS adalah statistika inferensial:

- Distribusi sampling dan teorema limit pusat (CLT);
- Estimasi interval kepercayaan;
- Uji hipotesis 1 dan 2 populasi;
- Uji Chi-Square dan proporsi;
- ANOVA;
- Regresi dan korelasi.

### 2.3 Konsep UTS yang wajib tetap direview singkat (fondasi UAS)

Tiga konsep dari materi UTS berikut tetap wajib dikuasai karena menjadi fondasi langsung materi UAS, sehingga setiap bab UAS yang memakainya harus mereviewnya secara singkat:

- **Transformasi Z-score dan cara membaca Tabel Z** — fondasi uji Z, interval kepercayaan, dan seluruh inferensi berbasis kurva normal.
- **Kovariansi** — fondasi korelasi dan regresi.
- **Konsep variabel acak dan sampel** — fondasi distribusi sampling dan teorema limit pusat.

## 3. Standar Wajib untuk Semua Batch MSP Berikutnya

Setiap bab MSP yang dirombak atau ditulis selanjutnya wajib mencantumkan:

1. **Tag/penanda posisi bab**, salah satu dari:
   - `Pra-UTS` — materi yang sudah keluar di UTS;
   - `Fondasi UAS` — konsep UTS yang menjadi prasyarat langsung materi UAS (lihat §2.3);
   - `Fokus Utama UAS` — materi pasca-UTS (lihat §2.2).
2. **Latihan bergaya dosen**, minimal:
   - 1–2 latihan **Bagian I** (esai konseptual dan interpretasi bisnis): menanyakan *kenapa* rumus/transformasi dipakai, perbandingan asumsi antar metode, cara membaca grafik, atau interpretasi praktis di dunia bisnis/manajemen;
   - 1–2 latihan **Bagian II** (studi kasus hitungan terapan): konteks nyata (investasi, QC, farmasi, garansi produk, server, dan sejenisnya) dengan anak soal bertahap, dan bila relevan menyertakan soal invers serta faktor koreksi populasi terbatas.

Angka pada latihan Bagian II tetap wajib diverifikasi dengan skrip Python seperti standar proyek yang berlaku.

## 4. Transkrip Ringkas 10 Soal UTS MSP (Arsip Referensi)

Transkrip berikut adalah ringkasan naskah UTS MSP dari dosen pengampu, dicatat apa adanya sebagai arsip referensi pola soal.

### Bagian I — Konseptual/Esai

1. **Diskrit vs kontinu.** Jelaskan perbedaan variabel acak diskrit dan kontinu, disertai 2 contoh dari dunia bisnis/manajemen.
2. **Interpretasi kovariansi.** Interpretasikan makna $\text{Cov} > 0$, $\text{Cov} < 0$, dan $\text{Cov} = 0$ pada return investasi.
3. **Perbandingan tiga sebaran diskrit.** Bandingkan Binomial, Poisson, dan Hipergeometrik dari sisi populasi, pengembalian (dengan/tanpa pengembalian), dan independensi.
4. **Latar belakang Z-score.** Jelaskan latar belakang transformasi Z-score dan kenapa Tabel Z cukup memakai $\mu = 0$, $\sigma = 1$.
5. **Membaca QQ-Plot.** Jelaskan cara membaca QQ-Plot: pola yang menunjukkan data normal vs menceng kanan (right-skewed) vs menceng kiri (left-skewed).

### Bagian II — Hitungan Terapan

1. **Portofolio saham X dan Y.** $E(X) = 8\%$, $\text{Var}(X) = 16$; $E(Y) = 12\%$, $\text{Var}(Y) = 25$; $\text{Cov}(X, Y) = -4$. Cari $E(X + Y)$, $\text{Var}(X + Y)$, dan $\sigma_{X+Y}$.
2. **Binomial dan Poisson.**
   - (a) *Binomial e-commerce:* $p = 0{,}05$, $n = 10$. Cari $P(X = 2)$, $\mu$, dan $\sigma$.
   - (b) *Poisson helpdesk:* $\lambda = 3$ per 15 menit. Cari $P(X = 4)$ dan $P(X = 0)$.
3. **Hipergeometrik farmasi.** $N = 12$, $A = 4$, $n = 3$. Cari $P(X = 2)$, $E(X)$, $\text{Var}(X)$, dan $\sigma$ dengan faktor koreksi populasi terbatas (FKT).
4. **Normal lampu LED.** $\mu = 2000$, $\sigma = 200$. Cari $P(1800 \le X \le 2300)$, $P(X > 2400)$, dan invers normal untuk batas garansi 5% ($Z = -1{,}645$).
5. **Seragam kontinu dan eksponensial server.**
   - (a) *Seragam kontinu server:* $a = 10$, $b = 50$. Cari $f(X)$, $\mu$, $\sigma$, dan $P(20 \le X \le 40)$.
   - (b) *Eksponensial server:* $\lambda = 0{,}02$ per hari. Cari $P(X > 30)$ dan $P(X < 10)$.

## 5. Cara Memakai File Ini

- Batch rombakan/penulisan MSP berikutnya **wajib membaca file ini terlebih dahulu sebelum mengedit file apa pun**.
- Cukup sertakan satu instruksi pada tugas batch berikutnya: *"Wajib ikuti standar di `docs/MSP_EXAM_BLUEPRINT.md`"* — dengan itu seluruh materi MSP selaras dengan gaya soal dosen dan fokus UAS.
- Halaman dashboard belajar (`/belajar`) memuat ringkasan "Peta Belajar UAS (Berdasarkan Pola UTS)" yang diturunkan dari §2 dokumen ini; bila isi §2 berubah, perbarui ringkasan tersebut agar tetap sejalan.
