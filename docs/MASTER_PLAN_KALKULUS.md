# Master Plan Kalkulus — Audit Forensik Total & Rancangan Ulang Kurikulum 0%–100%

> Dokumen ini adalah hasil **audit forensik zero-trust** terhadap seluruh konten Kalkulus di Portal Belajar (branch `plan-master-kalkulus`, basis `origin/main` `dff4a36`). Seluruh angka Contoh MDX dan kunci YAML yang diaudit **dihitung ulang secara independen dengan SymPy** oleh tiga auditor terpisah — bukan dengan menjalankan skrip verifikasi lama. Tidak ada file konten yang diubah oleh audit ini; satu-satunya output adalah dokumen ini.
>
> Tanggal audit: 5 Desember 2026. Cakupan: 166 file `research/kalkulus/`, 15 file MDX, 5 file bank soal YAML, 28 aset PNG, 15 skrip verifikasi, `src/config/curriculum.ts`, `research/kalkulus/outline.md`, dan `content-audit/statistika/kalkulus/coverage.md`.

---

# BAGIAN 1 — Inventarisasi Forensik Sumber Dosen (`research/kalkulus/`)

## 1.1 Ringkasan eksekutif sumber

| Kelompok | Jumlah | Status keterbacaan |
|---|---:|---|
| PDF sumber | 7 berkas | **Hanya 1 yang punya lapisan teks** |
| JPG soal UAS | 2 berkas | Gambar (foto soal) |
| Stub halaman `hlm-*.md` | 156 berkas | Stub gambar — **tautan render rusak** (lihat 1.3) |
| `outline.md` | 1 berkas | Terbaca penuh — satu-satunya peta silabus yang dapat diverifikasi mesin |

**Fakta paling menentukan seluruh audit:** dari 7 PDF, hanya `Soal_UTS_Kalkulus_I_Statistika_Equation.pdf` yang berisi teks yang dapat diekstrak (diperiksa dengan `pypdf`: 1.655 karakter, 2 halaman). Enam PDF lainnya mengembalikan **0 karakter teks** — murni gambar/scan. Konsekuensinya tegas: **tidak ada satu pun contoh soal di konten Kalkulus yang dapat diklaim sebagai salinan terverifikasi dari slide dosen**, kecuali pola soal UTS. Semua MDX yang ada memang mencantumkan catatan kejujuran "adaptasi terverifikasi skrip" — dan audit ini mengonfirmasi catatan itu akurat dan wajib dipertahankan.

## 1.2 Tabel inventaris per berkas induk

| No | Path File | Format | Status Keterbacaan | Cakupan Bab/Topik & Jumlah Halaman | Status Duplikasi / Catatan Khusus |
|---:|---|---|---|---|---|
| 1 | `research/kalkulus/outline.md` | Markdown | TERBACA PENUH | Peta silabus 8 bab, 29 subbab (kode A–E), disusun dari tinjauan visual 156 halaman | Dokumen turunan (bukan sumber dosen); menjadi jangkar pemetaan seluruh konten. Mengandung bagian "Celah dan konfirmasi pemilik" yang jujur |
| 2 | `research/kalkulus/sumber/Soal_UTS_Kalkulus_I_Statistika_Equation.pdf` | PDF teks | **TERBACA PENUH (1.655 karakter)** | Soal UTS asli Kalkulus I Statistika, 14 Okt 2026, dosen Badrul Falah, 2 hlm: sup/inf himpunan desimal berulang; domain & range $f(x)=\frac{x}{\sqrt{1+3x}-1}$; limit fungsi potongan rasional/irasional; pertidaksamaan $\lvert 8-3x\rvert \ge \lvert 2x\rvert$ + sup/inf HP; analisis lengkap kubik $x^3-6x^2+9x+5$ (ekstrem, monoton, cekung, titik belok, paritas, grafik, teorema nilai rata-rata) | **Satu-satunya soal dosen yang terverifikasi mesin.** Blueprint Pra-UTS yang sesungguhnya — lihat temuan fatal no. 2 |
| 3 | `research/kalkulus/sumber/materi 1.pdf` | — | **FILE TIDAK ADA DI REPO** | Diktat inti dosen "materi 1.pdf", 96 halaman (Bab 1–5 + latihan), hanya hadir sebagai 96 stub `materi 1/hlm-01..96.md` | Berkas induk hilang; yang tersisa hanya stub. Seluruh pemetaan "A hlm. X" bertumpu pada outline, bukan pada berkas yang bisa dibuka ulang |
| 4 | `research/kalkulus/sumber/materi 2.pdf` | PDF gambar | TIDAK TERBACA (SCAN/GAMBAR) — 0 karakter teks | 19 hlm (kode B): integral & substitusi (B01), luas (B02–05), Riemann (B06–07), fungsi (B18), latihan | Inti Bab 6–7; isi hanya diketahui lewat outline |
| 5 | `research/kalkulus/sumber/materi dan latsol baru.pdf` | PDF gambar | TIDAK TERBACA (SCAN/GAMBAR) — 0 karakter teks | 9 hlm (kode C): substitusi (C01), luas dua kurva (C02–03), volume (C04–06), trigonometri (C07) | Inti Bab 7 + subbab 2.4 |
| 6 | `research/kalkulus/sumber/WhatsApp Image 2026-11-18 at 10.15.15.pdf` | PDF foto | TIDAK TERBACA (SCAN/GAMBAR) — 0 karakter teks | 12 hlm (kode D): Bab 8.1–8.3 (invers, ln, exp) | Mengandung contoh duplikat yang tidak konsisten (D06–07: evaluasi y=7 vs y=9) — sudah tercatat `PERLU_CEK` di coverage |
| 7 | `research/kalkulus/sumber/WhatsApp Image 2026-11-18 at 14.20.48.pdf` | PDF foto | TIDAK TERBACA (SCAN/GAMBAR) — 0 karakter teks | 20 hlm (kode E): Bab 8.4–8.5, limit sin(t)/t (E03–04), Riemann/Soal 43 (E01) | Soal buku no. 38 terpotong di luar foto (E02) — `PERLU_CEK` |
| 8 | `research/kalkulus/sumber/WhatsApp Image 2026-11-24 at 21.08.43.pdf` | PDF foto | TIDAK TERBACA (SCAN/GAMBAR) — 0 karakter teks | 9 hlm | **Tidak punya folder stub, tidak muncul di outline** — sumber yatim, belum dipetakan ke subbab mana pun |
| 9 | `research/kalkulus/sumber/WhatsApp Image 2026-11-25 at 14.40.35.pdf` | PDF foto | TIDAK TERBACA (SCAN/GAMBAR) — 0 karakter teks | 17 hlm | **Tidak punya folder stub, tidak muncul di outline** — sumber yatim kedua |
| 10 | `research/kalkulus/sumber/UAS KALKULUS 1 2024 (BU JULITA).jpg` | JPG foto | TIDAK TERBACA (GAMBAR) | Soal UAS 2024 asli | Jangkar klaim `uasTopics` di curriculum.ts (No. 1, 3: transenden; No. 2: integral; No. 4: aplikasi integral) — klaim itu tidak dapat diverifikasi mesin dari berkas ini |
| 11 | `research/kalkulus/sumber/UAS KALKULUS 1 2025.jpg` | JPG foto | TIDAK TERBACA (GAMBAR) | Soal UAS 2025 asli | Sama seperti di atas (No. 1: transenden; No. 2: integral; No. 3: aplikasi integral) |
| 12–107 | `research/kalkulus/sumber/materi 1/hlm-01.md` … `hlm-96.md` | Stub Markdown | STUB GAMBAR — isi: tautan render + kalimat "Halaman berbentuk gambar" | Pemetaan A01–A96 untuk Bab 1–5 | Lihat temuan 1.3: tautan render rusak |
| 108–126 | `research/kalkulus/sumber/materi 2/hlm-01.md` … `hlm-19.md` | Stub Markdown | STUB GAMBAR | Pemetaan B01–B19 | Sama seperti di atas |
| 127–135 | `research/kalkulus/sumber/materi dan latsol baru/hlm-01.md` … `hlm-09.md` | Stub Markdown | STUB GAMBAR | Pemetaan C01–C09 | Sama seperti di atas |
| 136–147 | `research/kalkulus/sumber/WhatsApp Image 2026-11-18 at 10.15.15/hlm-01.md` … `hlm-12.md` | Stub Markdown | STUB GAMBAR | Pemetaan D01–D12 | Sama seperti di atas |
| 148–167 | `research/kalkulus/sumber/WhatsApp Image 2026-11-18 at 14.20.48/hlm-01.md` … `hlm-20.md` | Stub Markdown | STUB GAMBAR | Pemetaan E01–E20 | Sama seperti di atas |

## 1.3 Temuan inventaris khusus

1. **Tautan render stub rusak massal (156 stub).** Setiap stub menautkan render ke `../../../../sources/kalkulus/...`, tetapi direktori `sources/` **tidak ada di repo** (diverifikasi dengan pencarian direktori rekursif). Akibatnya tidak ada satu pun halaman sumber yang dapat dibuka dari stub-nya; satu-satunya cara melihat isi sumber adalah membuka PDF gambar secara manual.
2. **`materi 1.pdf` tidak ada sebagai berkas.** Diktat terpenting (96 halaman, Bab 1–5) hanya terwakili stub. Jika pemilik masih mempunyai berkas aslinya, mengunggahnya kembali adalah tindakan pemulihan sumber bernilai tertinggi.
3. **Dua PDF WhatsApp yatim (24 & 25 Nov, total 26 halaman)** belum di-stub, belum dipetakan di outline, dan belum tercakup coverage. Isinya tidak diketahui audit ini (gambar); keduanya berisiko memuat materi yang belum masuk kurikulum — atau duplikat. Wajib dipetakan sebelum fase penulisan Bab 3–5 dimulai.
4. **Klasifikasi berkas:** diktat/slide inti = materi 1 (hilang), materi 2, materi dan latsol baru, WhatsApp D & E; soal asli = Soal UTS (teks), UAS 2024 & 2025 (foto); duplikat terkonfirmasi di dalam sumber: D06–07 adalah foto duplikat dengan isi tidak konsisten (sudah `PERLU_CEK`).

---

# BAGIAN 2 — Audit Forensik Konten Agen Lama (8 Dimensi)

**Metode:** tiga auditor independen membaca penuh semua file, lalu **menghitung ulang dari nol** seluruh hasil Contoh MDX dan sampel mendalam kunci YAML dengan SymPy (bukan menjalankan skrip repo). Total klaim yang diverifikasi ulang: 27 Contoh Bab 1–2, 15 Contoh + 24 kunci Bab 6–7, 8 Contoh + 12 kunci Bab 8, plus sampel acak mendalam YAML Bab 1–2.

**Hasil global yang harus dicatat dengan jujur:** **nol kesalahan hasil akhir hitungan** ditemukan di seluruh 15 MDX dan 5 YAML. Klaim verifikasi agen lama terbukti dapat direproduksi. Kelemahan nyata terkonsentrasi pada: (a) satu klaim matematis yang salah tulis, (b) langkah pembuktian yang dilompati, (c) bab-bab yang hilang, (d) topik UAS yang dijanjikan konfigurasi tetapi absen di halaman, (e) soal di bawah target, dan (f) inkonsistensi format/skema antargenerasi penulisan.

## 2.1 Verdict per file

| # | File | Verdict | Ringkasan bukti |
|---:|---|---|---|
| 1 | `materi/01.../himpunan-dan-operasinya.mdx` (1.1) | **LOLOS** | Definisi, De Morgan, $2^n$, bedah $\in/\subseteq/\subset$ akurat; 3 Contoh terverifikasi ulang. Catatan redaksional: satu kalimat Contoh 2 berbelit (hasil benar) |
| 2 | `materi/01.../struktur-dan-urutan-bilangan-real.mdx` (1.2) | **REVISI MINOR** | ⚠️ **Klaim salah** — lihat Temuan Fatal no. 1. Selebihnya bukti $0\cdot b=0$, $(-a)(-b)=ab$, alasan $0\ne1$ sahih |
| 3 | `materi/01.../supremum-infimum-dan-kelengkapan.mdx` (1.3) | **REVISI MINOR** | Bukti $\sup\{x^2<2\}=\sqrt2$ melompati langkah penentu dan sebagian sirkular (Temuan Fatal no. 5). Definisi sup/inf, bentuk $\varepsilon$, kontra-contoh $\mathbb{Q}$ akurat |
| 4 | `materi/01.../interval-dan-pertidaksamaan.mdx` (1.4) | **LOLOS** | Metode titik kritis, larangan kali-silang & bagi-peubah beralasan benar; Contoh terverifikasi persis |
| 5 | `materi/01.../nilai-mutlak-dan-akar-kuadrat.mdx` (1.5) | **LOLOS** | Definisi per kasus, aturan dan/atau, prosedur saring, $\sqrt{x^2}=\lvert x\rvert$ akurat. Catatan sepele: syarat kesamaan ketaksamaan segitiga kurang kasus tepi $a=0$/$b=0$ |
| 6 | `materi/02.../fungsi-domain-dan-grafik.mdx` (2.1) | **LOLOS** | Definisi fungsi dibedah benar termasuk asimetri "tepat satu"; domain irisan syarat; Contoh terverifikasi |
| 7 | `materi/02.../paritas-dan-fungsi-terbatas.mdx` (2.2) | **REVISI MINOR** | Cek Contoh 1 merujuk titik $(\pm3,9)$ "pada gambar", padahal `fungsi-paritas-simetri.png` menandai $(\pm2,4)$ — teks dan gambar tidak cocok. Bocor prasyarat: $e^x$ (Bab 8) dan kekontinuan (Bab 3) dipakai sebagai contoh sebelum diajarkan |
| 8 | `materi/02.../operasi-dan-komposisi-fungsi.mdx` (2.3) | **LOLOS** | Domain operasi/komposisi dua gerbang benar termasuk jebakan $x/x$; tidak-komutatif akurat; Contoh terverifikasi |
| 9 | `materi/02.../fungsi-trigonometri.mdx` (2.4) | **REVISI MINOR** | Rumus sudut ganda diturunkan dari rumus jumlah sudut yang **tidak pernah dinyatakan/dibuktikan** di mana pun — bertumpu pada otoritas. Kontradiksi redaksional Contoh 3 ("sudut tidak istimewa" padahal $60^\circ$ istimewa). Angka semua benar |
| 10 | `materi/06.../integral-tak-tentu-dan-substitusi.mdx` (6.1) | **REVISI MINOR** | 4 Contoh terverifikasi. `prasyarat: []` kosong (rantai putus — Bab 4 tidak berhalaman); justifikasi keluarga $F+C$ memakai akibat Teorema Nilai Rata-rata tanpa atribusi; Contoh tanpa label "Ide/Strategi" (format antargenerasi) |
| 11 | `materi/06.../integral-tentu-riemann-dan-tdk.mdx` (6.2) | **REVISI MINOR** | 10 klaim terverifikasi (R₄, L₄, M₄, TDK 1 & 2, limit jumlah). ⚠️ Definisi Riemann (partisi, titik sampel) **tidak mempunyai sumber dosen** menurut outline sendiri dan celah ini **tidak diungkap** di catatan kejujuran halaman (Temuan Fatal no. 5b) |
| 12 | `materi/07.../luas-antara-dua-kurva.mdx` (7.2) | **REVISI MINOR (mayor)** | Angka 3 Contoh benar dan persis outline. Tetapi: **0 komponen `<Gambar>`** — memakai 4 SVG inline tulisan tangan di luar pipeline aset repo; frontmatter `prasyarat` berisi **dua slug yatim** (`luas-terhadap-sumbu-x`, `teorema-dasar-kalkulus` — keduanya tidak ada di repo); template komponen generasi lama (`<TujuanBelajar>`, `<Langkah>`, `<Salah>/<Benar>`, tanpa `<KamusSimbol>`); tidak ada catatan kejujuran adaptasi; Contoh 3 mengklaim "soal dari catatan dosen" tanpa kualifikasi sumber gambar |
| 13 | `materi/07.../volume-benda-putar.mdx` (7.3) | **LOLOS** | 4 Contoh (6 klaim) terverifikasi termasuk jebakan cincin. Kulit tabung absen **sesuai silabus** (bukan kekurangan). Catatan: klaim "volume terhadap garis $x=c$" di curriculum.ts/FokusUAS tidak didukung satu pun contoh terkerjakan |
| 14 | `materi/08.../fungsi-invers-ln-dan-eksponensial.mdx` (8.1+8.2+8.3 gabungan) | **REVISI MINOR** | Semua turunan/integral/nilai terverifikasi; syarat $f'\ne0$ eksplisit; definisi $\ln$ sebagai integral menjadi poros (benar). Hilang: **bukti** identitas $\ln$ dan sifat pangkat $\exp$ (dituntut outline "dan bukti"); $\ln\lvert x\rvert$ dipakai tanpa justifikasi perluasan ke argumen negatif; variasi contoh invers menyempit ke 1 contoh rasional (outline menuntut linear, akar, pangkat, rasional, kuadrat terbatas, kosinus terbatas) |
| 15 | `materi/08.../logaritma-umum-dan-invers-trigonometri.mdx` (8.4+8.5 gabungan) | **REVISI MINOR** | Diferensiasi logaritmik kuat (dua cara penuh); tabel domain/range invers trig benar termasuk arcsec. ⚠️ **Turunan invers trigonometri absen total** (termasuk $(\operatorname{arcsec}x)'$ dengan faktor $\lvert x\rvert$) dan **limit bentuk $e$ absen di seluruh Bab 8** — padahal curriculum.ts mencantumkannya sebagai topik UAS (Temuan Fatal no. 3) |
| 16 | `soal/01-himpunan-dan-bilangan-real.yaml` | **LOLOS** | 30 soal (6/subbab), distribusi tingkat sehat, kunci sampel mendalam terverifikasi (termasuk pengecoh berkualitas: lupa-balik-tanda, syarat sup). Catatan pengembangan: tingkat 3 hanya 1 dari 6 per subbab — bank condong mudah |
| 17 | `soal/02-fungsi-dan-grafik.yaml` | **LOLOS** | 24 soal (6/subbab); pengecoh terbaik repo (21 = nilai komposisi urutan tertukar). Catatan: kal-02-03-003 mengasumsikan domain $\mathbb{R}$ tanpa menyatakannya |
| 18 | `soal/06-antiturunan-dan-integral-tentu.yaml` | **REVISI MINOR** | Semua kunci terverifikasi independen. **Hanya 12 soal < target 15/bab** (ditandai `validate-soal`) |
| 19 | `soal/07-aplikasi-integral.yaml` | **REVISI MINOR** | Semua kunci terverifikasi. **Hanya 11 soal < 15**; lima soal 07-02 memakai **skema generasi lama** (`tipe: uraian`, `sumber: Buatan`, tanpa `ujian`, 4 dari 5 tanpa `petunjuk`, `hasil` bertipe angka tak terutip) sementara enam soal 07-03 dalam file yang sama memakai skema baru — dua standar dalam satu file; kal-07-02-004 **duplikat persis** Contoh ex-kal-07-02-003 di MDX (125/24) sehingga gugur sebagai latihan mandiri |
| 20 | `soal/08-fungsi-invers-dan-transenden.yaml` | **REVISI MINOR** | 12 kunci terverifikasi, pembahasan di atas rata-rata. **Hanya 12 soal < 15**; tidak ada soal turunan arcsin/arctan, limit bentuk $e$, invers kuadrat terbatas, atau penggabungan $\ln$ — persis topik-topik yang hilang di MDX |

**Rekap verdict:** dari 20 file (15 MDX + 5 YAML): **LOLOS 8** (6 MDX + 2 YAML), **REVISI MINOR 12**, **ROMBAK TOTAL 0**, **HAPUS/GABUNG 0**. Tidak ada file eksisting yang layak dirombak total — yang layak "rombak" adalah **struktur kurikulumnya** (Bagian 3), karena masalah terbesar bersifat kekosongan, bukan kesalahan isi.

## 2.2 Lima temuan paling fatal

1. **Klaim matematis salah di subbab 1.2 (kotak Rumus "Sifat rapat $\mathbb{Q}$" + Tujuan belajar no. 4).** Tertulis: di antara dua bilangan real berbeda selalu ada rasional, "salah satunya selalu titik tengah $\frac{a+b}{2}$". **Salah**: $\frac{\sqrt2+\sqrt3}{2}$ irasional (jika ia rasional $r$, maka $\sqrt2=\frac{4r^2-1}{4r}$ ikut rasional — kontradiksi). Titik tengah hanya menjamin rasional bila kedua ujung rasional. File ini bertentangan dengan dirinya sendiri: bedah di bawah kotak Rumus dan Prosedurnya justru benar (membatasi pada dua rasional / memotong desimal). Klaim salah itu duduk persis di kotak yang paling mungkin dihafal siswa.
2. **Bab 3, 4, dan 5 tidak ada sama sekali — padahal UTS asli mengujinya.** Sembilan subbab (3.1–3.3 limit & kekontinuan, 4.1–4.4 turunan, 5.1–5.3 aplikasi turunan) terdaftar di `curriculum.ts` sebagai materi **Pra-UTS** tetapi tidak mempunyai satu pun halaman, soal, atau skrip. Sementara itu satu-satunya sumber terverifikasi mesin — soal UTS asli — memuat limit (soal 2b, 2c) dan analisis grafik kubik lengkap (soal 4: ekstrem, monoton, cekung, titik belok, paritas). Portal saat ini tidak mengantarkan siswa ke separuh isi UTS-nya sendiri.
3. **Topik UAS yang dijanjikan konfigurasi absen di halaman: turunan invers trigonometri & limit bentuk $e$.** `curriculum.ts` (`uasTopics` Bab 8) menyebut "turunan invers … & limit bentuk e (keluar di UAS 2024 No. 1, 3 & UAS 2025 No. 1)". Di kedua MDX Bab 8: tidak ada satu pun rumus turunan $\arcsin/\arccos/\arctan/\operatorname{arcsec}$, dan tidak ada satu pun rumus/contoh/soal limit bentuk $e$ (bentuk $1^\infty$). Siswa yang mempercayai peta belajar akan masuk UAS dengan dua topik kosong.
4. **Rantai prasyarat putus dan yatim di Bab 6–7.** Subbab 6.1 memakai aturan rantai secara masif dengan `prasyarat: []` kosong karena Bab 4 tidak berhalaman. Subbab 7.2 mencantumkan prasyarat `luas-terhadap-sumbu-x` dan `teorema-dasar-kalkulus` — **kedua slug tidak ada di repo** (subbab 7.1 tidak pernah dibuat; slug TDK sebenarnya `integral-tentu-riemann-dan-tdk`). Tautan prasyarat yang rusak adalah kegagalan navigasi belajar yang nyata, bukan kosmetik.
5. **Langkah pembuktian penentu dilompati di dua tempat yang mengklaim standar anti-lompat.** (a) Subbab 1.3, bukti $\sup\{x>0:x^2<2\}=\sqrt2$: argumen "dengan sifat rapat ada bilangan di ruang itu yang kuadratnya tetap $<2$" tidak mengikuti dari kerapatan saja (menuntut argumen kekontinuan/Archimedean eksplisit, mis. memilih $\delta$ kecil), dan frasa "ruang di antara $s$ dan $\sqrt2$" sirkular karena keberadaan $\sqrt2$ sedang dibuktikan. (b) Subbab 6.2: definisi Riemann diajarkan sebagai materi dosen padahal outline sendiri menyatakan uraian partisi/titik sampel **belum ditemukan di sumber primer** — dan catatan kejujuran halaman tidak mengungkapkannya.

## 2.3 Temuan lintas dimensi (ringkasan)

- **Dimensi 1 (akurasi):** selain temuan 1 & 5a, semua definisi/teorema yang diaudit benar termasuk syarat-syaratnya (TDK mensyaratkan kekontinuan secara eksplisit; turunan invers mensyaratkan $f'\ne0$; arcsec termasuk cabang negatif dan faktor yang benar pada hubungan $\operatorname{arcsec}x=\arccos(1/x)$).
- **Dimensi 2 (sumber):** frontmatter `sumber` ke-15 MDX **persis** cocok dengan pemetaan outline — tidak ada pemalsuan sumber. Kelemahan hanya pada pengungkapan (6.2) dan satu klaim contoh (7.2 Contoh 3).
- **Dimensi 3 (prasyarat):** rantai Bab 1→2 linear dan konsisten. Putus total di Bab 3–5 (tidak ada), bocor kecil di 2.2 ($e^x$, kekontinuan dipakai sebelum diajarkan).
- **Dimensi 4 (Zero-AI):** Bab 1–2 (generasi rombak) memenuhi penuh: intuisi sebelum formal, bedah simbol, Ide/Strategi terlabel. Bab 6–8 (generasi lebih lama) berlangkah lengkap tetapi **tanpa label Ide/Strategi** dan Ringkasan 8.2 berupa paragraf panjang — inkonsistensi format antargenerasi, bukan kedangkalan.
- **Dimensi 5 (teknis MDX/aset):** 28 dari 28 PNG yang direferensikan ada dan relevan; tidak ada path rusak di MDX. Pengecualian tunggal: 7.2 memakai SVG inline non-standar. Tabel MDX rawan `|` di dalam math sudah bersih di file-file yang diaudit.
- **Dimensi 6 (bank soal):** kualitas kunci dan pengecoh tinggi di semua bab; kegagalan murni kuantitatif (Bab 6/7/8 < 15) + skema ganda di file 07 + satu soal duplikat Contoh.
- **Dimensi 7 (verifikasi):** ke-15 skrip `scripts/verify/kalkulus/*.py` berjalan dan **benar-benar menghitung** (bukan konstanta hardcode — diperiksa isinya untuk Bab 8: 25 dan 37 `assert`), dan hasil independen auditor cocok dengan outputnya. Sistem verifikasi repo terbukti dapat dipercaya.
- **Dimensi 8 (notasi):** konsisten ($f^{-1}$, $\ln$, $\log_a$, interval, desimal koma) di semua bab; satu-satunya inkonsistensi adalah format komponen antargenerasi (7.2 paling jauh menyimpang).

---

# BAGIAN 3 — Arsitektur Ulang Kurikulum Kalkulus 0%–100% (Zero-Based Design)

## 3.1 Peta prasyarat (dependency map)

```
Bab 1 Himpunan & Bilangan Real ──► Bab 2 Fungsi & Grafik ──► Bab 3 Limit & Kekontinuan
        │                                  │                          │
        │ (nilai mutlak, sup/inf)          │ (fungsi, trig)           ▼
        │                                  │                   Bab 4 Turunan & Diferensial
        │                                  │                          │
        ▼                                  ▼                          ▼
 (dipakai di 3.1 ε–δ, 6.2 Riemann)  (dipakai di 4.2, 8.5)      Bab 5 Aplikasi Turunan
                                                                      │
                                                                      ▼
                                              Bab 6 Antiturunan & Integral Tentu (TDK)
                                                                      │
                                          ┌───────────────────────────┴───────────────┐
                                          ▼                                           ▼
                                Bab 7 Aplikasi Integral                    Bab 8 Invers & Transenden
                                (luas, volume)                             (ln/exp sebagai integral &
                                                                            turunan — memakai Bab 4 + 6)
```

Aturan rantai yang wajib dijaga: tidak ada subbab yang boleh memakai konsep sebelum subbab pengenalnya (pelanggaran tercatat saat ini: 2.2 memakai $e^x$ & kekontinuan; 6.1 memakai aturan rantai tanpa Bab 4; 8.x memakai turunan tanpa prasyarat metadata ke Bab 4).

## 3.2 Tabel kurikulum final 0%–100%

Status aksi: **PERTAHANKAN** (LOLOS), **REVISI MINOR**, **ROMBAK TOTAL**, **BUAT BARU**, **PECAH** (satu file gabungan dipecah mengikuti outline). Target soal berlaku per subbab ≥5 dan per bab ≥15 (standar validator repo), dengan anjuran ≥6 per subbab.

| Subbab | Judul & Slug | Tag Ujian | Sumber Dosen | Aksi | Aset & Verifikasi | Target Soal |
|---|---|---|---|---|---|---|
| 1.1 | Himpunan dan Operasinya — `himpunan-dan-operasinya` | Pra-UTS | A01–02 | PERTAHANKAN | 2 PNG ada; skrip ada | 6 (terpenuhi: 6) |
| 1.2 | Struktur dan Urutan Bilangan Real — `struktur-dan-urutan-bilangan-real` | Pra-UTS | A03–04, A70 | REVISI MINOR — **perbaiki klaim titik-tengah rapat $\mathbb{Q}$** di kotak Rumus & Tujuan (batasi pada ujung rasional) | 2 PNG ada; skrip ada | 6 (terpenuhi) |
| 1.3 | Supremum, Infimum, dan Kelengkapan — `supremum-infimum-dan-kelengkapan` | Pra-UTS | A04–06, A11–12, A70, A64–65 | REVISI MINOR — tulis ulang bukti $\sup=\sqrt2$ tanpa lompatan (konstruksi $\delta$ eksplisit, dua arah) | 2 PNG ada; skrip ada | 6 (terpenuhi) |
| 1.4 | Interval dan Pertidaksamaan — `interval-dan-pertidaksamaan` | Pra-UTS | A07–08, A46–47, A49, A64 | PERTAHANKAN | 2 PNG ada; skrip ada | 6 (terpenuhi) |
| 1.5 | Nilai Mutlak dan Akar Kuadrat — `nilai-mutlak-dan-akar-kuadrat` | Pra-UTS | A06, A08–11, A46, A48, A50, A64 | PERTAHANKAN (catat syarat kesamaan segitiga kasus tepi) | 2 PNG ada; skrip ada | 6 (terpenuhi) |
| 2.1 | Fungsi: Definisi, Domain, Range, Grafik — `fungsi-domain-dan-grafik` | Pra-UTS | A13–14, A51, A90, A45, A96 | PERTAHANKAN | 2 PNG ada; skrip ada | 6 (terpenuhi) |
| 2.2 | Paritas dan Fungsi Terbatas — `paritas-dan-fungsi-terbatas` | Pra-UTS | A14–16, A43, A66, A71, A45, A96, B18 | REVISI MINOR — samakan rujukan Cek Contoh 1 dengan titik pada PNG (atau regenerasi PNG ke $(\pm3,9)$); ganti contoh $e^x$ & klaim kekontinuan dengan contoh yang sudah dikenal | 2 PNG ada (1 regenerasi bila perlu); skrip ada | 6 (terpenuhi) |
| 2.3 | Operasi, Komposisi, dan Pemodelan — `operasi-dan-komposisi-fungsi` | Pra-UTS | A16–18, A71–72, A74, A45, A64, A73, A96 | PERTAHANKAN (nyatakan asumsi domain $\mathbb{R}$ di soal kal-02-03-003) | 2 PNG ada; skrip ada | 6 (terpenuhi) |
| 2.4 | Fungsi Trigonometri — `fungsi-trigonometri` | Pra-UTS | C07 | REVISI MINOR — nyatakan (dan beri bukti ringkas dari lingkaran satuan) rumus jumlah sudut sebelum menurunkan sudut ganda; perbaiki label Contoh 3 | 2 PNG ada; skrip ada | 6 (terpenuhi) |
| 3.1 | Definisi Limit, Limit Satu Sisi, Teknik Aljabar — `definisi-limit-dan-teknik-aljabar` | Pra-UTS | A19–28*, A45, A96 (UTS no. 2) | **BUAT BARU** | 2 PNG baru (grafik limit sepihak, ε–δ); skrip baru | ≥6 |
| 3.2 | Limit Dasar Trigonometri — `limit-dasar-trigonometri` | Pra-UTS | E03–04 (diagram lingkaran satuan & apit sin t/t), A* | **BUAT BARU** | 2 PNG baru (bukti luas apit, grafik sin x/x); skrip baru | ≥6 |
| 3.3 | Kekontinuan pada Titik dan Interval — `kekontinuan-pada-titik-dan-interval` | Pra-UTS | A*, A45, A96 | **BUAT BARU** | 2 PNG baru (diskontinuitas 3 jenis, IVT); skrip baru | ≥6 |
| 4.1 | Definisi Turunan dan Garis Singgung — `definisi-turunan-dan-garis-singgung` | Pra-UTS | A*, B* | **BUAT BARU** | 2 PNG baru (sekan→tangen, hasil bagi selisih); skrip baru | ≥6 |
| 4.2 | Aturan Dasar, Rantai, Turunan Trigonometri — `aturan-turunan-dan-aturan-rantai` | Pra-UTS | A*, B* | **BUAT BARU** | 1–2 PNG baru; skrip baru | ≥6 |
| 4.3 | Turunan Tingkat Tinggi dan Implisit — `turunan-tingkat-tinggi-dan-implisit` | Pra-UTS | A*, B* | **BUAT BARU** | 1–2 PNG baru; skrip baru | ≥6 |
| 4.4 | Gerak, Laju Terkait, dan Hampiran — `gerak-laju-terkait-dan-hampiran` | Pra-UTS | A*, B* | **BUAT BARU** | 1–2 PNG baru; skrip baru | ≥6 |
| 5.1 | Ekstrem dan Titik Kritis — `ekstrem-dan-titik-kritis` | Pra-UTS | A*, UTS no. 4a | **BUAT BARU** | 2 PNG baru; skrip baru | ≥6 |
| 5.2 | Monoton, Kecekungan, Titik Belok, Sketsa — `monoton-kecekungan-dan-sketsa-grafik` | Pra-UTS | A*, UTS no. 4b–g | **BUAT BARU** — jadikan kubik UTS $x^3-6x^2+9x+5$ contoh terkerjakan penuh (satu-satunya contoh yang dapat terverifikasi dari soal dosen asli) | 2 PNG baru (sketsa kubik UTS); skrip baru | ≥6 |
| 5.3 | Optimasi Terapan — `optimasi-terapan` | Pra-UTS | A* | **BUAT BARU** | 1–2 PNG baru; skrip baru | ≥6 |
| 6.1 | Antiturunan, Integral Tak Tentu, Substitusi — `integral-tak-tentu-dan-substitusi` | Fondasi Wajib UAS | B01, B08–13, C01 | REVISI MINOR — isi `prasyarat` ke 4.2 setelah Bab 4 ada; atributkan langkah $F+C$ ke MVT (5.1); labeli Ide/Strategi | 2 PNG ada; skrip ada | 6 (terpenuhi per subbab; bab kurang — lihat 6.2) |
| 6.2 | Integral Tentu, Riemann, dan TDK — `integral-tentu-riemann-dan-tdk` | Fondasi Wajib UAS | B06–07, E01 (Soal 43) | REVISI MINOR — **ungkapkan di catatan kejujuran** bahwa uraian partisi/titik sampel adalah rekonstruksi buku teks (sumber dosen belum ditemukan); nyatakan penyederhanaan partisi sama lebar | 2 PNG ada; skrip ada | 6 (terpenuhi per subbab) + **tambah ≥3 soal ke file bab** (total 12→≥15) |
| 7.1 | Luas Terhadap Sumbu-x — `luas-terhadap-sumbu-x` | Fondasi Wajib UAS | B02–05 | **BUAT BARU** (menghilangkan slug yatim di prasyarat 7.2) | 2 PNG baru (integral bertanda vs luas, nilai mutlak); skrip baru | ≥6 |
| 7.2 | Luas di Antara Dua Kurva — `luas-antara-dua-kurva` | Fokus Utama UAS | C02–03 | REVISI MINOR (mayor) — migrasi ke template standar + 2 PNG menggantikan SVG inline; perbaiki prasyarat ke slug nyata (`luas-terhadap-sumbu-x`, `integral-tentu-riemann-dan-tdk`); tambah catatan kejujuran; ganti soal duplikat Contoh | 2 PNG baru; skrip ada (tambah fungsi render) | 6 + samakan skema 5 soal lama; **bab total 11→≥15** |
| 7.3 | Volume Benda Putar — `volume-benda-putar` | Fokus Utama UAS | C04–06 | PERTAHANKAN (putuskan klaim "garis $x=c$": tambah 1 contoh sumbu bergeser atau turunkan klaim di curriculum.ts) | 2 PNG ada; skrip ada | 6 (terpenuhi) |
| 8.1 | Fungsi Invers dan Turunannya — `fungsi-invers-dan-turunannya` | Fondasi Wajib UAS | D05–09, D06–08, E02 | **PECAH** dari file gabungan 1 + REVISI: tambah contoh invers kuadrat berdomain terbatas & akar/pangkat; selesaikan status `PERLU_CEK` D06–07 dengan kualifikasi di halaman | 1 PNG ada (`invers-cermin-yx.png`); skrip dipecah | ≥5 |
| 8.2 | Logaritma Natural — `logaritma-natural` | Fondasi Wajib UAS | D01–04 | **PECAH** + REVISI: sisipkan bukti $\ln(xy)=\ln x+\ln y$ dari definisi integral; justifikasi $\ln\lvert x\rvert$ untuk argumen negatif | PNG bersama 8.3 ada; skrip dipecah | ≥5 |
| 8.3 | Eksponensial Natural — `eksponensial-natural` | Fondasi Wajib UAS | D10–12, E05–10, E13 | **PECAH** + REVISI: bukti sifat pangkat $\exp$; **tambah limit bentuk $e$** ($\lim(1+x)^{1/x}=e$, bentuk $1^\infty$) di sini sebagai rumahnya | 1 PNG ada (`ln-dan-eksponensial.png`); skrip dipecah | ≥5 |
| 8.4 | Logaritma Umum dan Diferensiasi Logaritmik — `logaritma-umum-dan-diferensiasi-logaritmik` | Fokus Utama UAS | E11–12, E14–15 | **PECAH** dari file gabungan 2 — isi dipertahankan hampir utuh (terkuat di Bab 8) | 1 PNG ada (`log-umum-basis.png`); skrip dipecah | ≥5 |
| 8.5 | Invers Fungsi Trigonometri — `invers-fungsi-trigonometri` | Fokus Utama UAS | E16–20 | **PECAH** + REVISI BESAR ISI: **tambah turunan keempat invers trigonometri** termasuk $(\operatorname{arcsec}x)'=\frac{1}{\lvert x\rvert\sqrt{x^2-1}}$ sebagai penerapan rumus turunan invers 8.1 | 1 PNG ada (`invers-trig-terbatas.png`); skrip dipecah | ≥5 + **bab total 12→≥15** |

\* Pemetaan halaman A/B untuk Bab 3–5 mengikuti outline (rentang halaman pada `outline.md` subbab 3.1–5.3); karena sumbernya gambar tak terbaca mesin, setiap halaman baru wajib mencantumkan catatan kejujuran adaptasi seperti Bab 1–2, dan contoh yang mengaku "dari dosen" hanya boleh untuk pola yang terverifikasi (UTS asli).

**Jumlah akhir kurikulum:** 8 bab, **29 subbab** (dari 15 halaman eksisting: 9 dipertahankan/direvisi di tempat, 2 file gabungan Bab 8 dipecah menjadi 5, 10 subbab dibuat baru termasuk 7.1).

---

# BAGIAN 4 — Rencana Perubahan `curriculum.ts` & Bank Soal

## 4.1 `src/config/curriculum.ts`

Struktur bab Kalkulus saat ini (8 bab, slug `01`–`08`) **sudah benar dan tidak perlu diubah** — tidak ada slug bab yang ditambah, diganti, atau dihapus. Perubahan yang diperlukan bersifat isi metadata:

1. **Tidak ada perubahan slug bab.** Pemecahan Bab 8 dan penambahan 7.1 terjadi di tingkat subbab (folder MDX + frontmatter), yang tidak dikendalikan `CHAPTERS`.
2. **Putuskan klaim `uasTopics` Bab 7** ("volume … garis $x = c$"): tambahkan contoh sumbu bergeser di 7.3 **atau** hapus frasa "dan garis x = c" dari `uasTopics`. Jangan biarkan klaim > isi.
3. **Klaim `uasTopics` Bab 8 menjadi benar setelah eksekusi Bagian 3** (turunan invers trigonometri masuk 8.5, limit bentuk $e$ masuk 8.3) — tidak perlu diubah, tetapi verifikasi ulang setelah Batch 8 selesai.
4. Catatan: `curriculum.ts` tidak memuat daftar subbab; konsistensi subbab dijaga oleh folder materi + `lint:materi`. Slug prasyarat yatim di 7.2 adalah masalah frontmatter MDX, bukan konfigurasi.

## 4.2 Bank soal YAML

| File | Kondisi | Aksi |
|---|---|---|
| `01-himpunan-dan-bilangan-real.yaml` | 30 soal, LOLOS | Tidak wajib berubah; anjuran +1 soal tingkat 3 per subbab pada kesempatan revisi |
| `02-fungsi-dan-grafik.yaml` | 24 soal, LOLOS | Nyatakan asumsi domain pada kal-02-03-003 |
| `03-limit-dan-kekontinuan.yaml` | **Tidak ada** | BUAT BARU — ≥18 soal (3 subbab × 6) |
| `04-turunan-dan-diferensial.yaml` | **Tidak ada** | BUAT BARU — ≥24 soal (4 subbab × 6) |
| `05-aplikasi-turunan.yaml` | **Tidak ada** | BUAT BARU — ≥18 soal (3 subbab × 6), termasuk pola analisis kubik UTS |
| `06-antiturunan-dan-integral-tentu.yaml` | 12 soal, kunci LOLOS | Tambah ≥3 soal (target 18 = 9/subbab atau tambah subbab soal TDK terapan) |
| `07-aplikasi-integral.yaml` | 11 soal, skema ganda | Konversi 5 soal 07-02 ke skema baru penuh (`sumber: Adaptasi…`, `ujian`, `petunjuk`, `toleransi`, `hasil` string terutip); ganti soal duplikat Contoh (kal-07-02-004); tambah soal 7.1 (≥6) → total ≥17 |
| `08-fungsi-invers-dan-transenden.yaml` | 12 soal, kunci LOLOS | Tambah ≥3 soal: turunan arctan/arcsin, limit bentuk $e$, invers kuadrat terbatas (+ anjuran penggabungan $\ln$) → ≥15, idealnya diselaraskan ke 5 subbab hasil pecah (5 × 5–6 soal) |

Semua soal baru wajib: skema proyek terkini, `hasil` terverifikasi skrip SymPy per subbab, distribusi tingkat per subbab ≥1 mudah / ≥2 sedang / ≥1 sukar (anjuran 2/3/1), dan pembahasan berlangkah dengan alasan pengecoh.

---

# BAGIAN 5 — Risk & Gap Register

| # | Risiko / Celah | Dampak | Mitigasi |
|---|---|---|---|
| R1 | 6 dari 7 PDF sumber **0 karakter teks**; `materi 1.pdf` (96 hlm) tidak ada di repo; 156 tautan render stub rusak | Tidak ada contoh dosen (selain UTS) yang dapat diverifikasi mesin; seluruh pemetaan halaman bertumpu pada outline hasil tinjauan visual manusia/agen terdahulu yang tidak dapat diaudit ulang dari berkas | Minta pemilik mengunggah ulang `materi 1.pdf` + memperbaiki folder render `sources/`; sampai saat itu, pertahankan label "adaptasi terverifikasi skrip" di semua halaman dan larang klaim "soal dosen" kecuali pola UTS |
| R2 | Dua PDF WhatsApp yatim (24 & 25 Nov 2026; 9 + 17 hlm) belum dipetakan | Berisiko memuat topik/latihan yang hilang dari outline — atau mengubah pemetaan Bab 3–5 | Petakan secara visual sebelum Batch Bab 3 dimulai; catat hasilnya ke outline + coverage |
| R3 | Dua baris `PERLU_CEK` Bab 8 belum terkonfirmasi pemilik (contoh D06–07 tidak konsisten y=7 vs y=9; soal buku no. 38 terpotong di E02; impor buku A94 terpotong; substitusi no. 30–38 di B01/C01 belum jelas keberadaannya) | Contoh/latihan tertentu tidak dapat dilengkapi secara sah | Pertahankan kualifikasi jujur di halaman terkait; ajukan satu daftar pertanyaan terkonsolidasi ke pemilik (bukan per batch) |
| R4 | Definisi Riemann (partisi, titik sampel) tidak ditemukan di sumber primer menurut outline sendiri | Subbab 6.2 mengajarkan rekonstruksi buku teks dengan otoritas "materi dosen" yang tidak terbukti | Ungkapkan di catatan kejujuran 6.2 (sudah masuk Batch 6); bila pemilik mempunyai catatan pertemuan Riemann tersendiri, unggah sebagai sumber baru |
| R5 | Klaim UAS di `curriculum.ts` bersumber dari JPG foto yang tidak terbaca mesin | Blueprint UAS (nomor soal per topik) tidak dapat diverifikasi ulang oleh agen mana pun saat ini | Pemilik mengonfirmasi sekali secara tertulis di dokumen ini/PROGRESS; setelah itu klaim dianggap keputusan pemilik, bukan temuan audit |
| R6 | Ukuran repo & memori build: 28 PNG Kalkulus saat ini; kurikulum final menambah ±20 PNG baru; pohon repo keseluruhan sudah membuat build Turbopack di VM 6 GB terkena OOM pada heap 3072/4096 (lolos pada 2048) dan `next build` webpack tidak layak di lingkungan ini | Batch besar berisiko gagal build lokal; waktu verifikasi membengkak | Pertahankan disiplin 2 PNG per subbab pada resolusi saat ini (figsize 8,4 × 3,675 @200 dpi ≈ 100–200 KB/PNG); verifikasi build per batch dengan heap 2048; jangan menggabungkan >4 subbab per batch |
| R7 | Format antargenerasi (Bab 6–8 tanpa label Ide/Strategi; 7.2 template komponen lama; skema YAML ganda di file 07) | Pengalaman belajar tidak seragam; validator masa depan bisa menolak skema lama | Migrasi format dimasukkan sebagai kriteria selesai di batch masing-masing (bukan batch terpisah) |
| R8 | Bank soal Bab 1–2 condong mudah (tingkat 3 hanya 1/6 per subbab) | Latihan kurang menyiapkan pola UTS asli yang berat (soal 2c & 4 UTS bersifat analitis) | Saat membuat bank Bab 3–5, pakai pola 2/2/2 atau 2/3/1 dengan tingkat 3 yang benar-benar analitis; naikkan bertahap bank lama pada batch revisinya |

---

# BAGIAN 6 — Peta Eksekusi Bertahap (Batch Plan)

Prinsip: urutan fondasi → UAS; maksimal 4 subbab per batch; setiap batch = 1 branch dari `origin/main` terbaru, 1 commit per subbab, tanpa push, output bundle. **Definition of Done per batch (berlaku seragam):** (1) `lint:materi` lolos untuk semua materi; (2) `npm run lint` lolos; (3) `validate-soal` bersih untuk file bab yang disentuh; (4) semua skrip verify subbab berjalan dan outputnya cocok dengan `hasil` Contoh & soal; (5) build Turbopack lolos (heap 2048 di VM ini); (6) coverage kalkulus diperbarui hanya pada baris subbab batch itu; (7) bundle terverifikasi + SHA-256 dilaporkan; (8) catatan kejujuran sumber ada di setiap halaman baru/revisi.

| Batch | Isi | Branch usulan | Catatan khusus |
|---|---|---|---|
| **Batch 1 — Perbaikan fatal Bab 1–2** (4 subbab revisi minor) | 1.2 (klaim titik tengah), 1.3 (bukti sup √2), 2.2 (gambar & bocor prasyarat), 2.4 (rumus jumlah sudut + label Contoh 3) | `kalkulus-fix-batch1` | Batch termurah, menutup satu-satunya klaim salah + satu bukti cacat. Selesai bila teks kotak Rumus 1.2 dan bukti 1.3 lolos verifikasi ulang independen |
| **Batch 2 — Bab 3 Limit & Kekontinuan** (3 subbab baru) | 3.1, 3.2, 3.3 + bank soal 03 | `kalkulus-bab3-batch2` | Prasyarat: pemetaan PDF yatim (R2) selesai. Contoh limit fungsi potongan meniru pola UTS no. 2 (terverifikasi) |
| **Batch 3 — Bab 4 Turunan I** (3 subbab baru) | 4.1, 4.2, 4.3 + bank soal 04 (bagian) | `kalkulus-bab4-batch3` | Menutup rantai prasyarat Bab 6 |
| **Batch 4 — Bab 4–5** (4 subbab baru) | 4.4, 5.1, 5.2, 5.3 + sisa bank 04 + bank 05 | `kalkulus-bab5-batch4` | 5.2 wajib memuat analisis penuh kubik UTS sebagai Contoh ujian |
| **Batch 5 — Bab 7 perbaikan** (3 unit) | 7.1 BUAT BARU, 7.2 migrasi format + PNG + prasyarat, bank 07 (konversi skema + ganti duplikat + soal 7.1) | `kalkulus-bab7-batch5` | Menutup slug yatim; setelah batch ini prasyarat Bab 7 utuh |
| **Batch 6 — Bab 6 perbaikan** (2 subbab + bank) | 6.1 (prasyarat ke 4.2, atribusi MVT, label Ide), 6.2 (pengungkapan Riemann), bank 06 (+≥3 soal) | `kalkulus-bab6-batch6` | Bergantung Batch 3 (slug 4.2 harus sudah ada) |
| **Batch 7 — Bab 8 pecah I** (3 subbab) | Pecah file gabungan 1 → 8.1, 8.2, 8.3 (bukti identitas ln, ln\|x\|, contoh invers tambahan, limit bentuk e di 8.3) + bank 08 diselaraskan | `kalkulus-bab8-batch7` | Slug lama `fungsi-invers-ln-dan-eksponensial` pensiun; perbarui prasyarat & tautan yang merujuknya |
| **Batch 8 — Bab 8 pecah II** (2 subbab + bank) | Pecah file gabungan 2 → 8.4, 8.5 (turunan invers trigonometri lengkap di 8.5) + bank 08 mencapai ≥15 | `kalkulus-bab8-batch8` | Verifikasi akhir klaim `uasTopics` Bab 8 di curriculum.ts setelah batch ini |

**Urutan ketergantungan:** Batch 1 kapan pun • Batch 2 setelah R2 • Batch 3 → Batch 4 • Batch 6 setelah Batch 3 • Batch 5, 7, 8 bebas relatif terhadap 2–4 tetapi 7 sebelum 8. Total estimasi: 8 batch, 29 subbab final, ±48 PNG, 8 file bank soal (3 baru), 29 skrip verifikasi.

---

## Lampiran — Metode & Bukti Audit (ringkas)

- Keterbacaan PDF diuji dengan `pypdf` (ekstraksi teks per halaman): Soal UTS 1.655 karakter; enam PDF lain 0 karakter.
- Keberadaan direktori render `sources/` diverifikasi negatif dengan pencarian rekursif di seluruh repo.
- Referensi PNG di MDX dibandingkan mekanis dengan isi `content/statistika/aset-berbayar/kalkulus/`: 28 direferensikan, 28 ada, 0 yatim.
- Jumlah soal per file YAML dihitung dari entri `id`; distribusi `tingkat` dihitung per file; status `<15 soal` dikonfirmasi oleh output `validate-soal` repo untuk file 06, 07, 08.
- Seluruh 15 skrip verify dijalankan ulang: semua exit 0; auditor independen mereproduksi hasilnya dengan skrip SymPy terpisah (bukan skrip repo) untuk Contoh dan sampel kunci.
- Frontmatter `sumber` ke-15 MDX dicocokkan baris demi baris dengan `research/kalkulus/outline.md`: semua cocok.
