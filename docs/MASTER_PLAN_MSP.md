# MASTER PLAN MSP — Audit Forensik Zero-Trust & Arsitektur Ulang Kurikulum 0%–100%

Dokumen ini adalah hasil **Audit Forensik Total (0%–100%)** dan **Master Plan Kurikulum Final** untuk mata kuliah **MSP (Metode Statistika Parametrik)** di **Portal Belajar** (`Next.js 16 / Fumadocs MDX / KaTeX`). Seluruh konten lama diperlakukan sebagai *untrusted* sampai dibuktikan terhadap berkas sumber asli dosen di `research/msp/` dan acuan `docs/MSP_EXAM_BLUEPRINT.md`.

## Metadata Audit

| Butir | Keterangan |
|---|---|
| Tanggal audit | 2026-12-05 |
| Branch / baseline | `plan-master-msp` @ `dff4a36` (= `origin/main`, terverifikasi via `git log`; tree bersih sebelum audit) |
| Prinsip | **ZERO-TRUST** (konten lama tidak diasumsikan benar) + **ANTI-HALUSINASI** (isi berkas dibuka langsung; berkas scan/gambar dilaporkan jujur sebagai `TIDAK TERBACA (SCAN/GAMBAR)`; angka kritis diverifikasi dengan Python, bukan hitungan mental) |
| Cakupan (100%, tanpa sampling) | `research/msp/` — 905 file (84 baris inventaris: 58 berkas lepas/biner + 26 folder ekstrak berisi 847 file `.md`); `content/statistika/msp/` — 32 MDX + 10 YAML; `scripts/verify/msp/` — 32 skrip; `content/statistika/aset-berbayar/msp/` — 55 aset; `src/config/curriculum.ts` (struktur MSP); `docs/MSP_EXAM_BLUEPRINT.md`; `AGENTS.md`; `docs/04`, `docs/05`, `docs/08`; `content-audit/statistika/msp/coverage.md` |
| Metode | Baca penuh semua MDX/YAML; ekstraksi PDF/PPT/PPTX/XLSX/DOCX dengan `pdfinfo`+`pdftotext`+`pdftoppm` (poppler), LibreOffice headless, `openpyxl`, `python-docx`, `md5sum`; pembacaan visual render PNG untuk foto papan & gambar; jalankan 32 skrip verify (32/32 exit 0); hitung ulang independen 119 angka kritis dengan Python/scipy (119/119 cocok); cek silang 118 `hasil` contoh MDX vs output skrip (0 mismatch); cek aset/prasyarat/kurikulum/coverage secara programatik |
| Fase pengerjaan | Fase 1 — Inventarisasi sumber dosen (`research/msp/`); Fase 2 — Audit konten lama 8 dimensi; Fase 3 — Arsitektur ulang kurikulum, rencana `curriculum.ts`/bank soal, risk register, batch plan; Fase 4 — Perakitan dokumen ini. Catatan kerja tiap fase disimpan di `/tmp/audit-msp/` (sementara, tidak di-commit) |
| Batasan audit | READ-ONLY terhadap `content/`, `src/`, `scripts/`, `content-audit/`, `docs/PROGRESS.md`, `AUTOPILOT_QUEUE.md`, `research/`. Satu-satunya file yang dibuat adalah dokumen ini. `AUTOPILOT_QUEUE.md` tidak dibaca |
| Alat yang tidak tersedia | `pypdf`/`PyMuPDF`/`pdfplumber`/`python-pptx` tidak ada di VM (dicek via import); ekstraksi memakai poppler + LibreOffice sebagai gantinya. Tidak ada isi berkas yang ditebak dari nama file |
| Catatan revisi | **2026-12-05 — dua keputusan pemilik:** (1) Bab 12 MSP **tidak ada** dan **tidak keluar di UAS** → seluruh rencana Bab 12 bersyarat dihapus (Batch bersyarat lama gugur; Risk R-3 ditutup). (2) Topik Chi-Square **dianggap ada** (dalam cakupan UAS) → ditempatkan sebagai subbab di **Bab 10** (10.6 Uji Kebaikan-Suai, 10.7 Uji Independensi & Homogenitas), bukan bab tersendiri; sumber dosennya tetap belum ada di repo (Risk R-2). Total final menjadi 12 bab, 58 subbab, 348 soal, 17 batch wajib. Temuan audit BAGIAN 1–2 tidak diubah (bukti historis saat audit). **2026-12-05 — sumber Bab 5/6 baru + dua keputusan pemilik:** branch di-rebase ke `origin/main` `4934113` (termasuk `8fa5832` "tambah sumber dosen MSP Chapter 5 dan Chapter 6"; hash dua commit master plan berubah menjadi `1affe52` & `2fe575a`). Deck asli Bab 5 (48 hlm) & Bab 6 (41 hlm) kini ada di `research/msp/sumber/` dan **dibaca 100%** (TERBACA PENUH) → Risk R-1 **ditutup**; pemetaan sumber 5.1–5.5 & 6.1–6.4 di BAGIAN 3 diperbarui ke halaman deck nyata (struktur subbab tidak berubah). Keputusan pemilik dikunci: (3) notasi proporsi tetap **π** (dosen/Levine), bukan p/p0 gaya UNPAD → Risk R-6 disesuaikan; (4) perluasan `ExamScope` dengan `'fondasi-uas'` **disetujui** (Bab 7) → Risk R-7 ditutup, perubahan C-4 BAGIAN 4 berstatus disetujui; (5) satuan Bab 13 dikunci **square feet** agar 100% konsisten dengan tabel data slide-15 & perhitungan prediksi slide-22 — materi Bab 13 wajib memuat catatan singkat bahwa slide-14 sempat salah ketik satuan tetapi seluruh data & hitungan resmi mengikuti square feet → bagian satuan Risk R-8 ditutup. BAGIAN 1 ditambah 2 baris inventaris baru (907 file total); temuan historis BAGIAN 1–2 dipertahankan dengan catatan revisi berkurung |

## Ringkasan Eksekutif

**Rekap verdict (Fase 2):**

| Jenis file | LOLOS | REVISI MINOR | ROMBAK TOTAL | HAPUS / GABUNG | Total |
|---|---|---|---|---|---|
| MDX | 5 | 26 | 1 | 0 | 32 |
| YAML bank soal | 4 | 4 | 2 | 0 | 10 |

Pola besar: akurasi matematis sangat kuat (119/119 hitung ulang independen cocok, 0 kesalahan angka ditemukan). Kelemahan sistemik bukan pada angka, melainkan pada (a) lubang cakupan kurikulum (Bab 5, 6, sebagian 7, 3.6, 8.6), (b) satu file teknis rusak (TLP 7.3), (c) bank soal lama yang belum auto-verifiable (Bab 1, 2.1, 7, 9.1), dan (d) retrofit blueprint (tag posisi bab + latihan Bagian I/II) yang baru terpenuhi di Bab 2.

**Lima temuan paling fatal (Fase 2 §6, kandidat 5 teratas):**

1. **Bab 5 dan Bab 6 kosong total** (0 MDX, 0 YAML, folder tidak ada) padahal terdaftar di `curriculum.ts` dan memuat inti UTS menurut blueprint §2: Binomial, Poisson, Hipergeometrik (+FKT), Normal & Z-Score & Invers Normal, QQ-Plot, Seragam Kontinu, Eksponensial — 9 subbab outline (5.1–5.5, 6.1–6.4) tanpa satu pun halaman.
2. **`teorema-limit-pusat.mdx` (7.3) rusak teknis + pedagogis**: 2 gambar 404 (prefix `/materi/` + file hilang, baris 51/270), 2 prasyarat menggantung (`distribusi-rataan-sampel`, `normal-dan-standardisasi`), distribusi normal dipakai tanpa pernah diajarkan, `gratis: true` menyendiri, tanpa komponen Zero-AI inti → ROMBAK TOTAL.
3. **Outline 3.6 hilang**: kovariansi sampel, korelasi, diagram pencar, Excel, etika (Chapter 3 hlm. 56–67) tidak punya MDX, padahal Kovariansi & Portofolio keluar di UTS Bagian I+II dan blueprint menandainya Fondasi UAS untuk regresi Bab 13.
4. **Bab 7 hanya 1 dari 4 subbab** (7.3 yatim di urutan 3; 7.1, 7.2, 7.4 belum ada) → fondasi CLT/sampling untuk Bab 8–9 bolong; YAML Bab 7 hanya 5 soal.
5. **Bank soal Bab 1: 17/21 uraian** (`01-pendahuluan.yaml`; 1.2/1.3/1.4 100% uraian) — melanggar docs/05 (soal produksi wajib auto-verifiable). Ditambah 5 uraian di 2.1, 1 di Bab 7, 2 di 9.1 → total 25 uraian MSP.

**Keputusan desain kunci (Fase 3):**

1. **12 bab** (1–11 dan 13). Bab 12 **tidak ada** dan tidak keluar di UAS (keputusan pemilik 2026-12-05) — lompatan nomor 11→13 adalah final, bukan celah. Topik Chi-Square **dianggap ada** (keputusan pemilik 2026-12-05) dan ditempatkan sebagai subbab di Bab 10 (10.6 & 10.7), bukan bab tersendiri; tidak ada registrasi Bab 12 di `curriculum.ts`.
2. **Total 58 subbab** final (Bab 1: 4, Bab 2: 5, Bab 3: 6, Bab 4: 5, Bab 5: 5, Bab 6: 4, Bab 7: 4, Bab 8: 6, Bab 9: 4, Bab 10: 7, Bab 11: 4, Bab 13: 4) — mengikuti pemecahan outline persis, menggantikan 32 MDX lama yang sebagian menggabung 2–4 outline sekaligus.
3. Penggabungan lama yang **dibongkar kembali** ke subbab outline: Bab 3 (4 MDX → 6 subbab; 3.6 dibuat baru), Bab 4 (1 MDX → 5 subbab; 4.5 praktikum dibuat baru), Bab 8 (2 MDX → 6 subbab; 8.6 dibuat baru), Bab 11 (3 MDX → 4 subbab), Bab 13 (3 MDX → 4 subbab). Isi lama yang akurat (119/119 hitung ulang cocok di Fase 2) **dipindah/diadaptasi**, bukan dibuang; status aksinya tetap REVISI MINOR/BUAT BARU per subbab.
4. Bab 5 & 6 (9 subbab) **BUAT BARU** dari deck asli dosen `Chapter 5.pdf` (48 hlm) & `Chapter 6.pdf` (41 hlm) yang ditambahkan pemilik ke `research/msp/sumber/` pada 2026-12-05 (commit `8fa5832`, dibaca 100%, TERBACA PENUH) + latihan/praktikum + blueprint §4 (transkrip UTS). *[Revisi 2026-12-05: sebelumnya direncanakan dari judul slide arsip sekunder karena deck asli belum ada (Risk R-1); kini deck asli tersedia dan menjadi sumber primer — lihat BAGIAN 1 §1G & BAGIAN 3.]*
5. `teorema-limit-pusat` (7.3) **ROMBAK TOTAL** setelah 6.1/7.1/7.2 tersedia; Bab 7 dilengkapi 7.1/7.2/7.4 (BUAT BARU) sehingga tidak ada lagi konsep dipakai sebelum diajarkan.
6. Tag posisi ujian per blueprint §3: **Pra-UTS** (Bab 1–6), **Fondasi Wajib UAS** (Bab 7 + subbab fondasi 3.6/5.2/6.1 yang ditandai ganda), **Fokus Utama UAS** (Bab 8–11, 13; termasuk subbab Chi-Square 10.6/10.7 di Bab 10).

**Struktur kurikulum final (ringkas):** 58 subbab final (Bab 1: 4, Bab 2: 5, Bab 3: 6, Bab 4: 5, Bab 5: 5, Bab 6: 4, Bab 7: 4, Bab 8: 6, Bab 9: 4, Bab 10: 7, Bab 11: 4, Bab 13: 4); target total 348 soal YAML (dari 197). Rincian lengkap ada di BAGIAN 3. **Catatan:** angka "53" pada catatan Fase 3 tidak cocok dengan penjumlahan tabelnya sendiri — lihat "Catatan Ketidakcocokan Antar Fase" di bawah; dokumen ini memakai 58 (penjumlahan tabel, termasuk +2 subbab Chi-Square di Bab 10).

**Risk teratas:** R-2 Chi-Square dianggap ada tetapi sumber dosennya belum ada di repo; R-4 foto papan tulis tak terbaca; R-5 biner praktikum Bab 4 & 5 hilang. *[Revisi 2026-12-05: R-1 (Bab 5 & 6 tanpa sumber dosen) **ditutup** — deck asli ditambahkan & terbaca penuh; R-3 (Bab 12) sudah ditutup keputusan pemilik; R-6 (dua keluarga notasi) disesuaikan — notasi proporsi dikunci ke π (Levine); R-7 (tipe ujian config) **ditutup** — perluasan `ExamScope` `'fondasi-uas'` disetujui pemilik.]* Register lengkap ada di BAGIAN 5.

**Batch eksekusi (ringkas):** 17 batch wajib (B-1 skema & Bab 1 retrofit → B-17 Bab 13 pecah + penutup; subbab Chi-Square Bab 10 dikerjakan pada B-15), tanpa batch bersyarat. Maksimal 3–4 subbab per batch, satu branch per batch, DoD standar per batch. Rincian ada di BAGIAN 6.

## Catatan Ketidakcocokan Antar Fase

Ketidakcocokan berikut dicatat apa adanya (tidak dipilih diam-diam); angka pada BAGIAN 1–6 dipertahankan persis seperti catatan fase asalnya:

1. **Total subbab 53 vs penjumlahan tabel (Fase 3, internal) — diperbarui revisi 2026-12-05.** Fase 3 menyatakan "Total 53 subbab final" dan "Perubahan bersih: +21 subbab (53 − 32)", tetapi penjumlahan per bab pada tabelnya sendiri adalah 4+5+6+5+5+4+4+6+4+5+4+4 = **56**, dan target soal total 336 = 6 × 56 konsisten dengan 56. Komponen pemecahan yang disebut Fase 3 ("pemecahan 6 MDX gabungan menjadi 12 subbab outline (+6)") juga tidak cocok dengan rincian per babnya (6 MDX gabungan → 15 subbab, +9; total perubahan +24). **Revisi 2026-12-05:** dengan +2 subbab Chi-Square di Bab 10 (keputusan pemilik), penjumlahan tabel menjadi **58** dan target soal **348** (= 6 × 58); dokumen ini kini memakai 58 sebagai total final berdasarkan tabel. Angka "53" Fase 3 dinyatakan tidak berlaku.
2. **Jumlah bab "13 bab" (Fase 3, internal) — SELESAI oleh keputusan pemilik 2026-12-05.** Fase 3 menulis "13 bab (1–11, 13) + 1 bab usulan bersyarat (Bab 12)". Pemilik memutuskan Bab 12 tidak ada dan tidak keluar di UAS, sehingga jumlah bab final adalah **12** (Bab 1–11 dan Bab 13) dan tidak ada lagi bab bersyarat.
3. **Chi-Square: pertanyaan terbuka Fase 1 ditutup Fase 3, lalu diputuskan pemilik 2026-12-05.** Fase 1 §5.3 menyatakan sumber chi-square "tidak ditemukan pada fase ini (perlu dicek apakah terselip di deck lain pada Fase 2/3)". Fase 2/3 menyimpulkan tidak ada sumber chi-square di repo dan menjadikannya Risk R-2 + Bab 12 bersyarat. Pemilik kemudian memutuskan topik Chi-Square **dianggap ada** (dalam cakupan UAS) tetapi Bab 12 tidak ada → topik ditempatkan sebagai subbab Bab 10 (10.6/10.7); status sumbernya tetap belum ada di repo (R-2). Rantai buktinya dicatat agar jelas.
4. **Penomoran arsip sekunder vs deck asli Bab 5/6 (revisi 2026-12-05).** Pemetaan lama (outline + Fase 3) memakai nomor slide arsip sekunder (Ch5: 47 slide, Ch6: 40 slide, judul Bahasa Indonesia). Deck asli yang ditambahkan pemilik berjumlah 48 hlm (Ch5) & 41 hlm (Ch6) dengan penomoran halaman berbeda sesudah ±hlm 13 (arsip memadatkan halaman contoh Investment Returns & portofolio; arsip Ch5 slide 46 "Binomial vs Poisson" dan arsip Ch6 slide 31 "Latihan soal" tidak punya halaman padanan di deck). Dokumen ini kini memetakan subbab ke **halaman deck asli** (BAGIAN 3); nomor arsip dipertahankan sebagai rujukan sekunder. Struktur subbab (5.1–5.5, 6.1–6.4) tidak berubah karena urutan topik deck sama dengan urutan judul arsip.

---

## BAGIAN 1 — Inventarisasi Forensik Sumber Dosen (`research/msp/`)

Audit forensik MSP — Portal Belajar. Branch `plan-master-msp` @ `dff4a36` (= `origin/main`, terverifikasi via `git log`; tree bersih sebelum dan sesudah fase ini). Fase ini **READ-ONLY** terhadap repo; satu-satunya output adalah file ini di `/tmp/audit-msp/`.

**Alat yang benar-benar dipakai:** `pdfinfo` + `pdftotext` + `pdftoppm` (poppler) untuk PDF; LibreOffice headless (`soffice --convert-to pdf`) untuk menghitung slide & mengekstrak teks PPT/PPTX (hasil konversi di `/tmp/audit-msp/conv/`); `openpyxl` untuk XLSX; `python-docx` untuk DOCX; `md5sum` untuk deteksi duplikat biner; pembacaan visual render PNG untuk foto papan & gambar. **Tidak tersedia:** `pypdf`/`PyMuPDF`/`pdfplumber`/`python-pptx` (dicek via import — semua TIDAK ADA). Tidak ada isi berkas yang ditebak dari nama file; setiap klaim isi di bawah berasal dari pembukaan berkasnya.

**Total cakupan:** 905 file = 847 file ekstrak `.md` (`hlm-*.md`/`slide-*.md`/`lembar-*.md`/`dokumen.md`) + 16 file `.md` lepas + 20 PDF + 7 PPT + 4 PPTX + 3 XLSX + 2 DOCX + 2 TXT + 2 CSV + 1 PNG + 1 JPG.

**Status keterbacaan** memakai skala: `TERBACA PENUH` (teks terekstrak), `TERBACA SEBAGIAN` (hanya judul/parsial), `TIDAK TERBACA (SCAN/GAMBAR)` (0 teks terekstrak; hanya bisa dibaca visual via render).

---

### 1. Tabel Inventaris

#### 1A. Berkas biner asli di `sumber/pdf-asli/` (22 file — sumber primer)

| No | Path File | Format | Status Keterbacaan | Cakupan Bab/Topik & Jumlah Halaman/Slide | Status Duplikasi / Catatan Khusus |
|---|---|---|---|---|---|
| 1 | `sumber/pdf-asli/Chapter 1 (1).pdf` | PDF (print-to-PDF PowerPoint, Author: Yusep Suparman, Title: Chapter01) | TERBACA PENUH (pdftotext: 20/20 hlm berisi teks, 7.978 karakter) | Bab 1 — Pengantar & pengumpulan data, 20 hlm | Deck Levine *Statistics for Managers* 5e. Folder ekstrak `sumber/Chapter 1 (1).pdf/` = 20 `hlm-*.md` (1:1). Tidak ada PPT pasangan di repo |
| 2 | `sumber/pdf-asli/Chapter 2 (1).pdf` | PDF (print-to-PDF, Chapter02) | TERBACA PENUH (35/35 hlm, 13.430 karakter) | Bab 2 — Penyajian data tabel & grafik, 35 hlm | Folder ekstrak 35 `hlm-*.md` (1:1). Tidak ada PPT pasangan |
| 3 | `sumber/pdf-asli/Chapter 3.pdf` | PDF (print-to-PDF, Chapter03) | TERBACA PENUH (67/67 hlm, 23.587 karakter) | Bab 3 — Ukuran deskriptif numerik, 67 hlm | Folder ekstrak 67 `hlm-*.md` (1:1). Tidak ada PPT pasangan |
| 4 | `sumber/pdf-asli/Chapter 4.pdf` | PDF (print-to-PDF, Chapter04) | TERBACA PENUH (36/36 hlm, 13.657 karakter) | Bab 4 — Peluang dasar, 36 hlm | Folder ekstrak 36 `hlm-*.md` (1:1). Tidak ada PPT pasangan |
| 5 | `sumber/pdf-asli/Chapter 7 (1)_merged.pdf` | PDF gabungan (Producer: iLovePDF) | TERBACA PENUH (81/81 hlm, 30.971 karakter) | Bab 7 (hlm 1–37) + Bab 8 (hlm 38–81) — Sampling & distribusi sampling; selang kepercayaan, 81 hlm | **Duplikat konten** dari `Chapter07.ppt` (37 slide) + `Chapter08.ppt` (44 slide) yang dicetak & digabung (terverifikasi: hlm 40 = slide 3 Chapter08, teks identik). Folder ekstrak 81 `hlm-*.md` |
| 6 | `sumber/pdf-asli/Chapter 9.pdf` | PDF (print-to-PDF, Chapter09) | TERBACA PENUH (51/51 hlm, 19.718 karakter) | Bab 9 — Uji hipotesis satu sampel, 51 hlm | **Duplikat konten persis** dari `Chapter09.ppt` (51 slide; terverifikasi hlm 15 = slide 15, teks identik). Folder ekstrak 51 `hlm-*.md` |
| 7 | `sumber/pdf-asli/Chapter 10.pdf` | PDF (print-to-PDF, Chapter10) | TERBACA PENUH (53/53 hlm, 19.462 karakter) | Bab 10 — Pendugaan & uji dua sampel, 53 hlm | **Duplikat konten persis** dari `Chapter10.ppt` (53 slide; terverifikasi hlm 30 = slide 30). Folder ekstrak 53 `hlm-*.md` |
| 8 | `sumber/pdf-asli/Chapter 11.pdf` | PDF (print-to-PDF, Chapter11) | TERBACA PENUH (48/48 hlm, 16.948 karakter) | Bab 11 — Analisis ragam (ANOVA satu & dua arah), 48 hlm | **Superset** dari `Chapter11.ppt` (41 slide): PDF memuat tambahan ANOVA dua arah (hlm 35–48, terverifikasi hlm 42/45/48) yang tidak ada di PPT. Folder ekstrak 48 `hlm-*.md` |
| 9 | `sumber/pdf-asli/Chapter07.ppt` | PPT biner (Levine 5e, Pearson) | TERBACA PENUH (LibreOffice: 37 slide, 15.179 karakter) | Bab 7 — Sampling & sampling distributions, 37 slide | Duplikat konten hlm 1–37 PDF gabungan (#5). Folder ekstrak 37 `slide-*.md` |
| 10 | `sumber/pdf-asli/Chapter08.ppt` | PPT biner (Levine 5e) | TERBACA PENUH (44 slide) | Bab 8 — Confidence intervals, 44 slide | Duplikat konten hlm 38–81 PDF gabungan (#5). Folder ekstrak 44 `slide-*.md` |
| 11 | `sumber/pdf-asli/Chapter09.ppt` | PPT biner (Levine 5e) | TERBACA PENUH (51 slide) | Bab 9 — Hypothesis testing one sample, 51 slide | Duplikat konten `Chapter 9.pdf` (#6). Folder ekstrak 51 `slide-*.md` |
| 12 | `sumber/pdf-asli/Chapter10.ppt` | PPT biner (Levine 5e) | TERBACA PENUH (53 slide) | Bab 10 — Two-sample tests, 53 slide | Duplikat konten `Chapter 10.pdf` (#7). Folder ekstrak 53 `slide-*.md` |
| 13 | `sumber/pdf-asli/Chapter11.ppt` | PPT biner (Levine 5e, sebagian diterjemahkan ID) | TERBACA PENUH (41 slide) | Bab 11 — ANOVA satu arah s.d. uji Levene, 41 slide | Subset dari `Chapter 11.pdf` (#8); berhenti di Levene (slide 41), tanpa ANOVA dua arah. Folder ekstrak 41 `slide-*.md` |
| 14 | `sumber/pdf-asli/Chapter13 fix.ppt` | PPT biner (Levine 5e, tujuan belajar diterjemahkan ID) | TERBACA PENUH (59 slide, 23.151 karakter) | Bab 13 — Simple linear regression, 59 slide | **Satu-satunya sumber Bab 13**; tidak ada PDF pasangan. Folder ekstrak 59 `slide-*.md`. Catatan lama: slide 14 menyebut m² vs slide 15 kaki persegi (belum terkonfirmasi pemilik) *[Revisi 2026-12-05: pemilik memutuskan satuan tetap **square feet** — slide-14 salah ketik; lihat BAGIAN 3 baris 13.1, Risk R-8, Lampiran B butir 5]* |
| 15 | `sumber/pdf-asli/Pendugaan parameter.ppt` | PPT biner (Tim Teaching Departemen Statistika UNPAD) | TERBACA PENUH (35 slide, 8.668 karakter) | Pendugaan parameter 1 & 2 sampel + berpasangan — menutup sebagian Bab 8 & 10, 35 slide | Deck dosen UNPAD (bukan Levine). Folder ekstrak 35 `slide-*.md`. Slide 9–10 (contoh biaya pendidikan) terbaca teksnya di ekstrak |
| 16 | `sumber/pdf-asli/Pengujian Hipotesis.pptx` | PPTX (Tim Pengajar Departemen Statistika UNPAD, "Chapter IX") | TERBACA PENUH (26 slide, 7.807 karakter) | Pengujian hipotesis 1 & 2 populasi — menutup sebagian Bab 9 & 10, 26 slide | Deck dosen UNPAD. Folder ekstrak 26 `slide-*.md` |
| 17 | `sumber/pdf-asli/LATIHAN SOAL CHAPTER 6 (1).docx` | DOCX | TERBACA PENUH (python-docx: 16 paragraf berisi, 0 tabel) | Latihan Bab 6 — Distribusi peluang kontinu (normal, seragam, eksponensial; soal ekspedisi, kopi, asuransi, portofolio, inverter), 15 soal | **Duplikat konten** dari versi PDF (#18): soal pertama identik kata-per-kata. Folder ekstrak 1 `dokumen.md` |
| 18 | `sumber/pdf-asli/LATIHAN SOAL CHAPTER 6 (1).pdf` | PDF (iLovePDF, 2 hlm) | TERBACA PENUH (5.035 karakter) | Sama dengan #17 | Duplikat format dari DOCX #17. Folder ekstrak 2 `hlm-*.md` |
| 19 | `sumber/pdf-asli/latihan Soal Chapter5 sebaran Diskret (1).docx` | DOCX | TERBACA PENUH (37 paragraf, 1 tabel) | Latihan Bab 5 — Sebaran diskret (nilai harapan, ragam, kombinasi, binomial, Poisson, hipergeometrik, korelasi), 15 soal hitungan kelompok | **Duplikat konten** dari versi PDF (#20). Folder ekstrak 1 `dokumen.md` |
| 20 | `sumber/pdf-asli/latihan Soal Chapter5 sebaran Diskret (1).pdf` | PDF (python-docx → iLovePDF, 3 hlm) | TERBACA PENUH (5.982 karakter) | Sama dengan #19 | Duplikat format dari DOCX #19 (Producer "python-docx" membuktikan PDF dibuat dari DOCX). Folder ekstrak 3 `hlm-*.md` |
| 21 | `sumber/pdf-asli/CHAPTER 11 JUNA MANTAP.xlsx` | XLSX (1 lembar `Lembar1`, 60 baris × 20 kolom, berisi rumus Excel hidup) | TERBACA PENUH (openpyxl) | Bab 11 — Lembar hitung ANOVA satu arah data Club golf (SST/SSW manual), 1 lembar | Dataset/lembar kerja praktikum. Folder ekstrak 1 `lembar-01.md`. Nama file mengindikasikan buatan mahasiswa ("JUNA MANTAP"), bukan template resmi dosen |
| 22 | `sumber/pdf-asli/materi dan pengerjaan soal.pdf` | PDF (iLovePDF, 7 hlm A4) | **TIDAK TERBACA (SCAN/GAMBAR)** — pdftotext menghasilkan **0 karakter** di 7/7 halaman. Dibaca visual via render pdftoppm: 7 foto papan tulis (rumus selang kepercayaan, ukuran sampel, uji dua sampel; tulisan tangan, sebagian buram/terpotong tepi — terverifikasi visual hlm 1 & 5) | Foto papan: Bab 8 (hlm 1), Bab 10 (hlm 2–7) menurut pemetaan outline | Folder ekstrak 7 `hlm-*.md` **hanya berisi header** ("1 gambar, 0 objek vektor", ±200 karakter/file) — tanpa transkripsi isi. Satu-satunya jalan baca = render visual resolusi penuh |

#### 1B. Berkas lepas di `sumber/` — klaster proyek kelompok mahasiswa "Kelompok 6" (BUKAN materi dosen)

| No | Path File | Format | Status Keterbacaan | Cakupan Bab/Topik & Jumlah Halaman/Slide | Status Duplikasi / Catatan Khusus |
|---|---|---|---|---|---|
| 23 | `sumber/6_DATA.xlsx` | XLSX (7 lembar: `Proses_Data`, `Data_ID`, `Data_EN`, `Deskriptif_CI`, `Uji_t`, `ANOVA_Tukey`, `Regresi`) | TERBACA PENUH (openpyxl) | Dataset + analisis tugas kelompok: 129 universitas riset R1 AS (sumber catalog.data.gov, Most-Recent-Cohorts) — deskriptif, CI, uji t, ANOVA+Tukey, regresi SAT→gaji | **Hasil kerja mahasiswa Kelompok 6**, bukan dataset praktikum dosen. Pasangan dengan #24–#27 |
| 24 | `sumber/6_Kampus Elite, Gaji Lebih Tinggi_.pdf` | PDF Canva (Author: FINA HUSNA, 1 hlm A4, 3,3 MB) | TERBACA PENUH (2.178 karakter) | Infografis 1 halaman proyek Kelompok 6 (129 universitas, gaji alumni thn ke-10 $79.653, CI 95%) | Artefak presentasi mahasiswa; bukan sumber dosen |
| 25 | `sumber/6_PPT Kampus Elite, Gaji Lebih Tinggi_.pdf` | PDF Canva (Author: Faza Ilyasa, 10 hlm 16:9, 26 MB) | TERBACA PENUH (2.903 karakter) | Slide presentasi Kelompok 6 "Kampus Elite, Gaji Lebih Tinggi?" MSP Kelas D, 10 slide | Artefak presentasi mahasiswa; file terbesar di `research/msp/` |
| 26 | `sumber/07_Modul_Belajar_Lengkap_V10.pdf` | PDF (Skia, 21 hlm A4) | TERBACA PENUH (46.662 karakter) | Modul belajar buatan Kelompok 6 (4 nama + NPM tercantum) yang membedah analisis #23: deskriptif, uji t 2 populasi, ANOVA & Tukey, korelasi & OLS | **Materi turunan mahasiswa** (sinkron ke #23/#24/#25 per teksnya sendiri) — bukan sumber dosen; berisiko sirkular bila dipakai sebagai acuan kebenaran |
| 27 | `sumber/Cheatsheet_Rumus_dan_QA_Kelompok6.pdf` | PDF (Skia, 6 hlm A4) | TERBACA PENUH (23.615 karakter) | Cheatsheet rumus + bank pertanyaan presentasi Kelompok 6, sinkron ke #23–#25 | Turunan mahasiswa; bukan sumber dosen |
| 28 | `sumber/Teks_Bayangan_Presentasi_WA_Kelompok6.txt` | TXT (197 baris) | TERBACA PENUH | Naskah bicara presentasi Kelompok 6 (pembagian porsi Faza/Marthin/Satria/Fina) | Catatan presentasi mahasiswa |

#### 1C. Berkas lepas di `sumber/` — soal ujian asli & dataset lepas

| No | Path File | Format | Status Keterbacaan | Cakupan Bab/Topik & Jumlah Halaman/Slide | Status Duplikasi / Catatan Khusus |
|---|---|---|---|---|---|
| 29 | `sumber/UAS MSP 2025.xlsx` | XLSX (3 lembar: `Soal 1`, `Soal 2`, `Soal 3`) | TERBACA PENUH (openpyxl; teks soal + data terbaca) | **Naskah/data UAS MSP 2025 asli**: Soal 1 = uji berpasangan BMI wanita perokok (Bab 10.3); Soal 2 = ANOVA dua arah kelembaban tanah × kadar kayu (Bab 11.4); Soal 3 = proporsi erythromycin & kelahiran prematur (Bab 9/10) | Satu-satunya berkas ujian asli di `research/msp/` selain transkrip UTS di blueprint. Tidak ada folder ekstrak untuk file ini |
| 30 | `sumber/Data_cleaned.csv` | CSV (301 baris, 25+ kolom) | TERBACA PENUH | Survei kesehatan mental mahasiswa (CGPA, stres, depresi, kecemasan; 300 responden) | Dataset proyek lain (bukan data dosen MSP; tidak dirujuk outline) |
| 31 | `sumber/jumlah_usaha_mikro_kecil_menengah_umkm_produktif_di_kota_bogor.csv` | CSV (6 baris) | TERBACA PENUH | Data BPS jumlah UMKM Kota Bogor 2019–2023 | Cuplikan data terbuka; tidak dirujuk outline |

#### 1D. Berkas lepas di `sumber/` — template Canva & gambar tak terkait MSP

| No | Path File | Format | Status Keterbacaan | Cakupan Bab/Topik & Jumlah Halaman/Slide | Status Duplikasi / Catatan Khusus |
|---|---|---|---|---|---|
| 32 | `sumber/Biru Kuning Modern Tugas Presentasi Presentasi.pdf` | PDF Canva (10 hlm) | TERBACA (3.480 karakter) | Template "Tugas Presentasi — Nova Team" | Template generik; **bukan materi MSP** |
| 33 | `sumber/Blue Modern Status, Progress & Tracking Infographic Presentation.pdf` | PDF Canva (10 hlm) | TERBACA (3.199 karakter) | Template KPI/progress berbahasa Inggris (teks placeholder) | Template generik; bukan materi MSP |
| 34 | `sumber/Blue and Beige Simple Social Media Data Infographic.pdf` | PDF Canva (1 hlm) | TERBACA (2.246 karakter) | Template infografis berisi *Lorem ipsum* | Template kosong; bukan materi MSP |
| 35 | `sumber/Green Modern Informational Data Infographic.pdf` | PDF Canva (1 hlm) | TERBACA (1.271 karakter) | Template infografis (teks instruksi template) | Template generik; bukan materi MSP |
| 36 | `sumber/Kuning dan Biru Modern Profil Diri Presentasi.pdf` | PDF Canva (13 hlm) | TERBACA (3.987 karakter) | Profil diri pribadi "Adinda Fitria" | Bukan materi MSP |
| 37 | `sumber/Blue Modern KPI Report Presentation.pptx` | PPTX Canva (10 slide) | TERBACA (LibreOffice: 2.435 karakter) | Template "Strategic KPI Report — Borcelle Company" (data fiktif) | Template generik; bukan materi MSP |
| 38 | `sumber/Desain tanpa judul.pptx` | PPTX Canva (10 slide) | TERBACA (2.472 karakter) | Portofolio digital marketing "Morgan Maxwell" | Bukan materi MSP |
| 39 | `sumber/Teal Modern Strategic KPI Report Presentation.pptx` | PPTX Canva (10 slide) | TERBACA (2.791 karakter) | Template KPI "Borcelle Inc." (data fiktif) | Template generik; bukan materi MSP |
| 40 | `sumber/370009825_18205003537255792_9071902169054460498_n.jpg` | JPG (71 KB) | Dibaca visual | Poster infografis STIS "Terobosan Ketangguhan Negeri: Gempa Bumi, BARRATAGA" (ID TEAM SD2O2303000480, stis.ac.id) | Poster lomba mahasiswa institusi lain; bukan sumber MSP |
| 41 | `sumber/satria-data-1.png` | PNG (172 KB) | Dibaca visual | Slide "Hasil Clustering Air Bersih dan Sanitasi Layak di Indonesia" (Telkom University) | Slide proyek lain; bukan sumber MSP |

#### 1E. Catatan `.md`/`.txt` lepas (16 file — sisa pipeline agen/proyek lain)

| No | Path File | Format | Status Keterbacaan | Cakupan Bab/Topik & Jumlah Halaman/Slide | Status Duplikasi / Catatan Khusus |
|---|---|---|---|---|---|
| 42 | `outline.md` (root `research/msp/`) | MD | TERBACA PENUH | Silabus Fase 1: pemetaan Bab 1–13 ke berkas sumber per halaman/slide; menyatakan Bab 12 celah, Bab 5–6 tanpa presentasi asli | **Catatan audit lama** (peta kerja agen sebelumnya) — dipakai sebagai peta, diverifikasi ulang di fase ini |
| 43 | `sumber/AUDIT_LOG.md` (138 baris) | MD | TERBACA | Log audit proyek "HTML MSP" dari pipeline agen lain (menyebut `C:\Users\andra\Downloads\MSP`, model gemini-*) | Catatan audit lama; bukan sumber dosen |
| 44 | `sumber/HANDOFF.md` (171 baris) | MD | TERBACA | Handoff & coordination log proyek HTML MSP yang sama | Catatan audit lama |
| 45 | `sumber/QUALITY_RUBRIC.md` (74 baris) | MD | TERBACA | Rubrik kualitas HTML MSP proyek yang sama | Catatan audit lama |
| 46 | `sumber/BACA_DULU_CHAPTER_5_9.md` (139 baris) | MD | TERBACA | Panduan membuka `MSP_Chapter_5_9_FINAL.html` (file HTML-nya sendiri **tidak ada** di repo) | Catatan lama; rujukan berkas hilang |
| 47 | `sumber/BACA_DULU_FINAL.md` (37 baris) | MD | TERBACA | Panduan `MSP_Chapter_7_8_FINAL.html` (tidak ada di repo) | Catatan lama |
| 48 | `sumber/PANDUAN_EDISI_BARU.md` (96 baris) | MD | TERBACA | Panduan edisi 11 Nov 2026 proyek HTML yang sama | Catatan lama |
| 49 | `sumber/CATATAN_PENYEMPURNAAN.md` (35 baris) | MD | TERBACA | Catatan edisi 10 proyek HTML | Catatan lama |
| 50 | `sumber/CATATAN_V11.md` (18 baris) | MD | TERBACA | Catatan edisi 11 proyek HTML | Catatan lama |
| 51 | `sumber/README_Publication_Package.md` (53 baris) | MD | TERBACA | Dokumentasi paket publikasi dataset `Data(1).xlsx` (dataset 129 universitas) | Dokumentasi proyek Kelompok 6 |
| 52 | `sumber/dataset_summary.md` (71 baris) | MD | TERBACA | Ringkasan dataset 129 universitas | Proyek Kelompok 6 |
| 53 | `sumber/data_dictionary.md` (52 baris) | MD | TERBACA | Kamus data dataset 129 universitas | Proyek Kelompok 6 |
| 54 | `sumber/methods_analysis.md` (46 baris) | MD | TERBACA | Teks metode/analisis dataset 129 universitas | Proyek Kelompok 6 |
| 55 | `sumber/analysis_summary_for_publication.md` (35 baris) | MD | TERBACA | Ringkasan analisis untuk publikasi | Proyek Kelompok 6 |
| 56 | `sumber/citation_template.md` (23 baris) | MD | TERBACA | Template sitasi dataset | Proyek Kelompok 6 |
| 57 | `sumber/publication_checklist.md` (43 baris) | MD | TERBACA | Checklist publikasi dataset | Proyek Kelompok 6 |
| 58 | `sumber/MANIFEST.txt` (16 baris) | TXT | TERBACA | Manifest "Final Upload Package" | Proyek Kelompok 6 |

#### 1F. Folder ekstrak (847 file `.md` — dikelompokkan per folder induk)

Seluruh folder di bawah berada di `sumber/` dan bernama sama dengan berkas asalnya. Jumlah file ekstrak **cocok 1:1** dengan jumlah halaman/slide berkas asli (diverifikasi pdfinfo/LibreOffice). Setiap file ekstrak diawali tautan render `../../../../sources/msp/...png` — folder `sources/` di root repo **tidak ada** (dicek `ls`), sehingga semua tautan render menggantung dan gambar slide tidak tersedia di repo.

| No | Folder Ekstrak | Isi | Status Keterbacaan Ekstrak | Cakupan | Catatan |
|---|---|---|---|---|---|
| 59 | `Chapter 1 (1).pdf/` | 20 `hlm-*.md` (15.396 karakter) | TERBACA PENUH (teks nyata per halaman) | Bab 1 hlm 1–20 | Ekstrak dari #1 |
| 60 | `Chapter 2 (1).pdf/` | 35 `hlm-*.md` (30.533) | TERBACA PENUH | Bab 2 hlm 1–35 | Ekstrak dari #2 |
| 61 | `Chapter 3.pdf/` | 67 `hlm-*.md` (52.193) | TERBACA PENUH | Bab 3 hlm 1–67 | Ekstrak dari #3 |
| 62 | `Chapter 4.pdf/` | 36 `hlm-*.md` (28.453) | TERBACA PENUH | Bab 4 hlm 1–36 | Ekstrak dari #4 |
| 63 | `Chapter 7 (1)_merged.pdf/` | 81 `hlm-*.md` (67.878) | TERBACA PENUH | Bab 7–8 hlm 1–81 | Ekstrak dari #5 |
| 64 | `Chapter 9.pdf/` | 51 `hlm-*.md` (41.511) | TERBACA PENUH | Bab 9 hlm 1–51 | Ekstrak dari #6 |
| 65 | `Chapter 10.pdf/` | 53 `hlm-*.md` (45.728) | TERBACA PENUH | Bab 10 hlm 1–53 | Ekstrak dari #7 |
| 66 | `Chapter 11.pdf/` | 48 `hlm-*.md` (40.979) | TERBACA PENUH | Bab 11 hlm 1–48 | Ekstrak dari #8 |
| 67 | `LATIHAN SOAL CHAPTER 6 (1).pdf/` | 2 `hlm-*.md` (5.911) | TERBACA PENUH | Latihan Bab 6 | Ekstrak dari #18 |
| 68 | `latihan Soal Chapter5 sebaran Diskret (1).pdf/` | 3 `hlm-*.md` (7.950) | TERBACA PENUH | Latihan Bab 5 | Ekstrak dari #20 |
| 69 | `materi dan pengerjaan soal.pdf/` | 7 `hlm-*.md` (1.442 total) | **KOSONG ISI** — hanya header "1 gambar, 0 objek vektor", tanpa transkripsi | Foto papan Bab 8 & 10 | Ekstrak dari #22; tidak bisa dipakai sebagai sumber teks |
| 70 | `Chapter07.ppt/` | 37 `slide-*.md` (23.161) | TERBACA PENUH | Bab 7 slide 1–37 | Ekstrak dari #9 |
| 71 | `Chapter08.ppt/` | 44 `slide-*.md` (31.329) | TERBACA PENUH | Bab 8 slide 1–44 | Ekstrak dari #10 |
| 72 | `Chapter09.ppt/` | 51 `slide-*.md` (32.672) | TERBACA PENUH | Bab 9 slide 1–51 | Ekstrak dari #11 |
| 73 | `Chapter10.ppt/` | 53 `slide-*.md` (37.007) | TERBACA PENUH | Bab 10 slide 1–53 | Ekstrak dari #12 |
| 74 | `Chapter11.ppt/` | 41 `slide-*.md` (41.302) | TERBACA PENUH | Bab 11 slide 1–41 | Ekstrak dari #13 |
| 75 | `Chapter13 fix.ppt/` | 59 `slide-*.md` (54.996) | TERBACA PENUH | Bab 13 slide 1–59 | Ekstrak dari #14 |
| 76 | `Pendugaan parameter.ppt/` | 35 `slide-*.md` (20.450) | TERBACA PENUH | Bab 8/10 slide 1–35 | Ekstrak dari #15 |
| 77 | `Pengujian Hipotesis.pptx/` | 26 `slide-*.md` (14.571) | TERBACA PENUH | Bab 9/10 slide 1–26 | Ekstrak dari #16 |
| 78 | `LATIHAN SOAL CHAPTER 6 (1).docx/` | 1 `dokumen.md` (5.817) | TERBACA PENUH | Latihan Bab 6 | Ekstrak dari #17 |
| 79 | `latihan Soal Chapter5 sebaran Diskret (1).docx/` | 1 `dokumen.md` (7.427) | TERBACA PENUH | Latihan Bab 5 | Ekstrak dari #19 |
| 80 | `CHAPTER 11 JUNA MANTAP.xlsx/` | 1 `lembar-01.md` (8.413) | TERBACA PENUH | Lembar ANOVA Club golf | Ekstrak dari #21 |
| 81 | `Praktikum 2_Chapter 4_MSP.xlsx/` | 1 `lembar-01.md` (47.494) | TERBACA PENUH | Praktikum Bab 4: simulasi 100 percobaan, RANDBETWEEN/RAND, Bayes | **Biner XLSX asli TIDAK ADA di repo** (folder ini direktori ekstrak; `find` tidak menemukan berkas .xlsx praktikum) — hanya ekstrak yang tersisa |
| 82 | `Praktikum 2_Latihan Soal Chapter 5_MSP.xlsx/` | 7 `lembar-*.md` (11.654) | TERBACA PENUH | Praktikum/latihan Bab 5 (7 lembar) | **Biner XLSX asli TIDAK ADA di repo** — sama seperti #81 |
| 83 | `arsip-sekunder-ch5/` | 47 `slide-*.md` (15.798 total) | **TERBACA SEBAGIAN — JUDUL SAJA**: seluruh 47 file hanya berisi 1 baris judul slide (±110 karakter isi/file; diverifikasi programatik: 47/47 < 250 karakter isi) | Bab 5 — judul 47 slide sebaran diskret | Header ekstrak menyatakan: "Salinan gambar dari slides_webp.json … Berkas presentasi asli belum ditemukan." Gambar slide tidak ada di repo |
| 84 | `arsip-sekunder-ch6/` | 40 `slide-*.md` (14.054 total) | **TERBACA SEBAGIAN — JUDUL SAJA**: 40/40 file < 250 karakter isi | Bab 6 — judul 40 slide sebaran kontinu | Sama seperti #83 |

#### 1G. Berkas baru pasca-audit — deck asli Bab 5 & 6 (revisi 2026-12-05)

Dua berkas berikut ditambahkan pemilik ke `research/msp/sumber/` pada commit `8fa5832` ("chore(research): tambah sumber dosen MSP Chapter 5 dan Chapter 6", 2026-12-05) **sesudah** audit Fase 1 selesai. Keduanya dibuka dan dibaca 100% pada revisi ini (pdfinfo + pdftotext penuh + render visual halaman grafik via pdftoppm). Berkas ini berada langsung di `sumber/` (bukan `sumber/pdf-asli/`) dan belum mempunyai folder ekstrak `hlm-*.md`.

| No | Path File | Format | Status Keterbacaan | Cakupan Bab/Topik & Jumlah Halaman/Slide | Status Duplikasi / Catatan Khusus |
|---|---|---|---|---|---|
| 85 | `sumber/Chapter 5.pdf` | PDF (print-to-PDF PowerPoint, Author: Yusep Suparman, Title: Chapter05, 629.924 byte) | TERBACA PENUH (pdftotext: 48/48 hlm berisi teks, 43.466 karakter; render visual halaman grafik terkonfirmasi) | Bab 5 — Some Important Discrete Probability Distributions, 48 hlm: variabel acak diskret & distribusi peluang (hlm 3–7), nilai harapan (8–9), varians/SD (10–11), kovarians & contoh Investment Returns (12–17), jumlah dua variabel acak & portofolio (18–21), Binomial (23–35), Poisson (36–42), Hipergeometrik + FKT (43–47), ringkasan (48) | Deck Levine 5e yang sama keluarganya dengan #1–#8. **Bukan duplikat** arsip-sekunder-ch5 (#83): arsip hanya judul 47 slide Bahasa Indonesia; deck ini teks penuh 48 hlm Bahasa Inggris. Notasi: binomial memakai **p** (peluang sukses); koefisien korelasi ρXY **tidak ada** di deck (hanya kovarians σXY). Salah cetak deck: σY tertulis 193,71 (hlm 16, benar) vs 193,21 (hlm 21) |
| 86 | `sumber/Chapter 6.pdf` | PDF (print-to-PDF PowerPoint, Author: Yusep Suparman, Title: Chapter06, 594.667 byte) | TERBACA PENUH (pdftotext: 41/41 hlm berisi teks, 31.258 karakter; render visual hlm 6 & 33 terkonfirmasi) | Bab 6 — The Normal Distribution and Other Continuous Distributions, 41 hlm: variabel acak kontinu (hlm 3), Normal (4–7), standardisasi Z (8–13), peluang = luas (14–15), Tabel Z (16–17), prosedur & contoh peluang (18–24), invers normal (25–27), pemeriksaan normalitas & QQ-Plot (28–33), Seragam kontinu (34–37), Eksponensial (38–40), ringkasan (41) | Deck Levine 5e. **Bukan duplikat** arsip-sekunder-ch6 (#84, judul 40 slide). Simbol π di deck ini hanya konstanta matematika 3,14159 (hlm 5, 10) — bukan notasi proporsi. Salah cetak deck: label gambar hlm 20 menulis σ=10 padahal contoh memakai σ=5,0 |

**Total baris inventaris: 86 baris** (60 berkas lepas/biner individual + 26 folder ekstrak) mencakup 907 file. *[Revisi 2026-12-05: sebelumnya 84 baris / 905 file; +2 baris & +2 file dari §1G.]*

---

### 2. Klasifikasi Sumber

| Kategori | Isi | Jumlah |
|---|---|---|
| **MATERI INTI DOSEN** | Deck Levine *Statistics for Managers* 5e (Pearson) yang dicetak/dipresentasikan dosen: Chapter 1, 2, 3, 4 (PDF saja); Chapter 7+8 (PDF gabungan + PPT); Chapter 9, 10 (PDF+PPT identik); Chapter 11 (PDF 48 ⊃ PPT 41); Chapter 13 (PPT saja). Deck Tim Pengajar Statistika UNPAD: `Pendugaan parameter.ppt` (35 slide), `Pengujian Hipotesis.pptx` (26 slide). *[Revisi 2026-12-05: + Chapter 5 (48 hlm) & Chapter 6 (41 hlm) di `sumber/` (#85–#86) — deck Levine yang sama, TERBACA PENUH.]* | 12 deck unik (dalam 17 berkas biner PDF/PPT/PPTX di `pdf-asli/` + 2 PDF di `sumber/`) + folder ekstraknya (Bab 5/6 belum punya folder ekstrak) |
| **SOAL LATIHAN / UJIAN ASLI** | Latihan Bab 5 (15 soal, DOCX+PDF duplikat), Latihan Bab 6 (15 soal, DOCX+PDF duplikat), `UAS MSP 2025.xlsx` (3 soal ujian + data), transkrip 10 soal UTS di `docs/MSP_EXAM_BLUEPRINT.md` §4 (di luar `research/msp/`) | 3 berkas ujian/latihan unik |
| **DATASET PRAKTIKUM (XLSX)** | `CHAPTER 11 JUNA MANTAP.xlsx` (lembar ANOVA manual — buatan mahasiswa), ekstrak Praktikum Bab 4 (1 lembar) & Praktikum Bab 5 (7 lembar) **tanpa biner asli** | 1 biner + 2 set ekstrak yatim |
| **CATATAN AUDIT LAMA** | `outline.md`, `AUDIT_LOG.md`, `HANDOFF.md`, `QUALITY_RUBRIC.md`, `BACA_DULU_*`, `PANDUAN_EDISI_BARU.md`, `CATATAN_*` (sisa proyek HTML MSP pipeline agen lain; berkas HTML yang dirujuk tidak ada di repo) | 9 file |
| **TURUNAN / PROYEK MAHASISWA (bukan sumber dosen)** | Klaster Kelompok 6: `6_DATA.xlsx`, infografis, PPT presentasi, `07_Modul_Belajar_Lengkap_V10.pdf`, `Cheatsheet_Rumus_dan_QA_Kelompok6.pdf`, naskah presentasi, 7 file dokumentasi dataset, `MANIFEST.txt`. Dataset lepas: `Data_cleaned.csv`, CSV UMKM Bogor | ±16 file |
| **TEMPLATE / TIDAK TERKAIT** | 5 PDF + 3 PPTX template Canva generik (termasuk 1 berisi Lorem ipsum), poster STIS (JPG), slide clustering Telkom (PNG) | 10 file |
| **DUPLIKAT (konten sama, format/lokasi beda)** | (a) Setiap folder ekstrak = duplikat teks dari biner asalnya di `pdf-asli/`; (b) Chapter 9/10 PDF = cetakan PPT-nya; Chapter 7 merged PDF = cetakan gabungan Chapter07+08.ppt; Chapter 11 PDF ⊃ PPT; (c) Latihan Bab 5 & 6: DOCX = PDF (PDF dibuat dari DOCX, bukti Producer "python-docx"); (d) **tidak ada** duplikat biner persis (MD5 semua berbeda) | — |

**Catatan provenance penting:** deck "Chapter" adalah slide penerbit Levine 5e (© 2008 Pearson Prentice-Hall) dalam Bahasa Inggris, dicetak ke PDF oleh dosen (Author: Yusep Suparman). Sebagian slide Chapter11/13 sudah diterjemahkan ke Bahasa Indonesia. Deck UNPAD (`Pendugaan parameter`, `Pengujian Hipotesis`) adalah slide tim pengajar dalam Bahasa Indonesia dengan notasi lokal (mis. π untuk proporsi populasi). Dua keluarga sumber ini berpotensi berbeda notasi — relevan untuk audit Fase 2.

---

### 3. Ringkasan Cakupan per Bab MSP (Bab 1–13)

Pemetaan mengikuti `outline.md` yang diverifikasi ulang terhadap jumlah halaman/slide nyata dan sampel isi.

| Bab | Sumber primer yang menutup | Halaman/Slide spesifik | Kekuatan sumber |
|---|---|---|---|
| 1 — Pengantar | Chapter 1 (1).pdf | hlm 1–20 (1.1: 1–6; 1.2: 7–11; 1.3: 12–17; 1.4: 18–20) | KUAT — teks penuh |
| 2 — Penyajian data | Chapter 2 (1).pdf | hlm 1–35 (2.1: 1–7; 2.2: 8–13; 2.3: 14–20; 2.4: 21–26; 2.5: 27–35) | KUAT — teks penuh |
| 3 — Ukuran deskriptif | Chapter 3.pdf | hlm 1–67 (3.1: 1–10,17–20; 3.2: 11–16; 3.3: 21–38; 3.4: 39–50; 3.5: 51–55; 3.6: 56–67) | KUAT — teks penuh |
| 4 — Peluang dasar | Chapter 4.pdf + Praktikum 2_Chapter 4 (ekstrak saja) | hlm 1–36 (4.1: 1–13; 4.2: 14–20; 4.3: 21–29; 4.4: 30–36); praktikum 1 lembar | KUAT untuk teori; biner praktikum hilang |
| 5 — Sebaran diskret | `Chapter 5.pdf` (#85, ditambahkan 2026-12-05) + Latihan Bab 5 (15 soal) + Praktikum Bab 5 (7 lembar ekstrak, tanpa biner); judul 47 slide arsip-sekunder-ch5 kini hanya rujukan sekunder | hlm 1–48 (5.1: 1–11; 5.2: 12–21; 5.3: 22–35; 5.4: 36–42; 5.5: 43–47; ringkasan 48) | **KUAT** *[revisi 2026-12-05; sebelumnya LEMAH — tanpa deck dosen]* — teks penuh; catatan: koefisien korelasi ρXY tidak ada di deck (hanya kovarians) |
| 6 — Sebaran kontinu | `Chapter 6.pdf` (#86, ditambahkan 2026-12-05) + Latihan Bab 6 (15 soal); judul 40 slide arsip-sekunder-ch6 kini hanya rujukan sekunder | hlm 1–41 (6.1: 1–27; 6.2: 28–33; 6.3: 34–37; 6.4: 38–40; ringkasan 41) | **KUAT** *[revisi 2026-12-05; sebelumnya LEMAH]* — teks penuh |
| 7 — Sampling & distribusi sampling | Chapter 7 merged PDF hlm 1–37 = Chapter07.ppt | hlm/slide 1–37 (7.1: 1–13; 7.2: 14–25; 7.3 CLT: 26–31; 7.4: 32–37) | KUAT — teks penuh (2 format identik) |
| 8 — Selang kepercayaan | Chapter 7 merged hlm 38–81 = Chapter08.ppt + Pendugaan parameter.ppt slide 1–15 + foto papan hlm 1 | hlm 38–81 / slide 1–44 (8.1: 38–45; 8.2: 46–51; 8.3: 52–58; 8.4: 59–63; 8.5: 64–70; 8.6: 71–81) | KUAT untuk slide; foto papan hanya visual |
| 9 — Uji hipotesis 1 sampel | Chapter 9.pdf = Chapter09.ppt + Pengujian Hipotesis.pptx slide 1–17 + Pendugaan slide 34–35 | hlm/slide 1–51 (9.1: 1–14,50–51; 9.2: 15–36; 9.3: 37–43; 9.4: 44–49) | KUAT — dua keluarga deck (Levine + UNPAD) |
| 10 — Dua sampel | Chapter 10.pdf = Chapter10.ppt + Pendugaan slide 16–33 + Pengujian Hipotesis slide 18–26 + foto papan hlm 2–7 + UAS 2025 Soal 1 | hlm/slide 1–53 (10.1: 1–11; 10.2: 12–21; 10.3: 22–33; 10.4: 34–42; 10.5: 43–53) | KUAT untuk slide; foto papan hanya visual |
| 11 — ANOVA | Chapter 11.pdf (48) + Chapter11.ppt (41, subset) + CHAPTER 11 JUNA MANTAP.xlsx + UAS 2025 Soal 2 | PDF hlm 1–48 (11.1: 1–9; 11.2: 10–28; 11.3: 29–34; 11.4 dua arah: 35–48) | KUAT — ANOVA dua arah hanya di PDF |
| 12 — ? | **Tidak ada sumber sama sekali** | — | **KOSONG** — outline menyatakan "celah silabus", perlu konfirmasi pemilik |
| 13 — Regresi linear sederhana | Chapter13 fix.ppt saja | slide 1–59 (13.1: 1–23; 13.2: 24–34; 13.3: 35–47; 13.4: 48–59) | KUAT teks, tetapi **sumber tunggal** tanpa pembanding PDF; satuan data rumah dikunci **square feet** oleh keputusan pemilik 2026-12-05 (slide-14 salah ketik — lihat BAGIAN 3 baris 13.1) |

---

### 4. Daftar File Tidak Terbaca / Terbaca Sebagian

| File | Status | Bukti |
|---|---|---|
| `sumber/pdf-asli/materi dan pengerjaan soal.pdf` (7 hlm) | **TIDAK TERBACA (SCAN/GAMBAR)** | pdftotext = 0 karakter di 7/7 halaman. Render pdftoppm hlm 1 & 5 dibaca visual: foto papan tulis kelas (rumus CI, ukuran sampel, uji dua sampel). Tulisan tangan sebagian buram & terpotong tepi; angka/notasi tertentu tidak dapat dipastikan dari render 60 dpi |
| `sumber/materi dan pengerjaan soal.pdf/hlm-01..07.md` (7 file ekstrak) | **KOSONG ISI** | Total 1.442 karakter untuk 7 file = header saja ("1 gambar, 0 objek vektor"); nol transkripsi |
| `sumber/arsip-sekunder-ch5/slide-01..47.md` (47 file) | **TERBACA SEBAGIAN — JUDUL SAJA** | Verifikasi programatik: 47/47 file berisi < 250 karakter isi (1 baris judul). Isi slide (teks/rumus/contoh) tidak ada; gambar sumber (`slides_webp.json`) tidak ada di repo; tautan render `sources/` menggantung |
| `sumber/arsip-sekunder-ch6/slide-01..40.md` (40 file) | **TERBACA SEBAGIAN — JUDUL SAJA** | 40/40 file < 250 karakter isi; sama seperti di atas |
| Seluruh tautan `[Render sumber/slide]` di 847 file ekstrak | **MENGGANTUNG** | Folder `<repo>/sources/` tidak ada (`ls` gagal) — tidak ada satu pun PNG render slide/halaman di repo (satu-satunya PNG di `research/msp/` adalah `satria-data-1.png` yang tak terkait) |
| `Praktikum 2_Chapter 4_MSP.xlsx` & `Praktikum 2_Latihan Soal Chapter 5_MSP.xlsx` (biner) | **TIDAK ADA DI REPO** | `find` hanya menemukan direktori ekstrak ber nama sama; tidak ada berkas .xlsx praktikum. Yang tersisa hanya `lembar-*.md` |
| Berkas HTML proyek lama (`MSP_Chapter_5_9_FINAL.html`, `MSP_Chapter_7_8_FINAL.html`, ZIP paket) | **TIDAK ADA DI REPO** | Dirujuk oleh `BACA_DULU_*.md`/`PANDUAN_EDISI_BARU.md` tetapi tidak ditemukan di `research/msp/` |

Tidak ada PDF/PPTX/XLSX/DOCX lain yang gagal diekstrak: seluruh 10 PDF Bab + 2 PDF latihan terekstrak penuh tanpa halaman kosong; seluruh 11 PPT/PPTX terkonversi LibreOffice dan terekstrak teksnya; 3 XLSX + 2 DOCX terbaca openpyxl/python-docx.

---

### 5. Temuan Gap Awal terhadap Blueprint

Acuan: `docs/MSP_EXAM_BLUEPRINT.md` §2 (topik UTS: variabel acak diskrit/kontinu, kovariansi & portofolio, Binomial, Poisson, Hipergeometrik+FKT, Normal & Z & invers normal, QQ-Plot, Seragam kontinu, Eksponensial; fokus UAS: distribusi sampling & CLT, CI, uji hipotesis 1 & 2 populasi, Chi-Square/proporsi, ANOVA, regresi & korelasi; fondasi UAS: Z-score/Tabel Z, kovariansi, variabel acak/sampel).

1. **Bab 5 & 6 — sumber dosen praktis tidak ada (gap terbesar).** Seluruh topik UTS inti (Binomial, Poisson, Hipergeometrik+FKT, Normal/Z/invers, QQ-Plot, Seragam, Eksponensial, kovariansi-portofolio) berada di Bab 5–6, tetapi repo hanya menyimpan **judul slide** (arsip sekunder) + 15 soal latihan per bab + ekstrak praktikum Bab 5. Tidak ada definisi, rumus, asumsi, atau contoh dosen yang bisa diverifikasi. Setiap materi Bab 5/6 yang sudah ditulis agen lama **tidak dapat dibuktikan terhadap sumber dosen** dari repo ini — hanya terhadap judul slide dan soal latihan. *[Revisi 2026-12-05: gap ini **tertutup** — pemilik menambahkan deck asli `Chapter 5.pdf` (48 hlm) & `Chapter 6.pdf` (41 hlm) ke `research/msp/sumber/` (commit `8fa5832`); keduanya dibaca 100% dan TERBACA PENUH (§1G). Seluruh topik UTS inti di atas terkonfirmasi ada di deck dengan definisi, rumus, dan contoh. Sisa catatan: koefisien korelasi ρXY tidak tampil eksplisit di deck Bab 5 (hanya kovarians σXY) sehingga "korelasi dari kovarians" pada 5.2 adalah turunan yang wajib dilabeli.]*
2. **Bab 12 — kosong total.** Tidak ada berkas, judul, atau petunjuk topik. Blueprint tidak menyebut Bab 12; outline menandainya celah silabus. Perlu keputusan pemilik: bab ini diajarkan atau tidak.
3. **Uji Chi-Square** disebut blueprint sebagai fokus UAS, tetapi tidak ada bab/slide sumber yang jelas memuatnya: tidak ada Chapter 12 (tempat lazim chi-square dalam urutan Levine), dan tidak ada deck chi-square terpisah. Sumber chi-square di repo = **tidak ditemukan** pada fase ini (perlu dicek apakah terselip di deck lain pada Fase 2/3).
4. **Foto papan tulis (Bab 8 & 10)** hanya terbaca visual dan sebagian buram; angka/notasi papan yang dipakai agen lama tidak bisa diverifikasi teks — harus dibaca dari render resolusi penuh bila dipakai.
5. **Dua keluarga notasi** (Levine Inggris vs UNPAD Indonesia, mis. π vs p untuk proporsi populasi) hidup berdampingan di Bab 8–10 — risiko inkonsistensi notasi antar-bab untuk diaudit Fase 2.
6. **Klaster Kelompok 6 (±16 file, termasuk file 26 MB)** adalah hasil kerja mahasiswa yang mengolah dataset eksternal; modul & cheatsheet-nya adalah turunan sekunder. Bila agen lama pernah memakainya sebagai "sumber", itu sirkular — perlu dicek di Fase 2 apakah ada materi portal yang bersandar padanya.
7. **10 file template/sampah Canva + 2 gambar tak terkait** tidak punya nilai sumber; keberadaannya mengotori inventaris dan berisiko salah kutip.
8. **Biner praktikum Bab 4 & 5 hilang**; ekstrak lembarnya ada tetapi rumus Excel hidup (RANDBETWEEN dll.) tidak bisa diverifikasi ulang dari biner.

---

### 6. Konfirmasi Kepatuhan Fase 1

- Branch `plan-master-msp` @ `dff4a36`, tree bersih (`git status --short` kosong) sebelum & sesudah fase ini.
- **Nol file repo diubah/ditambah/dihapus.** Semua hasil konversi/render berada di `/tmp/audit-msp/conv/`.
- `AUTOPILOT_QUEUE.md` tidak dibaca. MDX/YAML konten tidak dinilai (Fase 2).
- Output fase ini: `/tmp/audit-msp/01-inventaris.md` (file ini).

---

## BAGIAN 2 — Audit Forensik Konten Agen Lama (8 Dimensi)

Tanggal audit: 2026-12-05 · Repo `~/workspace/portal-belajar` · Branch `plan-master-msp` di `dff4a36` (terverifikasi: branch benar, tree bersih di awal audit).
Cakupan tanpa sampling: 32 MDX + 10 YAML di `content/statistika/msp/`, 32 skrip `scripts/verify/msp/`, 55 aset `content/statistika/aset-berbayar/msp/`, `src/config/curriculum.ts` (MSP), `docs/MSP_EXAM_BLUEPRINT.md`, `AGENTS.md`, `docs/04`, `docs/05`, `docs/08`, `content-audit/statistika/msp/coverage.md`, inventaris Fase 1 (`01-inventaris.md`).
Metode: baca penuh semua MDX/YAML; jalankan 32 skrip verify (semua exit 0); hitung ulang independen 119 angka kritis dengan Python/scipy (semua cocok); cek silang 118 `hasil` contoh MDX vs output skrip (0 mismatch); cek aset/prasyarat/kurikulum/coverage secara programatik. READ-ONLY: tidak ada file repo yang diubah.

Ringkasan verdict: MDX — LOLOS 5, REVISI MINOR 26, ROMBAK TOTAL 1, HAPUS-GABUNG 0. YAML — LOLOS 4, REVISI MINOR 4, ROMBAK TOTAL 2.
Pola besar: akurasi matematis sangat kuat (119/119 hitung ulang cocok, 0 kesalahan angka ditemukan). Kelemahan sistemik bukan pada angka, melainkan pada (a) lubang cakupan kurikulum (Bab 5, 6, sebagian 7, 3.6, 8.6), (b) satu file teknis rusak (TLP 7.3), (c) bank soal lama yang belum auto-verifiable (Bab 1, 2.1, 7, 9.1), dan (d) retrofit blueprint (tag posisi bab + latihan Bagian I/II) yang baru terpenuhi di Bab 2.

---

### 1. Tabel verdict per file

#### 1a. MDX (32 file)

| # | File | Verdict | Alasan ringkas |
|---|---|---|---|
| 1 | `01-pendahuluan/peran-dan-jenis-statistika.mdx` (1.1) | REVISI MINOR | Isi kuat; belum ada tag posisi bab + latihan Bagian I/II blueprint; hanya 3 contoh |
| 2 | `01-pendahuluan/populasi-sampel-dan-asal-data.mdx` (1.2) | REVISI MINOR | Idem; tanpa KapanDipakai/KamusSimbol |
| 3 | `01-pendahuluan/jenis-variabel-dan-skala-pengukuran.mdx` (1.3) | REVISI MINOR | Idem |
| 4 | `01-pendahuluan/penataan-lembar-excel.mdx` (1.4) | REVISI MINOR | Idem; ekstensi editorial (nilai hilang) ditandai jujur — baik |
| 5 | `02-penyajian-data/data-kategorik.mdx` (2.1) | **LOLOS** | Blueprint lengkap (tag + Bagian I/II), angka terkunci skrip |
| 6 | `02-penyajian-data/data-numerik-dan-distribusi-frekuensi.mdx` (2.2) | **LOLOS** | Idem |
| 7 | `02-penyajian-data/histogram-poligon-dan-ogive.mdx` (2.3) | **LOLOS** | Idem; ogive "lebih dari" ditandai turunan — jujur |
| 8 | `02-penyajian-data/penyajian-dua-variabel.mdx` (2.4) | **LOLOS** | Idem |
| 9 | `02-penyajian-data/deret-waktu-dan-mutu-grafik.mdx` (2.5) | **LOLOS** | Idem; pelanggaran prinsip sumbu nol oleh sumber sendiri diakui + digambar ulang |
| 10 | `03-ukuran-deskriptif/ukuran-pemusatan-dan-letak.mdx` (3.1) | REVISI MINOR | Gabungan outline 3.1+3.2; prasyarat hanya `data-kategorik`; tanpa tag/Bagian I–II |
| 11 | `03-ukuran-deskriptif/ukuran-penyebaran-dan-bentuk.mdx` (3.2) | REVISI MINOR | Tanpa tag/Bagian I–II saja |
| 12 | `03-ukuran-deskriptif/statistik-excel-dan-ukuran-populasi.mdx` (3.3) | REVISI MINOR | Tanpa tag/Bagian I–II saja |
| 13 | `03-ukuran-deskriptif/eksplorasi-grafis-dan-pencilan.mdx` (3.4) | REVISI MINOR | Tanpa tag/Bagian I–II saja; salah cetak sumber (pagar atas dari Q1) dikoreksi terbuka |
| 14 | `04-peluang-dasar/peluang-dasar-dan-bayes.mdx` (4.1) | REVISI MINOR | Satu MDX memuat outline 4.1–4.4 (hlm. 1–36); praktikum 4.5 tidak terpisah; prasyarat melompati 3.3/3.4; tanpa tag/Bagian I–II |
| 15 | `07-penarikan-sampel/teorema-limit-pusat.mdx` (7.3) | **ROMBAK TOTAL** | 2 gambar rusak (prefix salah + file hilang), 2 prasyarat menggantung, distribusi normal dipakai tanpa pernah diajarkan, `gratis: true` tak konsisten, tanpa BahasaGampang/CekPaham/KapanDipakai/KamusSimbol, contoh tanpa Ide/Strategi, tanpa tag/Bagian I–II, urutan 3 yatim |
| 16 | `08-selang-kepercayaan/selang-kepercayaan-rataan.mdx` (8.1) | REVISI MINOR | Gabungan outline 8.1–8.3; tautan prasyarat slug telanjang `(teorema-limit-pusat)`; tanpa tag/Bagian I–II |
| 17 | `08-selang-kepercayaan/selang-proporsi-dan-ukuran-sampel.mdx` (8.2) | REVISI MINOR | Gabungan 8.4–8.5; **outline 8.6 (hlm. 71–81) tidak tercakup** 8.1/8.2; tanpa tag/Bagian I–II |
| 18 | `09-uji-hipotesis-satu-sampel/konsep-dan-prosedur-pengujian.mdx` (9.1) | REVISI MINOR | Prasyarat melompat 7.3→9.1 (Bab 8 terlewat); tanpa tag/Bagian I–II |
| 19 | `09-uji-hipotesis-satu-sampel/uji-z-satu-rataan.mdx` (9.2) | REVISI MINOR | Tanpa tag/Bagian I–II saja |
| 20 | `09-uji-hipotesis-satu-sampel/uji-t-satu-rataan.mdx` (9.3) | REVISI MINOR | Tanpa tag/Bagian I–II; tanpa KamusSimbol; solusi penuh UAS 2025 1a terverifikasi |
| 21 | `09-uji-hipotesis-satu-sampel/uji-satu-proporsi.mdx` (9.4) | REVISI MINOR | Tanpa tag/Bagian I–II; tanpa KamusSimbol; jembatan notasi π/p̂ eksplisit — baik |
| 22 | `10-uji-dua-sampel/dua-rataan-ragam-diketahui.mdx` (10.1) | REVISI MINOR | Tanpa tag/Bagian I–II; tanpa KamusSimbol |
| 23 | `10-uji-dua-sampel/dua-rataan-ragam-tidak-diketahui.mdx` (10.2) | REVISI MINOR | Tanpa tag/Bagian I–II; tanpa KamusSimbol |
| 24 | `10-uji-dua-sampel/data-berpasangan.mdx` (10.3) | REVISI MINOR | Sumber mengutip `materi dan pengerjaan soal.pdf hlm. 5` — scan tak terbaca (Fase 1: 0 karakter), sitasi tak terverifikasi; tanpa tag/Bagian I–II |
| 25 | `10-uji-dua-sampel/dua-proporsi-independen.mdx` (10.4) | REVISI MINOR | Tanpa tag/Bagian I–II saja |
| 26 | `10-uji-dua-sampel/uji-kesamaan-ragam.mdx` (10.5) | REVISI MINOR | Tanpa tag/Bagian I–II saja |
| 27 | `11-analisis-ragam/anova-satu-arah.mdx` (11.1) | REVISI MINOR | Gabungan outline 11.1+11.2; tanpa tag/Bagian I–II |
| 28 | `11-analisis-ragam/uji-lanjut-tukey-dan-asumsi.mdx` (11.2) | REVISI MINOR | Tanpa tag/Bagian I–II saja; kesalahan lembar JUNA dikoreksi terbuka |
| 29 | `11-analisis-ragam/anova-dua-arah.mdx` (11.3) | REVISI MINOR | Tanpa tag/Bagian I–II; semua contoh adaptasi berlabel (sumber tanpa contoh berdata mentah — jujur) |
| 30 | `13-regresi-linear-sederhana/model-dan-estimasi-ols.mdx` (13.1) | REVISI MINOR | Tanpa tag/Bagian I–II saja; inkonsistensi satuan m²/kaki² sumber didokumentasikan |
| 31 | `13-regresi-linear-sederhana/variasi-determinasi-dan-diagnostik.mdx` (13.2) | REVISI MINOR | Gabungan outline 13.2+13.3; tanpa tag/Bagian I–II; adaptasi DW berlabel (residual mentah sumber tak ada di ekstrak) |
| 32 | `13-regresi-linear-sederhana/inferensi-slope-dan-korelasi.mdx` (13.3) | REVISI MINOR | Tanpa tag/Bagian I–II saja |

#### 1b. YAML bank soal (10 file)

| # | File | Verdict | Alasan ringkas |
|---|---|---|---|
| 1 | `soal/01-pendahuluan.yaml` (21 soal) | **ROMBAK TOTAL** | 17/21 `uraian` (dilarang docs/05 untuk produksi); 3 subbab 100% uraian; `msp-01-01-002` isian tanpa `toleransi` |
| 2 | `soal/02-penyajian-data.yaml` (29 soal) | REVISI MINOR | 5 uraian di 2.1 perlu konversi; 4 pembahasan cacat KaTeX literal `\n`+`\\begin` (baris 718/780/902/968); sisanya pola baku |
| 3 | `soal/03-ukuran-deskriptif.yaml` (28 soal) | REVISI MINOR | Duplikat persis `msp-03-04-003` = `msp-03-01-003` (data & jawaban sama); sisanya bersih |
| 4 | `soal/04-peluang-dasar.yaml` (15 soal) | **LOLOS** | Tepat di ambang ≥15; semua auto-verifiable; kunci terverifikasi |
| 5 | `soal/07-penarikan-sampel.yaml` (5 soal) | **ROMBAK TOTAL** | 5 soal (<15); 1 uraian; 4 soal tanpa field `hitungan`; `gratis: true` warisan TLP |
| 6 | `soal/08-selang-kepercayaan.yaml` (12 soal) | REVISI MINOR | 12 soal (<15, perlu +3); sisanya bersih |
| 7 | `soal/09-uji-hipotesis-satu-sampel.yaml` (21 soal) | REVISI MINOR | 2 uraian di 9.1 (`msp-09-01-003/004`) perlu konversi; 9.1/9.3/9.4 hanya 5 soal |
| 8 | `soal/10-uji-dua-sampel.yaml` (30 soal) | **LOLOS** | Pola baku 6×5; kunci terverifikasi |
| 9 | `soal/11-analisis-ragam.yaml` (18 soal) | **LOLOS** | Pola baku 6×3; kunci terverifikasi |
| 10 | `soal/13-regresi-linear-sederhana.yaml` (18 soal) | **LOLOS** | Pola baku 6×3; kunci terverifikasi |

---

### 2. Detail per file (8 dimensi)

Catatan dimensi: (1) Akurasi, (2) Sumber & Blueprint, (3) Pedagogis/Prasyarat, (4) Zero-AI-Needed, (5) Teknis MDX/Aset, (6) Bank Soal, (7) Verifikasi Python, (8) Konsistensi antar-bab.

#### Bab 1 — Pendahuluan (4 MDX, rombak Batch 1, pra-blueprint)

**1.1 `peran-dan-jenis-statistika.mdx`** — REVISI MINOR.
(1) Benar; contoh rataan 4/118/122 konsisten skrip. (2) Setia Chapter 1 hlm. 1–20; tidak ada tag posisi bab dan latihan Bagian I/II (blueprint §3 belum berlaku saat ditulis — perlu retrofit). (3) Prasyarat kosong — wajar untuk subbab pertama. (4) Intuisi-dulu, bedah konsep, contoh berstrategi: terpenuhi; tanpa KamusSimbol (dapat diterima untuk bab konseptual tanpa rumus padat, tapi tidak seragam). (5) Frontmatter lengkap; `gratis: true` — masuk akal sebagai pintu masuk; tanpa gambar (tidak ada aset untuk subbab ini). (6) YAML 6 soal, pola campuran pg/isian/uraian/benar-salah (lihat YAML Bab 1). (7) Skrip ada, exit 0, kunci cocok. (8) Istilah deskriptif/inferensial konsisten dengan bab lain.

**1.2 `populasi-sampel-dan-asal-data.mdx`** — REVISI MINOR. (1) Benar (μ vs x̄, N vs n dibedakan tegas). (2) Tanpa tag/Bagian I–II. (3) Prasyarat 1.1 benar. (4) Kuat; tanpa KapanDipakai/KamusSimbol. (5) Bersih. (6) YAML 5 soal semua uraian → lihat verdict YAML. (7) Skrip exit 0. (8) Notasi populasi/sampel menjadi fondasi yang dipakai konsisten di Bab 3/8/9.

**1.3 `jenis-variabel-dan-skala-pengukuran.mdx`** — REVISI MINOR. (1) Benar (nominal/ordinal/interval/rasio, Δ/R terverifikasi). (2) Tanpa tag/Bagian I–II. (4) Tanpa KapanDipakai/KamusSimbol. (6) YAML 5 uraian. (7) Skrip exit 0.

**1.4 `penataan-lembar-excel.mdx`** — REVISI MINOR. (1) Benar (SUM/COUNT 18/3/6 terverifikasi). (2) Penanganan nilai hilang ditandai eksplisit sebagai ekstensi portal, bukan isi slide — praktik kejujuran yang benar. (4) Tanpa KapanDipakai/KamusSimbol. (6) YAML 5 uraian. (7) Skrip exit 0.

#### Bab 2 — Penyajian Data (5 MDX, rombak Batch 2, blueprint-compliant) — semua LOLOS

Kelima file memenuhi 8 dimensi: (1) semua angka cocok skrip + hitung ulang independen (persentase, sudut 144°, kumulatif Pareto 40/65/80/92,5/100, lebar kelas, persen baris/kolom 51,1111%, distorsi luas 14,44). (2) Tag "Pra-UTS" eksplisit di Catatan+Ringkasan; latihan Bagian I (esai konseptual) + Bagian II (studi kasus hitungan) dengan kunci tuntas di bagian Latihan (ex-…-004 s.d. 007); DNA dosen (tabel terbatas, interpretasi bisnis) terpenuhi. (3) Prasyarat berurutan benar. (4) Intuition-first, formula deep-dive, no-steps-skipped, BahasaGampang/CekPaham/KapanDipakai hadir. (5) Gambar ada semua; frontmatter lengkap. (6) YAML 2.2–2.5 pola baku; khusus 2.1 YAML masih uraian (dinilai di file YAML, bukan MDX ini). (7) Skrip exit 0 termasuk kunci Bagian II. (8) Notasi konsisten.
Catatan kejujuran yang patut dipertahankan: 2.3 ogive "lebih dari" dilabeli turunan 100−C; 2.4 persen dihitung dari cacah responden tercetak; 2.5 mengakui plot sumber hlm. 29 melanggar prinsip sumbu nol hlm. 30 dan menggambar ulang dengan benar + perbandingan berdampingan.

#### Bab 3 — Ukuran Deskriptif (4 MDX)

**3.1 `ukuran-pemusatan-dan-letak.mdx`** — REVISI MINOR. (1) Benar (mean/median/modus, rata-rata geometrik, aturan posisi kuartil 1–3; Q1=7,5, P80=21, D5=16 terverifikasi). (2) Menggabung outline 3.1 (hlm. 1–10, 17–20) + 3.2 (hlm. 11–16) — penggabungan sah tapi menyimpang dari struktur outline; tanpa tag/Bagian I–II. (3) `prasyarat: ["data-kategorik"]` menunjuk 2.1, bukan ujung Bab 2 (2.5) — lompatan pedagogis kecil. (4) Baik; hanya 3 contoh. (7) Skrip exit 0.

**3.2 `ukuran-penyebaran-dan-bentuk.mdx`** — REVISI MINOR. (1) Benar (jangkauan/IQR/S²/S/CV/Z/skewness). (2) Tanpa tag/Bagian I–II saja. (7) Skrip exit 0.

**3.3 `statistik-excel-dan-ukuran-populasi.mdx`** — REVISI MINOR. (1) Benar (μ/σ²/σ dengan N vs n−1, aturan empiris + Chebyshev, tabel Descriptive Statistics dibaca baris demi baris; σ=715.541,7528 vs S=800.000 terverifikasi). (2) Sumber hlm. 39–50; tanpa tag/Bagian I–II. (7) Skrip exit 0.

**3.4 `eksplorasi-grafis-dan-pencilan.mdx`** — REVISI MINOR. (1) Benar (lima angka, boxplot, pagar 1,5/3×IQR; IQR contoh dosen 27). (2) Salah cetak sumber hlm. 54 (pagar atas tercetak dari Q1) dikoreksi terbuka ke Q3 — benar dan jujur. (2) Tanpa tag/Bagian I–II. (7) Skrip exit 0.

**Celah struktural Bab 3:** outline 3.6 (hlm. 56–67: kovarians sampel, korelasi, pencar, Excel, etika) **tidak punya MDX**. Kovariansi adalah topik UTS Bagian I (interpretasi Cov) + Bagian II (portofolio) menurut blueprint §2 dan fondasi UAS (regresi Bab 13) — lubang nyata, bukan sekadar beda struktur.

#### Bab 4 — Peluang Dasar (1 MDX)

**4.1 `peluang-dasar-dan-bayes.mdx`** — REVISI MINOR. (1) Benar (peluang klasik, aturan tambah/kali, bersyarat, Bayes; kunci 3/13, 0,1913, 305/439 terverifikasi; typo sumber hlm. 20 P(M atau S)→P(M dan S) diakui). (2) Satu MDX memuat outline 4.1–4.4 (hlm. 1–36); praktikum 4.5 tidak menjadi subbab tersendiri; tanpa tag/Bagian I–II. (3) Prasyarat `ukuran-penyebaran-dan-bentuk` melompati 3.3/3.4 (ditulis sebelum 3.4 ada) — minor. (6) YAML 15 soal untuk 4 subbab outline tergabung — tipis tapi ≥15. (7) Skrip exit 0.

#### Bab 7 — Penarikan Sampel (1 MDX) — file terlemah di portal

**7.3 `teorema-limit-pusat.mdx`** — **ROMBAK TOTAL**. Bukti per dimensi:
(1) Matematika benar (μ_X̄=μ, σ_X̄=σ/√n; nilai tabel A(z) spot-check scipy cocok: A(0,5)=0,1915, A(1,00)=0,3413, A(1,25)=0,3944; kunci skrip 2; 0,3830; 0,1587). Ini satu-satunya dimensi yang lolos.
(2) Sumber hanya `Chapter 7 (1)_merged.pdf hlm. 26–31` + `Chapter07.ppt slide 26–31` tanpa string edisi Pearson (file lain mencantumkan); tanpa tag posisi bab dan tanpa latihan Bagian I/II.
(3) **Fatal:** `prasyarat: ["distribusi-rataan-sampel", "normal-dan-standardisasi"]` — kedua slug tidak ada filenya (7.2 dan 6.1 belum ditulis). Distribusi normal + standardisasi Z dipakai ekstensif tetapi tidak pernah diajarkan di mana pun di portal (Bab 6 kosong total) → pemakaian konsep sebelum didefinisikan dalam skala bab utuh.
(4) Tanpa BahasaGampang/CekPaham/KapanDipakai/KamusSimbol (satu-satunya MDX yang kehilangan CekPaham+BahasaGampang); contoh tanpa langkah Ide/Strategi; gaya lebih ringkas dari Bab 1–4.
(5) **Fatal:** kedua `<Gambar>` memakai prefix `/materi/msp/…` (semua MDX lain `/materi-berbayar/msp/…`) DAN file `bentuk-tlp.png` + `luas-tlp-fase-3.png` tidak ada di `aset-berbayar/msp/` → dua gambar 404 (baris 51 dan 270). Judul heading "Teorema dan rumus" menyimpang dari pola "Rumus" (lint lolos, tapi tak seragam). `gratis: true` — satu-satunya MDX gratis di tengah kursus selain 1.1; tidak konsisten dengan model berbayar.
(6) YAML hanya 5 soal (lihat YAML Bab 7). (7) Skrip exit 0 — angka terkunci, jadi rombak tidak perlu mengubah angka, hanya struktur/aset/prasyarat. (8) Notasi A(z) 0–z konsisten dengan Bab 9 — satu-satunya konsistensi yang baik.
Kesimpulan: file ini tidak bisa diperbaiki tambal-sulam; ia bergantung pada Bab 5/6/7.1/7.2 yang belum ada dan aset yang belum dibuat. Rombak total sesudah fondasi itu ditulis.

#### Bab 8 — Selang Kepercayaan (2 MDX)

**8.1 `selang-kepercayaan-rataan.mdx`** — REVISI MINOR. (1) Benar (SK Z/t, tafsir benar, trade-off lebar; kunci 48,04; 1,9932; 46,698; 15,0868). (2) Menggabung outline 8.1–8.3 (hlm. 38–58); jujur soal data UAS 2025 1c yang tak ditemukan sebagai ekstrak; tanpa tag/Bagian I–II. (5) Tautan prasyarat `[Teorema Limit Pusat](teorema-limit-pusat)` memakai slug telanjang (file lain memakai `./` atau `../bab/`) — risiko tautan relatif rusak. (7) Skrip exit 0.

**8.2 `selang-proporsi-dan-ukuran-sampel.mdx`** — REVISI MINOR. (1) Benar (π populasi vs p sampel Levine konsisten; kunci 0,2551; 0,1651; 220; 2401). (2) Menggabung 8.4–8.5 (hlm. 59–70); kesalahan copy-paste sumber hlm. 63 ("left-handers" di contoh IRA) diakui. **Celah:** outline 8.6 (hlm. 71–81: audit/one-sided/ethics) tidak tercakup 8.1 maupun 8.2. (7) Skrip exit 0.

#### Bab 9 — Uji Hipotesis Satu Sampel (4 MDX)

**9.1 `konsep-dan-prosedur-pengujian.mdx`** — REVISI MINOR. (1) Benar (H0/H1, Galat I/II, 7 langkah, etika data snooping; kerangka UAS 2025 1a db=9, t=1,8331 terverifikasi). (2) Tanpa tag/Bagian I–II; framing FokusUAS ada. (3) Prasyarat hanya `teorema-limit-pusat` — melompat dari 7.3 ke 9.1 melewati Bab 8 (minor; urutan logis tetap terjaga karena SK dibahas di 9.2 sebagai dualitas). (5) Urutan field frontmatter berbeda (ujian sebelum gratis) — kosmetik. Mojibake yang sempat terdeteksi di ringkasan sesi ternyata artefak baca: file UTF-8 valid, baris 10 terbaca `hlm. 1–14, 50–51` bersih.

**9.2 `uji-z-satu-rataan.mdx`** — REVISI MINOR. (1) Benar (nilai kritis, p-value via konversi A(z)↔Φ(z) eksplisit, dualitas SK; kunci −2/0,0456/2,6832/2,9968 dst. terverifikasi). (2) Campuran sumber Levine+UNPAD dengan catatan eksplisit; tanpa tag/Bagian I–II.

**9.3 `uji-t-satu-rataan.mdx`** — REVISI MINOR. (1) Benar; memuat solusi penuh UAS 2025 Soal 1a dengan data BMI mentah dari xlsx (t=3,7225) — celah Fase 1 soal data xlsx tertutup untuk 1a. (4) Tanpa KamusSimbol. (2) Tanpa tag/Bagian I–II.

**9.4 `uji-satu-proporsi.mdx`** — REVISI MINOR. (1) Benar (kunci −1,6485; 1,0260; 2,4689). (2) Catatan jembatan notasi Levine π/p vs UNPAD p0/p̂ eksplisit, portal memakai π0+p̂ — teladan konsistensi. *[Revisi 2026-12-05: pemilik mengunci notasi proporsi ke **π** (dosen/Levine), bukan p/p0 gaya UNPAD — penyelarasan π0+p̂ lama ke notasi terkunci dilakukan pada batch retrofit (B-13); jembatan baca slide UNPAD tetap dipertahankan.]* Jujur: cacah kasus UAS 2025 Soal 3 tidak tercetak di arsip, memakai X=76 ilustratif berlabel. (4) Tanpa KamusSimbol. (2) Tanpa tag/Bagian I–II.

#### Bab 10 — Uji Dua Sampel (5 MDX)

**10.1 `dua-rataan-ragam-diketahui.mdx`** — REVISI MINOR. (1) Benar (Var jumlah dijelaskan; typo sumber Pendugaan slide 18 σ1²/n1+σ1²/n1 diakui). (4) Tanpa KamusSimbol. (2) Tanpa tag/Bagian I–II.

**10.2 `dua-rataan-ragam-tidak-diketahui.mdx`** — REVISI MINOR. (1) Benar (pooled vs Welch, db benar; solusi penuh UAS 2025 1d t=1,7041 vs kritis 1,7341 + peringatan jebakan tabel Z). (4) Tanpa KamusSimbol.

**10.3 `data-berpasangan.mdx`** — REVISI MINOR. (1) Benar (uji t berpasangan; solusi penuh UAS 2025 1b–1c termasuk non-kontradiksi SK satu vs dua sisi). (2) **Sitasi tak terverifikasi:** frontmatter mengutip `materi dan pengerjaan soal.pdf hlm. 5` yang menurut Fase 1 adalah scan gambar tanpa teks (0 karakter) → klaim sumber tidak dapat diperiksa; isi sendiri terverifikasi terhadap sumber lain. (2) Tanpa tag/Bagian I–II.

**10.4 `dua-proporsi-independen.mdx`** — REVISI MINOR. (1) Benar (SE pooled vs unpooled dibedakan tegas — titik rawan ujian). Aset `sk-dua-proporsi-tikus-ujian.png` terkonfirmasi ada (redaksi `<redacted>` di output tool sebelumnya adalah artefak, bukan file hilang).

**10.5 `uji-kesamaan-ragam.mdx`** — REVISI MINOR. (1) Benar (uji F dua ragam, FL resiprokal dengan db tertukar benar, jembatan dua konvensi).

#### Bab 11 — Analisis Ragam (3 MDX)

**11.1 `anova-satu-arah.mdx`** — REVISI MINOR. (1) Benar (partisi SS, F ekor kanan saja, inflasi uji berganda 1−0,95³≈0,1426; F club=25,2755 cocok skrip/Excel sumber). (2) Menggabung outline 11.1+11.2 (hlm. 1–28); tanpa tag/Bagian I–II.

**11.2 `uji-lanjut-tukey-dan-asumsi.mdx`** — REVISI MINOR. (1) Benar (Tukey–Kramer CR club 16,2980 scipy vs 16,285 tabel — keduanya dilaporkan; Levene median F=0,0924). (2) Kesalahan lembar JUNA diakui (label db "112" maksudnya 12; F(0,01;2;12) tertulis 8,93 vs eksak 6,9266; kesimpulan JUNA terlalu kuat → portal memakai gagal-menolak).

**11.3 `anova-dua-arah.mdx`** — REVISI MINOR. (1) Benar (partisi 4 bagian, 3 F satu penyebut MSE, urutan baca interaksi-dulu; kunci 16/24/0,1667/96). (2) Sumber hlm. 35–48 tidak memuat contoh berdata mentah → semua contoh adaptasi berlabel jujur; tanpa tag/Bagian I–II.

#### Bab 13 — Regresi Linear Sederhana (3 MDX)

**13.1 `model-dan-estimasi-ols.mdx`** — REVISI MINOR. (1) Benar (b1=Sxy/Sxx, b0=ȳ−b1x̄; rumah ŷ=98,2483+0,10977x, ŷ(2000)=317,7838 — hitung ulang dari data mentah cocok persis). (2) Inkonsistensi satuan sumber (slide 14 "meter persegi" vs tabel slide 15 "Square Feet") didokumentasikan dan diputuskan kaki persegi dengan bukti — teladan. *[Revisi 2026-12-05: pemilik mengunci satuan **square feet**; materi Bab 13 wajib memuat catatan singkat salah ketik slide-14 — lihat BAGIAN 3 baris 13.1.]* (2) Tanpa tag/Bagian I–II.

**13.2 `variasi-determinasi-dan-diagnostik.mdx`** — REVISI MINOR. (1) Benar (SST=SSR+SSE, r²=0,5808, Se=41,3303, LINE, DW; kesalahan notasi slide 28 "r²=−1" dikoreksi terbuka). (2) Menggabung outline 13.2+13.3 (slide 24–47); contoh DW sumber hanya terverifikasi rasionya (3296,18/3279,98=1,0049) karena residual mentah tak ada di ekstrak — adaptasi 12 bulan berlabel. (2) Tanpa tag/Bagian I–II.

**13.3 `inferensi-slope-dan-korelasi.mdx`** — REVISI MINOR. (1) Benar (Sb1=Se/√Sxx, t slope=3,3294, F=11,0848=t², SK slope, uji korelasi setara; semua nilai kritis cocok scipy). (2) Tanpa tag/Bagian I–II.

#### YAML — detail per file

**`01-pendahuluan.yaml`** — ROMBAK TOTAL. (6) 21 soal: 1.1 campuran (2 pg, 1 isian, 2 uraian, 1 benar-salah); 1.2/1.3/1.4 masing-masing 5 soal **100% uraian** (dengan `pilihan: []`, `toleransi: null`, `hasil` multi-nilai string "15, 14" dsb.) — melanggar docs/05 (uraian dilarang untuk produksi baru; soal produksi wajib auto-verifiable). `msp-01-01-002` isian tanpa field `toleransi`. (1) Semua kunci hitungan benar (rataan-rataan sederhana terverifikasi). (4) Pembahasan lengkap. Perlu konversi 17 uraian → pg/isian/benar-salah.

**`02-penyajian-data.yaml`** — REVISI MINOR. (6) 29 soal: 2.1 = 5 uraian (warisan pra-rombak; MDX-nya sudah dirombak tapi YAML-nya tidak) perlu konversi; 2.2–2.5 pola baku 6 soal (pg t1, benar-salah t1, isian t2, pg t2, isian t3, benar-salah t3) dengan `sumber` dosen + `ujian: pra-uts`. (5) **Cacat render:** 4 pembahasan memuat literal `\n` dan `\\begin{aligned}` di dalam block scalar (baris 718 `msp-02-04-003`, 780 `msp-02-04-005`, 902 `msp-02-05-003`, 968 `msp-02-05-005`) → KaTeX aligned akan rusak/tampil mentah. (1) Kunci terverifikasi (45%, 55%, 88%, 51,1111%, 6, 14,44). Pengecoh berkualitas (terikat jebakan konsep).

**`03-ukuran-deskriptif.yaml`** — REVISI MINOR. (6) 28 soal (8/8/6/6), semua auto-verifiable, toleransi lengkap. **Duplikat:** `msp-03-04-003` identik dengan `msp-03-01-003` (data terurut sama, Q1=7,5) — soal yang sama muncul di dua subbab. (1) Kunci terverifikasi (Q1, P80, D5, geometrik 0,0392, σ=2,8284, Chebyshev 93,75, pagar 95/−70).

**`04-peluang-dasar.yaml`** — LOLOS. (6) 15 soal tepat ambang; tingkat 5/7/3; isian dominan (11) tapi sah; kunci Bayes 0,1667 & 0,5333 terverifikasi.

**`07-penarikan-sampel.yaml`** — ROMBAK TOTAL. (6) Hanya 5 soal untuk satu bab (<15, ditandai `validate:soal`); `msp-07-03-003` uraian; `msp-07-03-002/003/004/005` tanpa field `hitungan` (skema tak konsisten — satu-satunya file dengan cacat ini); `gratis: true` pada 001–003. (1) Kunci benar (1,5; 0,0228; 24; 0,2029). Perlu ditulis ulang bersama rombak MDX 7.3 + subbab 7.1/7.2/7.4.

**`08-selang-kepercayaan.yaml`** — REVISI MINOR. (6) 12 soal (<15, ditandai validator) — perlu +3 soal; pola baku bersih; kunci terverifikasi (76,08; 32,13; 5,14; 0,4607; 62; 601).

**`09-uji-hipotesis-satu-sampel.yaml`** — REVISI MINOR. (6) 21 soal; 2 uraian di 9.1 (`msp-09-01-003` tingkat kepercayaan/daya uji, `msp-09-01-004` perumusan UAS 1b) perlu konversi; 9.1/9.3/9.4 hanya 5 soal (di atas minimum 5/subbab, di bawah pola 6). (1) Kunci terverifikasi (Z=−2,5; p=0,0718; α=0,0668; t=0,8944/−2,3333/3,00; Z=2,50/−2,00; p=0,0990).

**`10-uji-dua-sampel.yaml`** — LOLOS. 30 soal pola baku; kunci terverifikasi (SE=2,00; Z=2,25/2,50; Sp²=28; t=3,35; Welch df=17,64; t=−2,40; SK 6,34; Z=2,45/2,00; SK 0,0174; F=2,25/4,00; FL=0,4154).

**`11-analisis-ragam.yaml`** — LOLOS. 18 soal pola baku; kunci terverifikasi (F=6,75/3,00/11,00; CR=7,54/16,29; Levene=0,80; FA=4,50; FAB=6,00; FA=4,00).

**`13-regresi-linear-sederhana.yaml`** — LOLOS. 18 soal pola baku; kunci terverifikasi (b1=2,26; ŷ=15,47; r²=0,80; Se=2,83; DW=0,21; t=6,25; F=6,67; SK 0,64).

Catatan lintas-YAML: (a) semua `isian` memiliki `jawaban` == `hasil` (cek programatik, 0 mismatch) kecuali cacat toleransi di atas; (b) semua `pg` berpilihan 4 dengan pengecoh masuk akal terikat jebakan; (c) pembahasan umumnya lengkap (Diketahui/Ditanya/Langkah/Jawaban akhir + Cek); (d) distribusi tingkat per subbab memenuhi ≥1 t1, ≥2 t2, ≥1 t3 di semua subbab; (e) tidak ditemukan frasa terlarang ("tanyakan ke AI", "cari sendiri", TODO) di MDX maupun YAML.

---

### 3. Rekap bank soal per bab

| Bab | File YAML | Jumlah soal | Tingkat 1/2/3 | Tipe (pg/bs/isian/uraian) | Status ≥15 |
|---|---|---|---|---|---|
| 1 | `01-pendahuluan.yaml` | 21 | 4 / 12 / 5 | 2 / 1 / 1 / **17** | ✅ jumlah, ❌ tipe |
| 2 | `02-penyajian-data.yaml` | 29 | 9 / 11 / 9 | 8 / 8 / 8 / **5** (semua di 2.1) | ✅ |
| 3 | `03-ukuran-deskriptif.yaml` | 28 | 8 / 12 / 8 | 8 / 6 / 14 / 0 | ✅ |
| 4 | `04-peluang-dasar.yaml` | 15 | 5 / 7 / 3 | 2 / 2 / 11 / 0 | ✅ (tepat ambang) |
| 5 | — (tidak ada file) | 0 | — | — | ❌ bab kosong |
| 6 | — (tidak ada file) | 0 | — | — | ❌ bab kosong |
| 7 | `07-penarikan-sampel.yaml` | 5 | 1 / 2 / 2 | 2 / 0 / 2 / **1** | ❌ <15 |
| 8 | `08-selang-kepercayaan.yaml` | 12 | 4 / 4 / 4 | 4 / 4 / 4 / 0 | ❌ <15 |
| 9 | `09-uji-hipotesis-satu-sampel.yaml` | 21 | 6 / 10 / 5 | 8 / 3 / 8 / **2** | ✅ |
| 10 | `10-uji-dua-sampel.yaml` | 30 | 10 / 10 / 10 | 10 / 10 / 10 / 0 | ✅ |
| 11 | `11-analisis-ragam.yaml` | 18 | 6 / 6 / 6 | 6 / 6 / 6 / 0 | ✅ |
| 12 | — (tidak terdaftar) | 0 | — | — | ❌ celah silabus |
| 13 | `13-regresi-linear-sederhana.yaml` | 18 | 6 / 6 / 6 | 6 / 6 / 6 / 0 | ✅ |
| **Total** | 10 file | **197** | 59 / 77 / 61 | 56 / 45 / 71 / **25 uraian** | |

Per subbab (n; tingkat): 1.1: 6 (1/3/2) · 1.2: 5 (1/3/1) · 1.3: 5 (1/3/1) · 1.4: 5 (1/3/1) · 2.1: 5 (1/3/1) · 2.2–2.5: 6 (2/2/2) · 3.1: 8 (2/4/2) · 3.2: 8 (2/4/2) · 3.3: 6 (2/2/2) · 3.4: 6 (2/2/2) · 4.1: 15 (5/7/3) · 7.3: 5 (1/2/2) · 8.1: 6 (2/2/2) · 8.2: 6 (2/2/2) · 9.1: 5 (1/3/1) · 9.2: 6 (2/3/1) · 9.3: 5 (1/2/2) · 9.4: 5 (2/2/1) · 10.1–10.5: 6 (2/2/2) · 11.1–11.3: 6 (2/2/2) · 13.1–13.3: 6 (2/2/2).
Semua subbab memenuhi ≥5 soal dan ≥1 t1 / ≥2 t2 / ≥1 t3. `npm run validate:soal` hanya menandai Bab 7 dan Bab 8 (<15) untuk MSP — konsisten dengan tabel ini. `npm run lint:materi`: 58 materi lolos (semua matkul), exit 0.

---

### 4. Status verifikasi Python per subbab

Semua 32 skrip `scripts/verify/msp/*.py` ada, dijalankan ulang: **32/32 exit 0**. Cek silang programatik: 118 contoh MDX ber-`hasil`, semua token kunci ditemukan di output skrip terkait (**0 mismatch**). Hitung ulang independen (script terpisah `/tmp/audit-msp/recalc.py`, scipy): **119/119 cocok** dengan klaim MDX/YAML, termasuk 24 nilai kritis tabel (t, F, studentized range QU=3,77) dan jangkar data rumah Bab 13 dari data mentah.

| Subbab | Skrip | Exit | Kunci vs MDX | Kunci vs YAML | Hitung ulang independen |
|---|---|---|---|---|---|
| 1.1–1.4 | 4 skrip | 0 | cocok | cocok | cocok (rataan) |
| 2.1–2.5 | 5 skrip | 0 | cocok (termasuk kunci Bagian II ex-006/007) | cocok | cocok |
| 3.1–3.4 | 4 skrip | 0 | cocok | cocok | cocok (kuartil/persentil/geometrik/pagar) |
| 4.1 | 1 skrip | 0 | cocok | cocok | cocok (Bayes) |
| 7.3 | 1 skrip | 0 | cocok | cocok | cocok (Φ, A(z), n minimum) |
| 8.1–8.2 | 2 skrip | 0 | cocok | cocok | cocok (SK, n=62/601) |
| 9.1–9.4 | 4 skrip | 0 | cocok | cocok | cocok (Z/t/p-value) |
| 10.1–10.5 | 5 skrip | 0 | cocok | cocok | cocok (pooled/Welch/F/FL) |
| 11.1–11.3 | 3 skrip | 0 | cocok | cocok | cocok (F ANOVA, CR Tukey, Levene) |
| 13.1–13.3 | 3 skrip | 0 | cocok | cocok | cocok (OLS dari data mentah, r², Se, t, F, DW) |

Tidak ada subbab tanpa skrip; tidak ada angka MDX/YAML yang tidak terkunci skrip. Dimensi 7 lolos penuh di seluruh portal MSP.

---

### 5. Audit aset

- Total aset: **55 file** di `content/statistika/aset-berbayar/msp/`, **0 berukuran 0 byte**, **55/55 terreferensikan** oleh MDX, **0 yatim**.
- **2 referensi hilang/rusak**, keduanya di `teorema-limit-pusat.mdx`:
  - baris 51: `src="/materi/msp/bentuk-tlp.png"` — file tidak ada + prefix salah (seharusnya `/materi-berbayar/msp/…`).
  - baris 270: `src="/materi/msp/luas-tlp-fase-3.png"` — idem.
- Semua MDX lain memakai prefix `/materi-berbayar/msp/<file>.png` dengan alt/caption/width/height lengkap.
- Bab 1 (4 MDX) tidak memakai gambar sama sekali — bukan cacat teknis, tapi inkonsistensi kekayaan visual vs bab lain.

---

### 6. Sepuluh temuan paling fatal

1. **Bab 5 dan Bab 6 kosong total** (0 MDX, 0 YAML, folder tidak ada) padahal terdaftar di `curriculum.ts` dan memuat inti UTS menurut blueprint §2: Binomial, Poisson, Hipergeometrik (+FKT), Normal & Z-Score & Invers Normal, QQ-Plot, Seragam Kontinu, Eksponensial — 9 subbab outline (5.1–5.5, 6.1–6.4) tanpa satu pun halaman. Seluruh fondasi distribusi peluang yang diuji di UTS dan menjadi prasyarat Bab 7–13 tidak ada di portal. (Sumber dosennya pun lemah: arsip sekunder hanya judul slide — Fase 1.) *[Revisi 2026-12-05: kelemahan sumber tertutup — deck asli Bab 5 & 6 ditambahkan pemilik dan terbaca penuh (BAGIAN 1 §1G); kekosongan konten portal tetap berlaku sampai batch B-6…B-8 dijalankan.]*
2. **`teorema-limit-pusat.mdx` (7.3) rusak teknis + pedagogis**: 2 gambar 404 (prefix `/materi/` + file hilang, baris 51/270), 2 prasyarat menggantung (`distribusi-rataan-sampel`, `normal-dan-standardisasi`), distribusi normal dipakai tanpa pernah diajarkan, `gratis: true` menyendiri, tanpa komponen Zero-AI inti. → ROMBAK TOTAL.
3. **Outline 3.6 hilang**: kovariansi sampel, korelasi, diagram pencar, Excel, etika (Chapter 3 hlm. 56–67) tidak punya MDX, padahal Kovariansi & Portofolio keluar di UTS Bagian I+II dan blueprint menandainya Fondasi UAS untuk regresi Bab 13.
4. **Bab 7 hanya 1 dari 4 subbab** (7.3 yatim di urutan 3; 7.1 distribusi sampling, 7.2 distribusi rataan sampel, 7.4 belum ada) → fondasi CLT/sampling untuk Bab 8–9 bolong; YAML Bab 7 hanya 5 soal.
5. **Bank soal Bab 1: 17/21 uraian** (`01-pendahuluan.yaml`; 1.2/1.3/1.4 100% uraian) — melanggar docs/05 (soal produksi wajib auto-verifiable), tidak dapat dinilai mesin. Ditambah 5 uraian di 2.1, 1 di Bab 7, 2 di 9.1 → total 25 uraian MSP.
6. **Bab 8 di bawah ambang soal** (12 < 15) dan **outline 8.6 (hlm. 71–81) tidak tercakup** oleh 8.1/8.2 — celah isi tersembunyi di balik penggabungan subbab.
7. **Retrofit blueprint belum terjadi di 27/32 MDX**: tag posisi bab eksplisit + latihan Bagian I/II gaya dosen hanya ada di Bab 2 (5 file). Seluruh Bab 1, 3, 4, 7–11, 13 belum memenuhi standar wajib blueprint §3 untuk batch berikutnya.
8. **Sitasi tak terverifikasi di `data-berpasangan.mdx`**: mengutip `materi dan pengerjaan soal.pdf hlm. 5` yang tak terbaca (scan gambar, 0 karakter per Fase 1) — melanggar prinsip anti-halusinasi proyek walau isi halamannya sendiri benar.
9. **4 pembahasan YAML cacat KaTeX**: literal `\n` + `\\begin{aligned}` di `02-penyajian-data.yaml` baris 718/780/902/968 (`msp-02-04-003`, `msp-02-04-005`, `msp-02-05-003`, `msp-02-05-005`) → rumus tampil rusak di halaman soal.
10. **Gap register sumber**: Chi-Square (fokus UAS blueprint) tanpa sumber dosen dan tanpa konten; Bab 12 tidak ada di silabus/kurikulum (coverage baris 990: PERLU_CEK); `coverage.md` basi (seksi Chapter 3 baris 76+ masih BELUM padahal MDX Bab 3 terbit; total klaim 561 SELESAI/194 BELUM/100 PERLU_CEK tidak dapat dipercaya tanpa cek ulang).

Kandidat 5 teratas untuk laporan eksekutif: #1, #2, #3, #4, #5.

---

### 7. Audit `curriculum.ts` (MSP)

Struktur: `CHAPTERS.msp` mendaftarkan **12 bab** (01–11 dan 13) dengan `slug`, `number`, `title`, `ujian` (`pra-uts`/`uas`), dan `uasTopics` untuk bab UAS. Slug bab cocok persis dengan nama folder `content/statistika/msp/materi/` (10 folder ada). Slug subbab tidak didaftarkan di config — berasal dari file MDX (Fumadocs) — jadi tidak ada slug subbab menggantung di config; yang menggantung adalah 2 slug **prasyarat** di frontmatter TLP (lihat §2).

Temuan:
1. **Bab terdaftar tanpa file:** `05-sebaran-diskret` dan `06-sebaran-kontinu` terdaftar sebagai bab pra-UTS tetapi foldernya tidak ada → bab kosong di UI/navigasi.
2. **Bab 12 tidak terdaftar** — konsisten dengan outline ("celah silabus") dan coverage PERLU_CEK; perlu keputusan pemilik (memang tidak diajarkan, atau hilang dari silabus).
3. **Urutan subbab (frontmatter) vs outline:** Bab 1 (1–4 ✓), Bab 2 (1–5 ✓), Bab 9 (1–4 ✓), Bab 10 (1–5 ✓) persis outline. Penyimpangan penggabungan: Bab 3 outline 6 subbab → 4 MDX (3.1+3.2 gabung, **3.6 hilang**); Bab 4 outline 5 → 1 MDX (4.1–4.4 gabung, 4.5 praktikum bukan MDX); Bab 7 outline 4 → 1 MDX urutan 3; Bab 8 outline 6 → 2 MDX (8.1–8.3, 8.4–8.5; **8.6 hilang**); Bab 11 outline 4 → 3 MDX (11.1+11.2 gabung); Bab 13 outline 4 → 3 MDX (13.2+13.3 gabung). Tidak ada urutan ganda/terbalik di dalam bab yang terisi.
4. **Tag ujian tidak cukup ekspresif:** tipe `ujian` hanya `pra-uts | uas`; blueprint menuntut 3 tag (Pra-UTS / Fondasi UAS / Fokus Utama UAS). Konsekuensinya Bab 7 (CLT/sampling = Fondasi UAS menurut blueprint) tercatat `pra-uts` di config dan frontmatter — label Fondasi UAS tidak dapat dinyatakan tanpa perubahan skema. *[Revisi 2026-12-05: pemilik **menyetujui** perluasan `ExamScope` dengan `'fondasi-uas'` (terutama Bab 7) — perubahan C-4 BAGIAN 4 berstatus disetujui, dikerjakan pada B-1.]*
5. **`uasTopics` tidak seragam:** Bab 8–11 mencantumkan nomor soal UAS 2025 (1c; 1a & 3; 1b & 1d; 2a–2b), Bab 13 tidak mencantumkan nomor soal — inkonsistensi kecil pada metadata tampilan.
6. **Judul bab vs isi:** Bab 10 berjudul "Pendugaan & Uji Dua Sampel" tetapi kelima MDX-nya adalah uji dua sampel (pendugaan selisih hanya muncul sebagai bagian uji) — judul sedikit lebih luas dari isi. Bab 7 berjudul "Penarikan Sampel & TLP" padahal isinya hanya TLP.
7. Tidak ada file MDX MSP yang berada di luar folder bab terdaftar; tidak ada bab terdaftar yang foldernya salah nama.

---

### Catatan penutup Fase 2

- Akurasi (dimensi 1) dan verifikasi Python (dimensi 7) adalah kekuatan portal: 0 kesalahan angka dari 119 hitung ulang independen + 118 cek silang kunci. Notasi populasi vs sampel (μ/x̄, σ²/s², N/n) benar di semua file; derajat bebas, arah uji, dan asumsi benar; dua keluarga notasi Levine (π/p) vs UNPAD (p0/p̂) dijembatani eksplisit di 9.4 dan konsisten di Bab 8–10 (dimensi 8 lolos dengan catatan jembatan itu). *[Revisi 2026-12-05: pemilik mengunci notasi proporsi ke **π** (dosen/Levine), bukan p/p0 — lihat BAGIAN 4 (keputusan notasi) & Risk R-6.]*
- Kelemahan terkonsentrasi pada cakupan (dimensi 2/3: Bab 5/6/7/3.6/8.6/Chi-Square), satu file teknis rusak (dimensi 5: TLP), bank soal lama (dimensi 6: uraian + <15), dan retrofit blueprint (dimensi 2/4).
- `coverage.md` tidak dapat dipakai sebagai bukti cakupan tanpa verifikasi ulang (seksi Chapter 3 basi; pemetaan memakai nomor outline, bukan urutan MDX).
- Audit ini READ-ONLY: tidak ada file repo yang diubah/ditambah/dihapus; tidak ada commit/bundle/push; `AUTOPILOT_QUEUE.md` tidak dibaca.

---

## BAGIAN 3 — Arsitektur Ulang Kurikulum MSP 0%–100% (Zero-Based Design)
### 3.1 Peta Prasyarat (Dependency Map)

Alur dibaca atas → bawah; panah `→` berarti "menjadi prasyarat langsung bagi". Aturan keras desain: tidak ada simbol/konsep yang dipakai di subbab mana pun sebelum didefinisikan di subbab sebelumnya. Dua pelanggaran lama yang diselesaikan di sini: (a) **7.3 yatim** (prasyarat `distribusi-rataan-sampel` & `normal-dan-standardisasi` menggantung) → kedua subbab itu dibuat (7.2 & 6.1) sebelum 7.3 dirombak; (b) **normal/Z dipakai sejak Bab 3–4** (z-score SAT di 3.3/3.4, aturan empiris) sebelum diajarkan di Bab 6 → Bab 3 hanya memakai z-score deskriptif sebagai *alat baca posisi relatif* (sudah ada di sumber hlm. 21–38, bukan peluang normal), dan pembacaan Tabel Z/peluang normal pertama kali diajarkan tuntas di 6.1; Bab 3.4 menunjuk 6.1 sebagai kelanjutan, bukan mengasumsikannya.

```
BAB 1 Pengantar (tidak ada prasyarat)
  1.1 Peran & jenis statistika
  1.2 Populasi, sampel & asal data            ← 1.1
  1.3 Jenis variabel & skala pengukuran        ← 1.2
  1.4 Penataan lembar Excel                    ← 1.3
        │
BAB 2 Penyajian data                           ← Bab 1
  2.1 Data kategorik                           ← 1.3
  2.2 Data numerik & distribusi frekuensi      ← 2.1
  2.3 Histogram, poligon & ogive               ← 2.2
  2.4 Penyajian dua variabel                   ← 2.3
  2.5 Deret waktu & mutu grafik                ← 2.4
        │
BAB 3 Ukuran deskriptif numerik                ← Bab 2
  3.1 Ukuran pemusatan                         ← 2.2
  3.2 Ukuran letak                             ← 3.1
  3.3 Ukuran penyebaran & bentuk               ← 3.1, 3.2
  3.4 Statistik Excel & ukuran populasi        ← 3.3
  3.5 Eksplorasi grafis & pencilan             ← 3.2, 3.3, 2.3
  3.6 Hubungan dua variabel & etika            ← 3.3, 2.4   [kovarians sampel, korelasi — FONDASI]
        │
BAB 4 Peluang dasar                            ← Bab 1 (1.2), Bab 2 (2.4 tabel kontingensi)
  4.1 Ruang sampel & pendekatan peluang        ← 1.2, 2.4
  4.2 Peluang gabungan, marjinal & penjumlahan ← 4.1
  4.3 Peluang bersyarat & independensi         ← 4.2
  4.4 Teorema Bayes                            ← 4.3
  4.5 Praktikum peluang dasar                  ← 4.4, 1.4
        │
BAB 5 Sebaran peluang diskret                  ← Bab 4
  5.1 Variabel acak diskret, E & Var           ← 4.1
  5.2 Kovarians, korelasi & kombinasi linear   ← 5.1, 3.6   [portofolio — FONDASI]
  5.3 Kombinasi & binomial                     ← 5.1
  5.4 Poisson                                  ← 5.1, 5.3
  5.5 Hipergeometrik & perbandingan sebaran    ← 5.3, 5.4
        │
BAB 6 Sebaran peluang kontinu                  ← 5.1 (konsep variabel acak)
  6.1 Normal & standardisasi                   ← 5.1, 3.3 (z-score deskriptif)  [Tabel Z — FONDASI]
  6.2 Pemeriksaan normalitas (QQ-Plot)         ← 6.1, 3.5
  6.3 Sebaran seragam kontinu                  ← 5.1
  6.4 Sebaran eksponensial                     ← 5.4 (proses Poisson), 5.1
        │
BAB 7 Penarikan sampel & distribusi sampling   ← 1.2 (populasi/sampel), Bab 5–6
  7.1 Metode sampling & kesalahan survei       ← 1.2
  7.2 Distribusi rataan sampel                 ← 7.1, 5.1, 5.2
  7.3 Teorema limit pusat                      ← 7.2, 6.1
  7.4 Distribusi proporsi sampel               ← 7.3, 5.3
        │
BAB 8 Selang kepercayaan                      ← Bab 7
  8.1 Penduga titik & konsep selang            ← 7.3
  8.2 Rataan σ diketahui (Z)                   ← 8.1, 6.1
  8.3 Rataan σ tidak diketahui (t)             ← 8.2
  8.4 Proporsi satu populasi                   ← 7.4, 8.1
  8.5 Penentuan ukuran sampel                  ← 8.2, 8.4
  8.6 Aplikasi audit, selang satu sisi & etika ← 8.2–8.5
        │
BAB 9 Uji hipotesis satu sampel                ← Bab 8
  9.1 Konsep & prosedur pengujian              ← 8.1, 7.3
  9.2 Uji Z satu rataan                        ← 9.1, 8.2
  9.3 Uji t satu rataan                        ← 9.1, 8.3
  9.4 Uji satu proporsi                        ← 9.1, 8.4
        │
BAB 10 Uji dua sampel                          ← Bab 9
  10.1 Dua rataan ragam diketahui              ← 9.2
  10.2 Dua rataan ragam tidak diketahui        ← 9.3
  10.3 Data berpasangan                        ← 9.3
  10.4 Dua proporsi independen                 ← 9.4, 7.4
  10.5 Uji kesamaan ragam (F)                  ← 10.2
  10.6 Uji kebaikan-suai chi-square            ← 9.1, 9.4
  10.7 Uji independensi & homogenitas chi-square ← 10.4, 10.6, 2.4
        │
BAB 11 Analisis ragam                          ← Bab 10
  11.1 Desain & hipotesis ANOVA satu arah      ← 10.2
  11.2 Dekomposisi JK & uji F                  ← 11.1
  11.3 Perbandingan lanjut & asumsi            ← 11.2
  11.4 ANOVA dua arah                          ← 11.2
        │
BAB 13 Regresi linear sederhana                ← 3.6, 5.2, Bab 9–10
  13.1 Model & estimasi OLS                    ← 3.6, 2.4
  13.2 Variasi & ukuran kecocokan              ← 13.1
  13.3 Diagnostik regresi                      ← 13.2, 6.2 (normalitas residual)
  13.4 Inferensi slope & korelasi              ← 13.2, 9.3, 10.2
```

Catatan penyelesaian pelanggaran lama:
- **7.3 yatim → tuntas:** prasyarat frontmatter `teorema-limit-pusat` diganti menjadi `["distribusi-rataan-sampel", "normal-dan-standardisasi"]` yang kini benar-benar ada (7.2 & 6.1 ditulis sebelum rombak 7.3 di Batch Plan §6). Urutan 7.1→7.2→7.3→7.4 juga menghapus status "urutan 3 yatim".
- **Normal sebelum diajarkan → tuntas:** pemakaian normal di 7.3/8.2/9.2 kini sah karena 6.1 mendahuluinya. Pemakaian z-score di 3.3/3.4 dibatasi sebagai ukuran posisi deskriptif (sesuai sumber hlm. 21–50) tanpa peluang Tabel Z; Tabel Z & invers normal diajarkan pertama kali di 6.1 dan direview singkat di 7.3/8.2/9.2 (blueprint §2.3).
- **Kovariansi dua tempat (3.6 & 5.2) disengaja:** 3.6 = kovarians *sampel* deskriptif dari data (Chapter 3 hlm. 56–67, sumber KUAT); 5.2 = kovarians *variabel acak* & portofolio (Chapter 5.pdf hlm. 12–21, sumber KUAT *[revisi 2026-12-05; sebelumnya LEMAH]*; blueprint UTS Bagian II.1). Keduanya dihubungkan eksplisit agar tidak bertabrakan notasi; 13.1 bersandar pada keduanya. Koefisien korelasi ρXY tidak tampil di deck Bab 5 — pada 5.2 ia diturunkan dari kovarians (ρ = σXY/(σX·σY)) dan dilabeli turunan.
- **Prasyarat melompat lama diperbaiki:** 3.1 (lama menunjuk 2.1) → menunjuk ujung Bab 2; 4.1 (lama melompat 3.3/3.4) → menunjuk 1.2+2.4; 9.1 (lama melompat 7.3→9.1) → menunjuk 8.1+7.3 (Bab 8 tidak lagi terlewat).
- **Penempatan Chi-Square di Bab 10 (keputusan pemilik 2026-12-05):** Bab 12 tidak ada, tetapi topik Chi-Square dianggap ada. Bab 10 dipilih sebagai bab induk karena (a) blueprint §2.2 mengelompokkan "Uji Chi-Square dan proporsi" tepat sesudah "Uji hipotesis 1 dan 2 populasi" — chi-square adalah perluasan keluarga uji proporsi (9.4 satu proporsi → 10.4 dua proporsi → 10.7 tabel k×m); (b) uji independensi & homogenitas pada dasarnya uji dua sampel (membandingkan distribusi antar ≥2 populasi/kelompok) sehingga rumahnya Bab 10, bukan Bab 9; (c) satu statistik/distribusi χ² tidak dipecah ke dua bab — uji kebaikan-suai (satu sampel) ditempatkan lebih dulu sebagai pintu masuk statistik χ² sebelum pemakaian dua sampelnya, sejalan judul Bab 10 yang sudah memuat pendugaan + uji. Prasyarat: 9.1 (prosedur 7 langkah), 2.4 (tabel kontingensi), 10.4 (dua proporsi = kasus khusus 2×2).

### 3.2 Tabel Kurikulum Final 0%–100%

Tag per blueprint §3: **Pra-UTS** = sudah keluar di UTS; **Fondasi Wajib UAS** = konsep UTS yang menjadi prasyarat langsung UAS (blueprint §2.3: Z-score/Tabel Z, kovariansi, variabel acak/sampel) — ditandai pada bab/subbab terkait; **Fokus Utama UAS** = materi pasca-UTS (blueprint §2.2). Status Aksi selaras verdict Fase 2 (LOLOS → PERTAHANKAN; REVISI MINOR → REVISI MINOR; ROMBAK TOTAL → ROMBAK TOTAL; subbab tanpa MDX → BUAT BARU). Target soal: pola proyek 6 soal/subbab (≥5 wajib docs/05; ≥15/bab), sehingga target bab = 6 × jumlah subbab (minimum 15).

#### Bab 1 — Pengantar & Pengumpulan Data (Pra-UTS)

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 1.1 | Peran dan Jenis Statistika — `peran-dan-jenis-statistika` | Pra-UTS | Chapter 1 (1).pdf hlm. 1–6 | REVISI MINOR (retrofit tag + latihan Bagian I/II blueprint) | Skrip `01_peran-dan-jenis-statistika.py` (ada, exit 0); tanpa gambar (tambah 1 diagram peta statistika deskriptif↔inferensial bila batch mengizinkan) | 6 (konversi uraian) |
| 1.2 | Populasi, Sampel dan Asal Data — `populasi-sampel-dan-asal-data` | Pra-UTS (+ fondasi konsep sampel utk Bab 7) | Chapter 1 (1).pdf hlm. 7–11 | REVISI MINOR | Skrip ada; tanpa gambar | 6 (konversi 5 uraian) |
| 1.3 | Jenis Variabel dan Skala Pengukuran — `jenis-variabel-dan-skala-pengukuran` | Pra-UTS | Chapter 1 (1).pdf hlm. 12–17 | REVISI MINOR | Skrip ada; tanpa gambar | 6 (konversi 5 uraian) |
| 1.4 | Penataan Lembar Excel — `penataan-lembar-excel` | Pra-UTS | Chapter 1 (1).pdf hlm. 18–20 | REVISI MINOR | Skrip ada; ekstensi nilai hilang tetap dilabeli portal | 6 (konversi 5 uraian) |

Bab 1 target: 24 soal (kini 21, 17 uraian → rombak YAML).

#### Bab 2 — Penyajian Data (Tabel & Grafik) (Pra-UTS)

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 2.1 | Data Kategorik — `data-kategorik` | Pra-UTS | Chapter 2 (1).pdf hlm. 1–7 | PERTAHANKAN (MDX LOLOS; YAML 5 uraian dikonversi di Bagian 4) | 2 PNG ada; skrip exit 0 | 6 |
| 2.2 | Data Numerik dan Distribusi Frekuensi — `data-numerik-dan-distribusi-frekuensi` | Pra-UTS | Chapter 2 (1).pdf hlm. 8–13 | PERTAHANKAN | 2 PNG ada; skrip exit 0 | 6 |
| 2.3 | Histogram, Poligon dan Ogive — `histogram-poligon-dan-ogive` | Pra-UTS | Chapter 2 (1).pdf hlm. 14–20 | PERTAHANKAN | 2 PNG ada; skrip exit 0 | 6 |
| 2.4 | Penyajian Dua Variabel — `penyajian-dua-variabel` | Pra-UTS | Chapter 2 (1).pdf hlm. 21–26 | PERTAHANKAN | 2 PNG ada; skrip exit 0 | 6 |
| 2.5 | Deret Waktu dan Mutu Grafik — `deret-waktu-dan-mutu-grafik` | Pra-UTS | Chapter 2 (1).pdf hlm. 27–35 | PERTAHANKAN | 2 PNG ada; skrip exit 0 | 6 |

Bab 2 target: 30 soal (kini 29; +1 soal 2.1 saat konversi uraian).

#### Bab 3 — Ukuran Deskriptif Numerik (Pra-UTS; 3.6 Fondasi Wajib UAS)

Pemecahan kembali: MDX lama `ukuran-pemusatan-dan-letak` (gabungan outline 3.1+3.2) dipecah menjadi 3.1 & 3.2; `statistik-excel-dan-ukuran-populasi` digeser urutan 3→4; `eksplorasi-grafis-dan-pencilan` digeser 4→5; 3.6 dibuat baru. Slug lama dipertahankan di tempat baru agar rute tidak putus (lihat Bagian 4).

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 3.1 | Ukuran Pemusatan — `ukuran-pemusatan` (baru; isi dipindah dari `ukuran-pemusatan-dan-letak`) | Pra-UTS | Chapter 3.pdf hlm. 1–10, 17–20 | REVISI MINOR (pecah + retrofit blueprint) | Skrip baru `03_ukuran-pemusatan.py` (kunci lama dipindah); 1 PNG (mean vs median data menceng) | 6 |
| 3.2 | Ukuran Letak — `ukuran-letak` (baru; isi dipindah dari `ukuran-pemusatan-dan-letak`) | Pra-UTS | Chapter 3.pdf hlm. 11–16 | REVISI MINOR (pecah) | Skrip baru `03_ukuran-letak.py`; 1 PNG (posisi kuartil/persentil) | 6 |
| 3.3 | Ukuran Penyebaran dan Bentuk — `ukuran-penyebaran-dan-bentuk` (urutan 2→3) | Pra-UTS | Chapter 3.pdf hlm. 21–38 | REVISI MINOR (urutan + retrofit blueprint) | Skrip ada (diganti nama file mengikuti bab_urutan); PNG ada | 6 |
| 3.4 | Statistik Excel dan Ukuran Populasi — `statistik-excel-dan-ukuran-populasi` (urutan 3→4) | Pra-UTS | Chapter 3.pdf hlm. 39–50 | REVISI MINOR (urutan + retrofit) | Skrip ada; PNG ada | 6 |
| 3.5 | Eksplorasi Grafis dan Pencilan — `eksplorasi-grafis-dan-pencilan` (urutan 4→5) | Pra-UTS | Chapter 3.pdf hlm. 51–55 | REVISI MINOR (urutan + retrofit) | Skrip ada; PNG ada; koreksi salah cetak Q1→Q3 dipertahankan | 6 |
| 3.6 | Hubungan Dua Variabel dan Etika — `hubungan-dua-variabel-dan-etika` (baru) | **Fondasi Wajib UAS** (kovariansi) + Pra-UTS | Chapter 3.pdf hlm. 56–67 | BUAT BARU | Skrip baru `03_hubungan-dua-variabel-dan-etika.py`; 2 PNG (pencar kovarians +/−/0; jebakan korelasi≠sebab-akibat); latihan Bagian II gaya portofolio dari blueprint §4 | 6 |

Bab 3 target: 36 soal (kini 28; +6 subbab 3.6, +2 hasil pemecahan 3.1/3.2; duplikat `msp-03-04-003` diganti soal baru).

#### Bab 4 — Peluang Dasar & Teorema Bayes (Pra-UTS)

Pemecahan kembali: satu MDX lama `peluang-dasar-dan-bayes` (outline 4.1–4.4, hlm. 1–36) dipecah menjadi 4.1–4.4; 4.5 praktikum dibuat baru. Slug lama `peluang-dasar-dan-bayes` dipertahankan sebagai slug 4.4 (halaman Bayes) agar rute lama tidak putus; halaman lama menjadi pintu masuk bab (lihat Bagian 4).

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 4.1 | Ruang Sampel dan Pendekatan Peluang — `ruang-sampel-dan-pendekatan-peluang` (baru) | Pra-UTS | Chapter 4.pdf hlm. 1–13 | REVISI MINOR (pecah dari MDX lama) | Skrip baru `04_ruang-sampel-dan-pendekatan-peluang.py`; 1 PNG (diagram Venn kejadian) | 6 |
| 4.2 | Peluang Gabungan, Marjinal dan Penjumlahan — `peluang-gabungan-marjinal-dan-penjumlahan` (baru) | Pra-UTS | Chapter 4.pdf hlm. 14–20 | REVISI MINOR (pecah) | Skrip baru; 1 PNG (tabel kontingensi kartu) | 6 |
| 4.3 | Peluang Bersyarat dan Independensi — `peluang-bersyarat-dan-independensi` (baru) | Pra-UTS | Chapter 4.pdf hlm. 21–29 | REVISI MINOR (pecah) | Skrip baru; 1 PNG (pohon keputusan) | 6 |
| 4.4 | Teorema Bayes — `peluang-dasar-dan-bayes` (slug lama dipertahankan) | Pra-UTS | Chapter 4.pdf hlm. 30–36 | REVISI MINOR (pecah; retrofit blueprint) | Skrip ada (diganti nama); PNG ada bila ada | 6 |
| 4.5 | Praktikum Peluang Dasar — `praktikum-peluang-dasar` (baru) | Pra-UTS | Praktikum 2_Chapter 4_MSP.xlsx lembar 1 (ekstrak `lembar-01.md`; biner XLSX hilang — Risk Register) | BUAT BARU | Skrip baru `04_praktikum-peluang-dasar.py` (simulasi 100 percobaan terverifikasi seed tetap); tanpa PNG wajib; langkah Excel RANDBETWEEN/RAND + Bayes | 6 |

Bab 4 target: 30 soal (kini 15 untuk MDX gabungan; 15 soal lama didistribusikan ke 4.1–4.4 + 15 baru termasuk 4.5).

#### Bab 5 — Sebaran Peluang Diskret (Pra-UTS; 5.2 Fondasi Wajib UAS) — SELURUHNYA BUAT BARU

Sumber primer kini **deck asli dosen** `Chapter 5.pdf` (48 hlm, TERBACA PENUH, dibaca 100% pada revisi 2026-12-05; BAGIAN 1 §1G #85) + latihan 15 soal + praktikum 7 lembar ekstrak. Pemetaan halaman di bawah memakai **halaman deck asli**; nomor slide arsip sekunder (47 judul) dipertahankan sebagai rujukan sekunder karena penomorannya bergeser sesudah ±hlm 13. *[Revisi 2026-12-05: sebelumnya sumber berisi tidak ada (Fase 1) dan materi direncanakan dari judul slide + blueprint dengan label jujur (Risk R-1); kini R-1 ditutup dan deck menjadi sumber primer.]* Catatan isi deck yang wajib dihormati saat penulisan: (a) binomial memakai notasi **p** = peluang sukses (hlm 23, 29) — konteks berbeda dari notasi proporsi π Bab 8–10; (b) koefisien korelasi ρXY **tidak ada** di deck — "korelasi dari kovarians" pada 5.2 adalah turunan (ρ = σXY/(σX·σY)) yang wajib dilabeli; (c) salah cetak deck σY = 193,21 di hlm 21 (nilai benar 193,71 seperti hlm 16, terverifikasi Python) — jangan disalin; (d) tidak ada halaman perbandingan Binomial vs Poisson di deck (arsip slide 46 tidak punya padanan) — perbandingan dibangun dari karakteristik tiap sebaran + blueprint Bagian I.3.

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 5.1 | Variabel Acak Diskret, Nilai Harapan dan Ragam — `variabel-acak-diskret-nilai-harapan-dan-ragam` | Pra-UTS (+ fondasi variabel acak utk Bab 7) | **Chapter 5.pdf hlm. 1–11** (judul & tujuan hlm 1–2; definisi variabel acak diskret/kontinu hlm 3–5; distribusi peluang hlm 6–7; E(X) = ΣXi·P(Xi) hlm 8–9; σ² & σ hlm 10–11); arsip-sekunder-ch5 slide 1–11 (judul); Praktikum Ch5 lembar 1–2; Latihan Ch5 soal 1, 2, 11 | BUAT BARU | Skrip baru `05_variabel-acak-diskret-nilai-harapan-dan-ragam.py`; 2 PNG (diagram batang pmf; E sebagai titik keseimbangan) | 6 |
| 5.2 | Kovarians, Korelasi dan Kombinasi Linear — `kovarians-korelasi-dan-kombinasi-linear` | **Fondasi Wajib UAS** (kovariansi) + Pra-UTS | **Chapter 5.pdf hlm. 12–21** (kovarians σXY hlm 12–13; contoh Investment Returns Passive/Aggressive Fund hlm 14–17: E(X)=50, E(Y)=95, σX=43,30, σY=193,71, σXY=8250; jumlah dua variabel acak hlm 18; portofolio E(P) & σP hlm 19–21, contoh w=0,4 → E(P)=77, σP=133,04); arsip-sekunder-ch5 slide 12–15 (judul); Praktikum Ch5 lembar 3; Latihan Ch5 soal 3, 15; blueprint §4 Bagian I.2 & II.1 (portofolio X/Y: E=8/12%, Var=16/25, Cov=−4). Korelasi ρXY = turunan dari kovarians (tidak tampil di deck) | BUAT BARU | Skrip baru; 2 PNG (portofolio dua saham; ragam jumlah vs korelasi); Bagian II wajib soal portofolio bertahap | 6 |
| 5.3 | Kombinasi dan Binomial — `kombinasi-dan-binomial` | Pra-UTS | **Chapter 5.pdf hlm. 22–35** (overview sebaran hlm 22; sifat binomial hlm 23–24; aplikasi hlm 25; teknik penghitungan & kombinasi nCX hlm 26–28; rumus P(X) = n!/(X!(n−X)!)·p^X(1−p)^(n−X) hlm 29–31; bentuk hlm 32; tabel binomial hlm 33; μ = np, σ² = np(1−p) hlm 34–35); arsip-sekunder-ch5 slide 16–33 (judul); Praktikum Ch5 lembar 4–5; Latihan Ch5 soal 4–7, 12; blueprint §4 II.2a (e-commerce p=0,05, n=10) | BUAT BARU | Skrip baru (scipy binom); 2 PNG (pmf binomial berbagai p; bentuk vs n·p) | 6 |
| 5.4 | Poisson — `poisson` | Pra-UTS | **Chapter 5.pdf hlm. 36–42** (area of opportunity hlm 36; sifat hlm 37; rumus P(X) = e^(−λ)·λ^X/X! hlm 38; contoh mobil λ=5, P(7)=0,104 hlm 39; tabel Poisson hlm 40; bentuk vs λ hlm 41–42); arsip-sekunder-ch5 slide 34–40 (judul); Praktikum Ch5 lembar 7; Latihan Ch5 soal 8, 9, 13; blueprint §4 II.2b (helpdesk λ=3/15 mnt) | BUAT BARU | Skrip baru (scipy poisson); 1 PNG (pmf Poisson berbagai λ); konversi interval waktu dilatih eksplisit | 6 |
| 5.5 | Hipergeometrik dan Perbandingan Sebaran — `hipergeometrik-dan-perbandingan-sebaran` | Pra-UTS | **Chapter 5.pdf hlm. 43–47** (populasi terbatas tanpa pengembalian hlm 43–44; rumus P(X) = C(A,X)·C(N−A,n−X)/C(N,n) hlm 45; μ = nA/N & σ dengan FKT (N−n)/(N−1) hlm 46; contoh komputer N=10, A=4, n=3, X=2 → 0,3 hlm 47; ringkasan bab hlm 48); arsip-sekunder-ch5 slide 41–47 (judul); Praktikum Ch5 lembar 6; Latihan Ch5 soal 10, 14; blueprint §4 I.3 (perbandingan 3 sebaran) & II.3 (farmasi N=12, A=4, n=3 + FKT) | BUAT BARU | Skrip baru (scipy hypergeom + FKT); 1 PNG (tabel perbandingan Binomial/Poisson/Hipergeometrik); Bagian I wajib esai perbandingan asumsi | 6 |

Bab 5 target: 30 soal (kini 0; file YAML baru `05-sebaran-diskret.yaml`).

#### Bab 6 — Sebaran Peluang Kontinu (Pra-UTS; 6.1 Fondasi Wajib UAS) — SELURUHNYA BUAT BARU

Sumber primer kini **deck asli dosen** `Chapter 6.pdf` (41 hlm, TERBACA PENUH, dibaca 100% pada revisi 2026-12-05; BAGIAN 1 §1G #86) + latihan 15 soal. Pemetaan halaman memakai **halaman deck asli**; nomor slide arsip sekunder (40 judul) dipertahankan sebagai rujukan sekunder. *[Revisi 2026-12-05: sebelumnya sumber sama lemahnya dengan Bab 5 (judul 40 slide + latihan); kini R-1 ditutup.]* 6.1 adalah subbab paling kritis: fondasi Tabel Z untuk seluruh inferensi (blueprint §2.3) dan prasyarat 7.3 yang selama ini menggantung. Catatan isi deck: Tabel Z yang dipakai deck adalah tabel kumulatif Φ(z) = P(Z < z) dari −∞ (hlm 16–17, mis. P(Z<2,00) = 0,9772) — portal wajib mencocokkan konvensi ini dengan tabel A(z) 0–z yang dipakai Bab 7–10 lama dan menjembatani keduanya eksplisit; salah cetak deck: label gambar hlm 20 menulis σ=10 padahal contoh memakai σ=5,0 — jangan disalin.

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 6.1 | Normal dan Standardisasi — `normal-dan-standardisasi` (slug = prasyarat menggantung 7.3, kini nyata) | **Fondasi Wajib UAS** (Z/Tabel Z) + Pra-UTS | **Chapter 6.pdf hlm. 1–27** (judul & tujuan hlm 1–2; variabel acak kontinu hlm 3; sifat & densitas normal hlm 4–5; bentuk vs μ/σ hlm 6–7; standardisasi Z = (X−μ)/σ hlm 8–13; peluang = luas kurva hlm 14–15; Tabel Z kumulatif hlm 16–17; prosedur & contoh peluang unduh μ=8, σ=5 hlm 18–24; invers normal X = μ + Zσ hlm 25–27); arsip-sekunder-ch6 slide 1–24 (judul); Latihan Ch6 soal 1–6; blueprint §4 I.4 (latar belakang Z) & II.4 (LED μ=2000, σ=200 + invers garansi 5%) | BUAT BARU | Skrip baru `06_normal-dan-standardisasi.py` (scipy norm + tabel A(z) 0–z dosen dicocokkan dengan tabel kumulatif deck); 3 PNG (kurva normal & parameter; luas/simetri manipulasi manual; invers normal); latihan manipulasi luas tanpa kalkulator (blueprint §1.2) wajib | 6 |
| 6.2 | Pemeriksaan Normalitas — `pemeriksaan-normalitas` | Pra-UTS | **Chapter 6.pdf hlm. 28–33** (assessing normality: aturan empiris, IQR ≈ 1,33σ, range ≈ 6σ hlm 28–30; langkah normal probability plot hlm 31; pola linear vs left-skewed/right-skewed/rectangular hlm 32–33); arsip-sekunder-ch6 slide 25–31 (judul; slide 31 "Latihan soal" tidak punya padanan halaman deck); Latihan Ch6 soal 7–9; blueprint §4 I.5 (QQ-Plot normal vs menceng kanan/kiri) | BUAT BARU | Skrip baru; 3 PNG (QQ-Plot normal, right-skewed, left-skewed); Bagian I wajib esai baca QQ-Plot | 6 |
| 6.3 | Sebaran Seragam Kontinu — `sebaran-seragam-kontinu` | Pra-UTS | **Chapter 6.pdf hlm. 34–37** (definisi rectangular hlm 34; f(X) = 1/(b−a) hlm 35; μ = (a+b)/2, σ = √((b−a)²/12) hlm 36; contoh 2 ≤ X ≤ 6 hlm 37); arsip-sekunder-ch6 slide 32–35 (judul); Latihan Ch6 soal 10–12; blueprint §4 II.5a (server a=10, b=50) | BUAT BARU | Skrip baru; 1 PNG (densitas seragam & luas interval) | 6 |
| 6.4 | Sebaran Eksponensial — `sebaran-eksponensial` | Pra-UTS | **Chapter 6.pdf hlm. 38–40** (waktu antar-kedatangan hlm 38; P(waktu < X) = 1 − e^(−λX) hlm 39; contoh λ=15/jam, P(<3 mnt) = 0,5276 hlm 40; ringkasan bab hlm 41); arsip-sekunder-ch6 slide 36–40 (judul); Latihan Ch6 soal 13–15; blueprint §4 II.5b (server λ=0,02/hari) | BUAT BARU | Skrip baru (scipy expon); 1 PNG (densitas eksponensial & ekor); kaitan proses Poisson↔eksponensial eksplisit | 6 |

Bab 6 target: 24 soal (kini 0; file YAML baru `06-sebaran-kontinu.yaml`).

#### Bab 7 — Penarikan Sampel & Distribusi Sampling (Fondasi Wajib UAS)

Bab 7 adalah jembatan UTS→UAS (blueprint §2.2 butir 1 + §2.3 konsep sampel). Tag bab: Fondasi Wajib UAS (config kini `pra-uts` — lihat Bagian 4 soal keterbatasan tipe ujian).

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 7.1 | Metode Sampling dan Kesalahan Survei — `metode-sampling-dan-kesalahan-survei` (baru) | Fondasi Wajib UAS | Chapter 7 (1)_merged.pdf hlm. 1–13; Chapter07.ppt slide 1–13 | BUAT BARU | Skrip baru `07_metode-sampling-dan-kesalahan-survei.py`; 1 PNG (peta metode peluang vs nonpeluang) | 6 |
| 7.2 | Distribusi Rataan Sampel — `distribusi-rataan-sampel` (baru; slug = prasyarat menggantung 7.3, kini nyata) | Fondasi Wajib UAS | Chapter 7 (1)_merged.pdf hlm. 14–25; Chapter07.ppt slide 14–25 | BUAT BARU | Skrip baru; 2 PNG (enumerasi rataan populasi kecil; σ/√n vs n) | 6 |
| 7.3 | Teorema Limit Pusat — `teorema-limit-pusat` (slug lama dipertahankan) | Fondasi Wajib UAS | Chapter 7 (1)_merged.pdf hlm. 26–31; Chapter07.ppt slide 26–31 | **ROMBAK TOTAL** (2 gambar 404 + prasyarat menggantung + tanpa komponen Zero-AI; angka lama dipertahankan) | Skrip ada (exit 0, kunci dipertahankan); **2 PNG baru** `bentuk-tlp.png` & `luas-tlp-fase-3.png` dengan prefix benar `/materi-berbayar/msp/`; `gratis` diselaraskan ke `false`; tambah BahasaGampang/CekPaham/KapanDipakai/KamusSimbol + Ide/Strategi + tag + Bagian I/II | 6 (YAML dirombak total) |
| 7.4 | Distribusi Proporsi Sampel — `distribusi-proporsi-sampel` (baru) | Fondasi Wajib UAS | Chapter 7 (1)_merged.pdf hlm. 32–37; Chapter07.ppt slide 32–37 | BUAT BARU | Skrip baru; 1 PNG (aproksimasi normal proporsi) | 6 |

Bab 7 target: 24 soal (kini 5; YAML `07-penarikan-sampel.yaml` dirombak total + ditambah).

#### Bab 8 — Selang Kepercayaan (Fokus Utama UAS)

Pemecahan kembali: `selang-kepercayaan-rataan` (gabungan 8.1–8.3) → 8.1/8.2/8.3; `selang-proporsi-dan-ukuran-sampel` (gabungan 8.4–8.5) → 8.4/8.5; 8.6 dibuat baru. Slug lama dipertahankan pada subbab pertama hasil pecahan (8.2 & 8.4) — lihat Bagian 4.

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 8.1 | Penduga Titik dan Konsep Selang — `penduga-titik-dan-konsep-selang` (baru) | Fokus Utama UAS | Chapter 7 merged hlm. 38–45; Chapter08.ppt slide 1–8; Pendugaan parameter.ppt slide 1–5 | REVISI MINOR (pecah dari `selang-kepercayaan-rataan`) | Skrip baru `08_penduga-titik-dan-konsep-selang.py`; 1 PNG (interpretasi frekuentis 95%) | 6 |
| 8.2 | Rataan dengan σ Diketahui — `selang-kepercayaan-rataan` (slug lama dipertahankan, urutan 1→2) | Fokus Utama UAS | Chapter 7 merged hlm. 46–51; Chapter08.ppt slide 9–14; foto papan `materi dan pengerjaan soal.pdf` hlm. 1 (visual saja) | REVISI MINOR (pecah + retrofit) | Skrip ada; PNG ada; perbaiki tautan prasyarat slug telanjang di MDX lama | 6 |
| 8.3 | Rataan dengan σ Tidak Diketahui — `selang-rataan-sigma-tidak-diketahui` (baru) | Fokus Utama UAS | Chapter 7 merged hlm. 52–58; Chapter08.ppt slide 15–21; Pendugaan parameter.ppt slide 6–10; foto papan hlm. 1 | REVISI MINOR (pecah) | Skrip baru; 1 PNG (kurva t vs Z, db) | 6 |
| 8.4 | Proporsi Satu Populasi — `selang-proporsi-dan-ukuran-sampel` (slug lama dipertahankan, urutan 2→4) | Fokus Utama UAS | Chapter 7 merged hlm. 59–63; Chapter08.ppt slide 22–26; Pendugaan parameter.ppt slide 11–15; foto papan hlm. 1 | REVISI MINOR (pecah + retrofit) | Skrip ada; PNG ada; akui kesalahan copy-paste sumber hlm. 63 (sudah ada) | 6 |
| 8.5 | Penentuan Ukuran Sampel — `penentuan-ukuran-sampel` (baru) | Fokus Utama UAS | Chapter 7 merged hlm. 64–70; Chapter08.ppt slide 27–33; foto papan hlm. 1 | REVISI MINOR (pecah) | Skrip baru; 1 PNG (n vs margin galat) | 6 |
| 8.6 | Aplikasi Audit, Selang Satu Sisi dan Etika — `aplikasi-audit-selang-satu-sisi-dan-etika` (baru) | Fokus Utama UAS | Chapter 7 merged hlm. 71–81; Chapter08.ppt slide 34–44 | BUAT BARU | Skrip baru; 1 PNG (batas satu sisi vs dua sisi); Bagian II studi kasus audit saldo | 6 |

Bab 8 target: 36 soal (kini 12; 12 soal lama didistribusikan + 24 baru).

#### Bab 9 — Uji Hipotesis Satu Sampel (Fokus Utama UAS)

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 9.1 | Konsep dan Prosedur Pengujian — `konsep-dan-prosedur-pengujian` | Fokus Utama UAS | Chapter 9.pdf hlm. 1–14, 50–51; Chapter09.ppt slide 1–14, 50–51; Pengujian Hipotesis.pptx slide 1–5; Pendugaan parameter.ppt slide 34–35 | REVISI MINOR (prasyarat → 8.1+7.3; retrofit blueprint; konversi 2 uraian YAML) | Skrip ada; PNG ada; prosedur 7 langkah docs/04 dipertahankan | 6 |
| 9.2 | Uji Z Satu Rataan — `uji-z-satu-rataan` | Fokus Utama UAS | Chapter 9.pdf hlm. 15–36; Chapter09.ppt slide 15–36; Pengujian Hipotesis.pptx slide 6–11 | REVISI MINOR (retrofit saja) | Skrip ada; PNG ada; review Tabel Z singkat (blueprint §2.3) ditambah | 6 |
| 9.3 | Uji t Satu Rataan — `uji-t-satu-rataan` | Fokus Utama UAS | Chapter 9.pdf hlm. 37–43; Chapter09.ppt slide 37–43; Pengujian Hipotesis.pptx slide 6–11; UAS MSP 2025 Soal 1a (data BMI) | REVISI MINOR (retrofit + KamusSimbol) | Skrip ada; solusi UAS 1a dipertahankan | 6 |
| 9.4 | Uji Satu Proporsi — `uji-satu-proporsi` | Fokus Utama UAS | Chapter 9.pdf hlm. 44–49; Chapter09.ppt slide 44–49; Pengujian Hipotesis.pptx slide 12–17; UAS MSP 2025 Soal 3 (cacah kasus tak tercetak — X=76 ilustratif berlabel, dipertahankan) | REVISI MINOR (retrofit + KamusSimbol) | Skrip ada; jembatan notasi π/p̂ dipertahankan | 6 |

Bab 9 target: 24 soal (kini 21; +3 untuk pola 6/subbab).

#### Bab 10 — Pendugaan & Uji Dua Sampel (Fokus Utama UAS)

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 10.1 | Dua Rataan Ragam Diketahui — `dua-rataan-ragam-diketahui` | Fokus Utama UAS | Chapter 10.pdf hlm. 1–11; Chapter10.ppt slide 1–11; Pendugaan slide 16–18; Pengujian Hipotesis slide 18–19, 23–25; foto papan hlm. 2–4 (visual) | REVISI MINOR (retrofit + KamusSimbol) | Skrip ada; PNG ada | 6 |
| 10.2 | Dua Rataan Ragam Tidak Diketahui — `dua-rataan-ragam-tidak-diketahui` | Fokus Utama UAS | Chapter 10.pdf hlm. 12–21; Chapter10.ppt slide 12–21; Pendugaan slide 19–22; Pengujian Hipotesis slide 20, 23–25; foto papan hlm. 2–4, 6–7; UAS 2025 Soal 1d | REVISI MINOR (retrofit + KamusSimbol) | Skrip ada; pooled vs Welch dipertahankan | 6 |
| 10.3 | Data Berpasangan — `data-berpasangan` | Fokus Utama UAS | Chapter 10.pdf hlm. 22–33; Chapter10.ppt slide 22–33; Pendugaan slide 23–28; Pengujian Hipotesis slide 22, 26; UAS 2025 Soal 1b–1c | REVISI MINOR (retrofit; **hapus sitasi tak terverifikasi** `materi dan pengerjaan soal.pdf hlm. 5` dari frontmatter atau ganti status PERLU_CEK di coverage) | Skrip ada; solusi UAS 1b–1c dipertahankan | 6 |
| 10.4 | Dua Proporsi Independen — `dua-proporsi-independen` | Fokus Utama UAS | Chapter 10.pdf hlm. 34–42; Chapter10.ppt slide 34–42; Pendugaan slide 29–33; foto papan hlm. 5 (visual) | REVISI MINOR (retrofit saja) | Skrip ada; aset `sk-dua-proporsi-tikus-ujian.png` ada | 6 |
| 10.5 | Uji Kesamaan Ragam — `uji-kesamaan-ragam` | Fokus Utama UAS | Chapter 10.pdf hlm. 43–53; Chapter10.ppt slide 43–53; Pengujian Hipotesis slide 21; foto papan hlm. 6–7 (visual) | REVISI MINOR (retrofit saja) | Skrip ada; dua konvensi FL dipertahankan | 6 |
| 10.6 | Uji Kebaikan-Suai Chi-Square — `uji-kebaikan-suai-chi-square` (baru) | Fokus Utama UAS | **TIDAK ADA di repo** — blueprint §2.2 saja (Fase 1: tidak ada Chapter 12/deck chi-square); sumber dosen dibutuhkan dari pemilik (Risk R-2) | BUAT BARU | Skrip baru `10_uji-kebaikan-suai-chi-square.py` (scipy chi2); 1 PNG (distribusi χ² berbagai db); syarat frekuensi harapan ≥5; Bagian I esai: kapan chi-square menggantikan uji proporsi; Bagian II studi kasus QC e-commerce (distribusi keluhan vs klaim) | 6 |
| 10.7 | Uji Independensi dan Homogenitas Chi-Square — `uji-independensi-dan-homogenitas` (baru) | Fokus Utama UAS | **TIDAK ADA di repo** — blueprint §2.2 saja; kaitan materi: 2.4 (tabel kontingensi), 10.4 (dua proporsi = kasus 2×2) | BUAT BARU | Skrip baru `10_uji-independensi-dan-homogenitas.py` (scipy chi2_contingency); 1 PNG (tabel kontingensi & frekuensi harapan); beda independensi vs homogenitas ditegaskan; Bagian II studi kasus survei merek × gender (kelanjutan 2.4) | 6 |

Bab 10 target: 42 soal (kini 30 — YAML lama LOLOS tidak diubah isinya; +12 soal baru untuk 10.6/10.7).

**Catatan penempatan Chi-Square (keputusan pemilik 2026-12-05):** Bab 12 tidak ada dan tidak keluar di UAS, tetapi topik Chi-Square dianggap ada dalam cakupan UAS. Karena itu chi-square ditempatkan sebagai subbab 10.6–10.7 di Bab 10 (bab induk uji dua sampel), bukan bab tersendiri: blueprint §2.2 mengelompokkan "Uji Chi-Square dan proporsi" sesudah uji hipotesis 1–2 populasi, uji independensi/homogenitas bersifat dua sampel, dan satu statistik χ² tidak dipecah ke dua bab. Sumber dosen chi-square tetap belum ditemukan di `research/msp/` (Fase 1) — kedua subbab ini wajib dilabeli jujur di coverage sebagai disusun dari blueprint sampai sumber dosen diperoleh (Risk R-2); jangan mengarang sumber.

#### Bab 11 — Analisis Ragam (Fokus Utama UAS)

Pemecahan kembali: `anova-satu-arah` (gabungan 11.1+11.2) → 11.1/11.2; `uji-lanjut-tukey-dan-asumsi` digeser 2→3; `anova-dua-arah` digeser 3→4.

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 11.1 | Desain dan Hipotesis ANOVA Satu Arah — `desain-dan-hipotesis-anova-satu-arah` (baru) | Fokus Utama UAS | Chapter 11.pdf hlm. 1–9; Chapter11.ppt slide 1–14 | REVISI MINOR (pecah dari `anova-satu-arah`) | Skrip baru `11_desain-dan-hipotesis-anova-satu-arah.py`; 1 PNG (inflasi galat uji berganda) | 6 |
| 11.2 | Dekomposisi Jumlah Kuadrat dan Uji F — `anova-satu-arah` (slug lama dipertahankan, urutan 1→2) | Fokus Utama UAS | Chapter 11.pdf hlm. 10–28; Chapter11.ppt slide 15–33; CHAPTER 11 JUNA MANTAP.xlsx lembar 1 (data Club golf) | REVISI MINOR (pecah + retrofit) | Skrip ada; F club=25,2755 dipertahankan; koreksi kesalahan JUNA dipertahankan | 6 |
| 11.3 | Perbandingan Lanjut dan Asumsi — `uji-lanjut-tukey-dan-asumsi` (urutan 2→3) | Fokus Utama UAS | Chapter 11.pdf hlm. 29–34; Chapter11.ppt slide 34–41; CHAPTER 11 JUNA MANTAP.xlsx | REVISI MINOR (urutan + retrofit) | Skrip ada; Tukey–Kramer + Levene dipertahankan | 6 |
| 11.4 | ANOVA Dua Arah — `anova-dua-arah` (urutan 3→4) | Fokus Utama UAS | Chapter 11.pdf hlm. 35–48 (hanya PDF; PPT berhenti di Levene); UAS MSP 2025 Soal 2 (kelembaban × kadar kayu) | REVISI MINOR (urutan + retrofit) | Skrip ada; contoh adaptasi berlabel dipertahankan; tambah contoh berdata UAS 2025 Soal 2 bila data lengkap terbaca | 6 |

Bab 11 target: 24 soal (kini 18; +6 subbab 11.1).

#### Bab 13 — Regresi Linear Sederhana (Fokus Utama UAS)

Pemecahan kembali: `variasi-determinasi-dan-diagnostik` (gabungan 13.2+13.3) → 13.2/13.3; `inferensi-slope-dan-korelasi` digeser 3→4.

| No | Judul Subbab & Slug Usulan | Tag | Pemetaan Sumber Dosen | Status Aksi | Kebutuhan Aset & Verifikasi | Target Soal YAML |
|---|---|---|---|---|---|---|
| 13.1 | Model dan Estimasi OLS — `model-dan-estimasi-ols` | Fokus Utama UAS | Chapter13 fix.ppt slide 1–23 (sumber tunggal) | REVISI MINOR (retrofit saja) | Skrip ada; satuan **square feet** dikunci keputusan pemilik 2026-12-05 — materi **wajib memuat catatan singkat** bahwa slide-14 sempat salah ketik satuan (m²) tetapi seluruh data (tabel slide-15) & hitungan resmi (prediksi slide-22) mengikuti square feet | 6 |
| 13.2 | Variasi dan Ukuran Kecocokan — `variasi-determinasi-dan-diagnostik` (slug lama dipertahankan, urutan 2) | Fokus Utama UAS | Chapter13 fix.ppt slide 24–34 | REVISI MINOR (pecah: bagian diagnostik dipindah ke 13.3) | Skrip ada; PNG ada | 6 |
| 13.3 | Diagnostik Regresi — `diagnostik-regresi` (baru) | Fokus Utama UAS | Chapter13 fix.ppt slide 35–47 | REVISI MINOR (pecah) | Skrip baru `13_diagnostik-regresi.py`; 2 PNG (plot residual LINE; DW); adaptasi DW berlabel dipertahankan | 6 |
| 13.4 | Inferensi Slope dan Korelasi — `inferensi-slope-dan-korelasi` (urutan 3→4) | Fokus Utama UAS | Chapter13 fix.ppt slide 48–59 | REVISI MINOR (urutan + retrofit) | Skrip ada | 6 |

Bab 13 target: 24 soal (kini 18; +6 subbab 13.3).

### 3.3 Rekap arsitektur final

| Bab | Judul | Tag Bab | Subbab final | MDX lama | Aksi dominan | Target soal |
|---|---|---|---|---|---|---|
| 1 | Pengantar & Pengumpulan Data | Pra-UTS | 4 | 4 | REVISI MINOR (retrofit) | 24 |
| 2 | Penyajian Data | Pra-UTS | 5 | 5 | PERTAHANKAN | 30 |
| 3 | Ukuran Deskriptif Numerik | Pra-UTS (+3.6 Fondasi) | 6 | 4 | Pecah + 1 BUAT BARU | 36 |
| 4 | Peluang Dasar & Bayes | Pra-UTS | 5 | 1 | Pecah + 1 BUAT BARU | 30 |
| 5 | Sebaran Peluang Diskret | Pra-UTS (+5.2 Fondasi) | 5 | 0 | BUAT BARU | 30 |
| 6 | Sebaran Peluang Kontinu | Pra-UTS (+6.1 Fondasi) | 4 | 0 | BUAT BARU | 24 |
| 7 | Penarikan Sampel & Distribusi Sampling | Fondasi Wajib UAS | 4 | 1 | 3 BUAT BARU + 1 ROMBAK TOTAL | 24 |
| 8 | Selang Kepercayaan | Fokus Utama UAS | 6 | 2 | Pecah + 1 BUAT BARU | 36 |
| 9 | Uji Hipotesis Satu Sampel | Fokus Utama UAS | 4 | 4 | REVISI MINOR (retrofit) | 24 |
| 10 | Pendugaan & Uji Dua Sampel | Fokus Utama UAS | 7 | 5 | REVISI MINOR (retrofit) + 2 BUAT BARU (Chi-Square) | 42 |
| 11 | Analisis Ragam | Fokus Utama UAS | 4 | 3 | Pecah | 24 |
| 13 | Regresi Linear Sederhana | Fokus Utama UAS | 4 | 3 | Pecah | 24 |
| **Total** | | | **58** | **32** | | **348** |

Perubahan bersih: +26 subbab (58 − 32), seluruhnya dari (a) 9 subbab Bab 5/6, (b) 3 subbab Bab 7, (c) 3.6, 4.5, 8.6, (d) pemecahan 6 MDX gabungan menjadi 15 subbab outline (+9), (e) 2 subbab Chi-Square di Bab 10 (keputusan pemilik 2026-12-05), dikurangi tidak ada penghapusan (HAPUS-GABUNG = 0, selaras Fase 2). Bab 12 tidak ada (keputusan pemilik 2026-12-05) — tidak ada baris bab bersyarat.

---

---

## BAGIAN 4 — Rencana Perubahan `src/config/curriculum.ts` & Bank Soal
### 4.1 Perubahan `src/config/curriculum.ts` (khusus struktur MSP)

Fakta dari Fase 2: slug bab di config cocok dengan folder; slug subbab **tidak** didaftarkan di config (berasal dari file MDX via Fumadocs), sehingga perubahan slug subbab tidak menyentuh config — tetapi mengubah **rute URL** dan **slug prasyarat** di frontmatter. Perubahan config yang diperlukan:

| # | Perubahan | Detail | Dampak rute lama | Mitigasi |
|---|---|---|---|---|
| C-1 | **Tidak ada slug bab yang diganti/dihapus** | 12 slug bab (`01-pendahuluan` … `13-regresi-linear-sederhana`) dipertahankan persis | Rute bab tidak berubah | — |
| C-2 | Bab 5 & 6 tetap terdaftar (folder dibuat) | `05-sebaran-diskret`, `06-sebaran-kontinu` sudah ada di config tetapi foldernya kosong (Fase 2) → batch penulisan membuat folder + MDX + YAML | Rute bab yang selama ini kosong menjadi terisi (bukan putus) | Tidak perlu perubahan config |
| C-3 | Bab 12 **tidak pernah didaftarkan** (keputusan pemilik 2026-12-05: Bab 12 tidak ada & tidak keluar di UAS) | Tidak ada entri `12-…` di config dan tidak ada folder `12-…`; topik Chi-Square menjadi subbab 10.6/10.7 di folder Bab 10 yang sudah ada (slug subbab tidak didaftarkan di config, jadi tidak perlu perubahan config untuk subbabnya). Perbarui `uasTopics` Bab 10 agar menyebut uji chi-square (kebaikan-suai & independensi/homogenitas) | Tidak ada rute berubah; rute subbab baru `/materi/10-uji-dua-sampel/uji-kebaikan-suai-chi-square` & `…/uji-independensi-dan-homogenitas` | Kerjakan pada batch Chi-Square (Batch Plan B-15) |
| C-4 | Perluas tipe `ExamScope` — **DISETUJUI pemilik 2026-12-05** | `export type ExamScope = 'pra-uts' \| 'uas'` → tambah `'fondasi-uas'` agar tag blueprint §3 (Pra-UTS / Fondasi UAS / Fokus Utama UAS) dapat dinyatakan di config & frontmatter. Bab 7 diubah `ujian: 'pra-uts'` → `'fondasi-uas'`; subbab fondasi di bab lain (3.6, 5.2, 6.1) dinyatakan lewat frontmatter MDX (field `ujian` per subbab sudah ada di skema docs/04) | Tidak ada rute berubah; label sidebar Bab 7 berubah dari tanpa label menjadi label fondasi (perlu penyesuaian `formatChapterSidebarLabel` + `getUasChapters` agar `fondasi-uas` ikut tampil di daftar UAS — perubahan kode kecil di file yang sama) | Kerjakan pada batch fondasi (B-1) sebelum retrofit tag massal. *[Revisi 2026-12-05: pemilik menyetujui perluasan ini (terutama untuk Bab 7) — bukan lagi usulan; Risk R-7 ditutup. Fallback narasi tidak lagi diperlukan.]* |
| C-5 | Seragamkan `uasTopics` | Bab 13 tambah nomor soal UAS bila ada (saat ini Bab 8–11 mencantumkan nomor UAS 2025, Bab 13 tidak) | Tampilan saja | Bila UAS 2025 tidak memuat regresi, tulis eksplisit "tidak keluar di UAS 2025" agar tidak dikira hilang |
| C-6 | Judul Bab 10 & 7 diselaraskan dengan isi | Bab 10 "Pendugaan & Uji Dua Sampel" dipertahankan (pendugaan selisih ada di dalam uji — Fase 2 menilai judul sedikit lebih luas, bukan salah); Bab 7 "Penarikan Sampel & TLP" → "Penarikan Sampel & Distribusi Sampling" setelah 7.1/7.2/7.4 terbit | Label sidebar saja | Kerjakan bersama C-4 |

**Keputusan notasi proporsi (pemilik, 2026-12-05) — DIKUNCI:** notasi proporsi populasi adalah **π** mengikuti dosen/Levine; notasi **p/p0 gaya UNPAD tidak dipakai** sebagai notasi utama portal. Konsekuensi untuk batch penulisan/retrofit: (a) subbab proporsi (7.4, 8.4, 9.4, 10.4, 10.6–10.7) memakai π untuk proporsi populasi dan p untuk proporsi sampel (konvensi Levine), dengan π0 hanya untuk nilai hipotesis di bawah H0 bila diperlukan; (b) notasi p̂/p0 dari slide UNPAD hanya disebut sekali sebagai jembatan baca (pola 9.4), bukan dipakai dalam rumus portal; (c) MDX lama yang memakai π0+p̂ (9.4) diselaraskan ke notasi terkunci pada batch retrofitnya (B-13); (d) huruf **p** pada deck Bab 5 (peluang sukses binomial, `Chapter 5.pdf` hlm 23/29) adalah konteks berbeda dan **tetap p** sesuai deck — bukan pelanggaran keputusan ini; (e) simbol π pada `Chapter 6.pdf` (hlm 5, 10) adalah konstanta matematika 3,14159, bukan notasi proporsi. Lihat Risk R-6.

### 4.2 Perubahan slug subbab (rute & prasyarat)

Prinsip: **slug lama dipertahankan** pada subbab hasil pecahan yang paling mewakili isinya; slug baru hanya untuk subbab yang memang baru. Dengan begitu tidak ada rute lama yang putus.

| Slug lama (rute kini) | Nasib | Slug baru yang ditambah | Dampak |
|---|---|---|---|
| `ukuran-pemusatan-dan-letak` (3.1 lama) | **Dipecah**; slug lama dihapus setelah isinya pindah ke `ukuran-pemusatan` (3.1) & `ukuran-letak` (3.2) | `ukuran-pemusatan`, `ukuran-letak`, `hubungan-dua-variabel-dan-etika` | **Rute lama putus** (satu-satunya pemecahan yang tidak bisa mempertahankan slug lama karena judulnya menyebut dua topik). Mitigasi: tambah redirect/alias di konfigurasi Fumadocs bila didukung, atau terima putus dengan catatan (portal masih tahap pembangunan; tidak ada tautan eksternal yang diketahui). Prasyarat file lain yang menunjuk slug ini harus diperbarui (cek programatik saat batch) |
| `ukuran-penyebaran-dan-bentuk` | Dipertahankan, urutan 2→3 | — | Rute tetap; urutan sidebar berubah |
| `statistik-excel-dan-ukuran-populasi` | Dipertahankan, urutan 3→4 | — | Idem |
| `eksplorasi-grafis-dan-pencilan` | Dipertahankan, urutan 4→5 | — | Idem |
| `peluang-dasar-dan-bayes` (4.1 lama) | **Dipertahankan sebagai 4.4** (Teorema Bayes); isi 4.1–4.3 dipindah ke slug baru | `ruang-sampel-dan-pendekatan-peluang`, `peluang-gabungan-marjinal-dan-penjumlahan`, `peluang-bersyarat-dan-independensi`, `praktikum-peluang-dasar` | Rute lama tetap hidup (menunjuk halaman Bayes); prasyarat lama yang menunjuk slug ini (tidak ada di luar Bab 4 per Fase 2) tetap sah |
| — (Bab 5 kosong) | Folder + 5 slug baru | `variabel-acak-diskret-nilai-harapan-dan-ragam`, `kovarians-korelasi-dan-kombinasi-linear`, `kombinasi-dan-binomial`, `poisson`, `hipergeometrik-dan-perbandingan-sebaran` | Rute baru |
| — (Bab 6 kosong) | Folder + 4 slug baru | `normal-dan-standardisasi`, `pemeriksaan-normalitas`, `sebaran-seragam-kontinu`, `sebaran-eksponensial` | Rute baru; `normal-dan-standardisasi` menutup prasyarat menggantung 7.3 |
| `teorema-limit-pusat` (7.3) | Dipertahankan (rombak total isi/aset) | `metode-sampling-dan-kesalahan-survei`, `distribusi-rataan-sampel`, `distribusi-proporsi-sampel` | Rute tetap; prasyarat frontmatter kini terpenuhi |
| `selang-kepercayaan-rataan` (8.1 lama) | **Dipertahankan sebagai 8.2**; konsep dipindah ke `penduga-titik-dan-konsep-selang` (8.1), bagian t ke `selang-rataan-sigma-tidak-diketahui` (8.3) | `penduga-titik-dan-konsep-selang`, `selang-rataan-sigma-tidak-diketahui`, `penentuan-ukuran-sampel`, `aplikasi-audit-selang-satu-sisi-dan-etika` | Rute lama tetap hidup; perbaiki tautan prasyarat slug telanjang `(teorema-limit-pusat)` di file ini |
| `selang-proporsi-dan-ukuran-sampel` (8.2 lama) | **Dipertahankan sebagai 8.4**; bagian ukuran sampel dipindah ke `penentuan-ukuran-sampel` (8.5) | (lihat baris di atas) | Rute lama tetap hidup |
| `anova-satu-arah` (11.1 lama) | **Dipertahankan sebagai 11.2**; desain/hipotesis dipindah ke `desain-dan-hipotesis-anova-satu-arah` (11.1) | `desain-dan-hipotesis-anova-satu-arah` | Rute lama tetap hidup; `uji-lanjut-tukey-dan-asumsi` urutan 2→3, `anova-dua-arah` 3→4 |
| `variasi-determinasi-dan-diagnostik` (13.2 lama) | **Dipertahankan sebagai 13.2**; diagnostik dipindah ke `diagnostik-regresi` (13.3) | `diagnostik-regresi` | Rute lama tetap hidup; `inferensi-slope-dan-korelasi` urutan 3→4 |
| Slug Bab 1, 2, 9, 10 (18 file) | Semua dipertahankan | — | Tidak ada perubahan rute |

Perubahan prasyarat frontmatter yang wajib menyertai (dari Fase 2): 3.1 menunjuk ujung Bab 2 (bukan 2.1); 4.x menunjuk 1.2+2.4 (bukan 3.3); 9.1 menunjuk 8.1+7.3 (bukan 7.3 saja); 7.3 prasyarat kini nyata; semua subbab hasil pecahan menunjuk pendahulunya dalam bab.

### 4.3 Rencana bank soal YAML

Aturan produksi (docs/05): hanya `pg`/`benar-salah`/`isian` numerik + `toleransi` + `hitungan: true`; `uraian` dilarang untuk soal baru. Pola proyek: 6 soal/subbab (pg t1, benar-salah t1, isian t2, pg t2, isian t3, benar-salah t3), ≥15/bab.

| File YAML | Keadaan kini (Fase 2) | Rencana |
|---|---|---|
| `01-pendahuluan.yaml` (21 soal) | **ROMBAK TOTAL** — 17 uraian; `msp-01-01-002` tanpa `toleransi` | Konversi 17 uraian → pg/benar-salah/isian (konsep Bab 1 cocok pg/benar-salah; hitungan rataan sederhana → isian). Target 24 soal (6×4). Kunci hitungan lama dipertahankan (sudah terverifikasi) |
| `02-penyajian-data.yaml` (29 soal) | REVISI MINOR — 5 uraian di 2.1; 4 pembahasan cacat KaTeX literal `\n`+`\\begin` (baris 718/780/902/968) | Konversi 5 uraian 2.1 → pola baku (+1 soal agar 6); perbaiki 4 pembahasan (ganti literal `\n` dengan baris nyata, `\\begin{aligned}` → `\begin{aligned}`) |
| `03-ukuran-deskriptif.yaml` (28 soal) | REVISI MINOR — duplikat `msp-03-04-003` = `msp-03-01-003` | Ganti duplikat dengan soal pencilan baru; tambah 6 soal 3.6; distribusikan ulang soal 3.1 lama ke 3.1/3.2 baru. Target 36 |
| `04-peluang-dasar.yaml` (15 soal) | LOLOS (tepat ambang) | Distribusikan 15 soal lama ke 4.1–4.4 sesuai topik; tambah 15 soal baru (termasuk 6 untuk 4.5 praktikum). Target 30 |
| `05-sebaran-diskret.yaml` | **Tidak ada** | Buat baru: 30 soal (6×5). Wajib soal gaya UTS: portofolio (5.2), binomial e-commerce (5.3), Poisson helpdesk (5.4), hipergeometrik+FKT farmasi (5.5) dari blueprint §4 |
| `06-sebaran-kontinu.yaml` | **Tidak ada** | Buat baru: 24 soal (6×4). Wajib: invers normal garansi LED (6.1), baca QQ-Plot (6.2), seragam server (6.3), eksponensial server (6.4) dari blueprint §4 |
| `07-penarikan-sampel.yaml` (5 soal) | **ROMBAK TOTAL** — <15; 1 uraian; 4 soal tanpa `hitungan`; `gratis: true` warisan | Tulis ulang bersama rombak 7.3: 24 soal (6×4), semua auto-verifiable, `gratis: false`, field `hitungan` lengkap |
| `08-selang-kepercayaan.yaml` (12 soal) | REVISI MINOR — <15 | Distribusikan 12 soal lama ke 8.1–8.5; tambah 24 soal baru (termasuk 6 untuk 8.6 audit). Target 36 |
| `09-uji-hipotesis-satu-sampel.yaml` (21 soal) | REVISI MINOR — 2 uraian di 9.1; 9.1/9.3/9.4 hanya 5 soal | Konversi 2 uraian; tambah 3 soal (1 per subbab 9.1/9.3/9.4). Target 24 |
| `10-uji-dua-sampel.yaml` (30 soal) | LOLOS | 30 soal lama tidak diubah; tambah 12 soal baru untuk 10.6/10.7 Chi-Square (6+6). Target 42 |
| `11-analisis-ragam.yaml` (18 soal) | LOLOS | Tambah 6 soal 11.1. Target 24 |
| `13-regresi-linear-sederhana.yaml` (18 soal) | LOLOS | Tambah 6 soal 13.3; distribusikan soal diagnostik lama dari 13.2. Target 24 |

Total soal final: 348 (dari 197). Tidak ada file `12-uji-chi-square.yaml` — soal Chi-Square masuk ke `10-uji-dua-sampel.yaml`. Setiap soal baru wajib: kunci dikunci skrip verify subbabnya, pengecoh berbasis jebakan konsep, pembahasan langkah lengkap (docs/04 §3).

---

---

## BAGIAN 5 — Risk & Gap Register
| ID | Risiko / Gap | Bukti | Dampak | Mitigasi yang direncanakan | Keputusan yang dibutuhkan |
|---|---|---|---|---|---|
| R-1 | **Bab 5 & 6 tanpa sumber dosen berisi — DITUTUP (2026-12-05).** Pemilik menambahkan deck asli `Chapter 5.pdf` (48 hlm) & `Chapter 6.pdf` (41 hlm) ke `research/msp/sumber/` (commit `8fa5832`); keduanya dibaca 100% dan TERBACA PENUH (BAGIAN 1 §1G #85–#86) | Fase 1 §5.1; Fase 2 temuan fatal #1; revisi 2026-12-05 | Risiko lama (9 subbab inti UTS tidak dapat dibuktikan terhadap deck dosen) **gugur**: seluruh topik — Binomial, Poisson, Hipergeometrik+FKT, Normal/Z/invers, QQ-Plot, Seragam, Eksponensial, kovariansi-portofolio — terkonfirmasi ada di deck dengan definisi, rumus, dan contoh. Sisa catatan kecil: (a) koefisien korelasi ρXY tidak tampil di deck Bab 5 → pada 5.2 diturunkan dari kovarians dan dilabeli turunan; (b) dua salah cetak deck (σY 193,21 di Ch5 hlm 21; label σ=10 di Ch6 hlm 20) wajib tidak disalin | Pemetaan BAGIAN 3 diperbarui ke halaman deck asli; arsip sekunder judul slide kini hanya rujukan sekunder; penulisan B-6…B-8 memakai deck sebagai sumber primer | **Sudah terpenuhi 2026-12-05** — tidak butuh keputusan lagi |
| R-2 | **Chi-Square: topik ADA, sumber dosen belum ada.** Blueprint §2.2 mencantumkannya sebagai fokus UAS; pemilik memutuskan (2026-12-05) topik ini dianggap ada dalam cakupan UAS, tetapi tidak ada Chapter 12/deck chi-square di repo | Fase 1 §5.3; Fase 2 §7; keputusan pemilik 2026-12-05 | Topik wajib ditulis (10.6/10.7 Bab 10) tetapi tidak dapat dibuktikan terhadap deck dosen; risiko notasi/urutan contoh menyimpang dari kelas | Tempatkan sebagai subbab Bab 10 (§3.2); susun dari blueprint §2.2 + pola uji proporsi 9.4/10.4 + tabel kontingensi 2.4; labeli jujur di coverage "disusun dari blueprint, sumber dosen belum ditemukan" sampai deck diperoleh | **Pemilik:** sediakan sumber dosen chi-square (deck/slide/RPS) bila ada; bila tidak, terima label jujur di coverage |
| R-3 | **Bab 12 celah silabus — DITUTUP (keputusan pemilik 2026-12-05).** Pemilik memutuskan Bab 12 tidak ada dan tidak keluar di UAS; lompatan nomor 11→13 adalah final | Fase 1 §3 (Bab 12 KOSONG); outline Bab 12; keputusan pemilik 2026-12-05 | Tidak ada lagi risiko topik hilang karena Bab 12; nomor bab tetap melompat (sesuai urutan Levine) | Tidak ada tindakan: jangan daftarkan Bab 12 di config, jangan renumber Bab 13 (akan memutus semua rute Bab 13) | **Sudah diputuskan 2026-12-05** — tidak butuh keputusan lagi |
| R-4 | **Foto papan tulis tak terbaca** (`materi dan pengerjaan soal.pdf`, 7 hlm, 0 karakter teks; ekstrak hanya header) | Fase 1 §4; Fase 2 temuan #8 (sitasi 10.3 tak terverifikasi) | Angka/notasi papan untuk Bab 8 & 10 tidak dapat diverifikasi; 1 sitasi frontmatter (10.3 hlm. 5) tidak sah sebagai bukti | Render 150–200 dpi + baca visual saat batch Bab 8/10 menyentuh subbab terkait; hapus/ganti sitasi 10.3; tandai PERLU_CEK di coverage untuk angka papan yang buram | Pemilik: foto resolusi penuh bila ada; selain itu terima label PERLU_CEK |
| R-5 | **Biner praktikum Bab 4 & 5 hilang** (hanya ekstrak `lembar-*.md` tersisa) | Fase 1 §4 | Rumus Excel hidup (RANDBETWEEN/RAND) tidak bisa diverifikasi ulang dari biner; subbab 4.5 & contoh Excel Bab 5 bersandar ekstrak | Rekonstruksi lembar dari ekstrak + verifikasi Python dengan seed tetap; labeli sebagai rekonstruksi | Pemilik: cari XLSX praktikum asli bila masih ada |
| R-6 | **Dua keluarga notasi** Levine (Inggris, π/p) vs UNPAD (Indonesia, p0/p̂) berdampingan di Bab 8–10 — **DISESUAIKAN (keputusan pemilik 2026-12-05): notasi proporsi dikunci ke π** | Fase 1 §2; Fase 2 §2 (9.4 menjembatani eksplisit); keputusan pemilik 2026-12-05 | Risiko lama (inkonsistensi antar-bab; kebingungan notasi di ujian) kini terkelola oleh keputusan: proporsi populasi = **π** (dosen/Levine), bukan p/p0. Sisa risiko: MDX lama 9.4 memakai π0+p̂ (campuran) dan slide UNPAD tetap memakai p0/p̂ — mahasiswa yang membaca slide UNPAD perlu jembatan baca | Standar portal terkunci (BAGIAN 4): π proporsi populasi, p proporsi sampel (Levine); p̂/p0 UNPAD hanya disebut sebagai jembatan baca sekali per subbab proporsi (pola 9.4); penyelarasan MDX lama pada batch retrofit (B-13); Bab 5/6 baru mengikuti deck Levine (binomial **p** = peluang sukses tetap p — konteks berbeda; π di Ch6 hanya konstanta 3,14159) | **Sudah diputuskan 2026-12-05** — tidak butuh keputusan lagi |
| R-7 | **Tipe ujian config hanya `pra-uts \| uas`** — tag Fondasi UAS blueprint tidak dapat dinyatakan — **DITUTUP (disetujui pemilik 2026-12-05)** | Fase 2 §7.4; `ExamScope` di curriculum.ts; keputusan pemilik 2026-12-05 | Risiko lama (Bab 7 tercatat pra-uts padahal fondasi UAS; filter/label UAS tidak akurat) gugur setelah implementasi C-4 pada B-1 | Perubahan C-4 **disetujui**: tambah `'fondasi-uas'` + sesuaikan label/filter UAS; Bab 7 diubah ke `'fondasi-uas'`; fallback narasi tidak lagi diperlukan | **Sudah diputuskan 2026-12-05** — tidak butuh keputusan lagi |
| R-8 | **Sumber tunggal Bab 13** (hanya Chapter13 fix.ppt, tanpa PDF pembanding) + inkonsistensi satuan m² vs kaki² — **bagian satuan DITUTUP (keputusan pemilik 2026-12-05: square feet)** | Fase 1 §3; Fase 2 13.1; keputusan pemilik 2026-12-05 | Risiko satuan gugur: satuan data rumah dikunci **square feet** agar 100% konsisten dengan tabel slide-15 & prediksi slide-22. Sisa risiko: sumber tunggal (kesalahan slide lain tidak terdeteksi silang) | Satuan square feet dipakai di seluruh materi Bab 13; materi **wajib memuat catatan singkat** bahwa slide-14 sempat salah ketik satuan tetapi seluruh data & hitungan resmi mengikuti square feet (BAGIAN 3 baris 13.1; DoD B-16/B-17); verifikasi angka dari data mentah (sudah cocok di Fase 2) | **Satuan: sudah diputuskan 2026-12-05.** Sumber tunggal: tidak butuh keputusan (diterima + verifikasi data mentah) |
| R-9 | **Klaster Kelompok 6 (±16 file, termasuk PDF 26 MB)** adalah turunan mahasiswa, bukan sumber dosen; modul/cheatsheet-nya sirkular bila dijadikan acuan | Fase 1 §1B/§5.6 | Risiko salah kutip sebagai "sumber dosen"; ukuran repo membengkak | Tandai di coverage sebagai BUKAN sumber; jangan pakai untuk membuktikan isi; (penghapusan file di luar cakupan audit — keputusan pemilik) | Pemilik: putuskan file klaster dipindah/dihapus dari `research/msp/` |
| R-10 | **10 file template Canva + 2 gambar tak terkait** di `research/msp/sumber/` | Fase 1 §1D | Mengotori inventaris; risiko salah ambil | Sama seperti R-9: tandai bukan sumber | Pemilik: bersihkan folder sumber |
| R-11 | **Risiko teknis build/memori:** webpack build OOM-killed berulang di VM (heap 3072); aset gambar bertambah ±25 PNG baru dari rencana ini | Catatan operasional proyek (build Turbopack lolos) | Batch dengan banyak gambar baru berisiko build gagal di VM; ukuran aset berbayar membesar | Standar batch: build Turbopack heap 3072; PNG editorial dioptimasi (lebar ≤1200px, tanpa base64 — docs/04 §6); cek ukuran folder aset per batch | — |
| R-12 | **`coverage.md` basi** (seksi Chapter 3 masih BELUM padahal MDX terbit; total 561/194/100 tak terverifikasi) | Fase 2 temuan #10 | Bukti cakupan tidak dapat dipercaya; batch berikutnya bisa salah menilai sisa pekerjaan | Setiap batch memperbarui baris coverage subbabnya + verifikasi ulang baris terkait; batch terakhir melakukan audit coverage penuh | — |
| R-13 | **Rute lama putus pada pemecahan `ukuran-pemusatan-dan-letak`** | §4.2 | Tautan/bookmark lama ke halaman itu 404 | Redirect/alias bila Fumadocs mendukung; selain itu terima + umumkan di PROGRESS | — |
| R-14 | **Data UAS 2025 sebagian tak lengkap:** Soal 3 cacah kasus tak tercetak (portal memakai X=76 berlabel); Soal 1c/2a/2b dulu tak ditemukan sebagai ekstrak (kini xlsx ada, solusi 1a–1d terbit) | Fase 2 9.4, 8.1 | Contoh UAS tidak 100% otentik untuk Soal 3 | Pertahankan label ilustratif; baca ulang xlsx saat batch Bab 9/11 untuk melengkapi | Pemilik: naskah UAS 2025 lengkap bila ada |
| R-15 | **Tautan render `sources/` menggantung** di 847 file ekstrak (folder `sources/` tidak ada) | Fase 1 §1F/§4 | Gambar slide dosen tidak tersedia untuk dicek visual (tabel/rumus yang rusak di ekstrak teks) | Baca PDF/PPT asli di `pdf-asli/` + render sendiri saat batch membutuhkan (pola pdftoppm Fase 1) | — |

---

---

## BAGIAN 6 — Peta Eksekusi Bertahap (Batch Plan)
Aturan batch: maksimal 3–4 subbab per batch; urutan fondasi (0%) → UAS (100%); satu branch per batch dari `main` terbaru; commit lokal per subbab; bundle per batch (pola proyek). **Definition of Done (DoD) standar setiap batch** (berlaku untuk semua batch di bawah, ditambah butir khusus per batch):

- [ ] Setiap subbab: 10 bagian MDX lengkap (docs/04 §2), tag posisi bab blueprint §3, minimal 1–2 latihan Bagian I + 1–2 Bagian II berkunci tuntas di MDX.
- [ ] Setiap contoh/latihan: angka dikunci skrip `scripts/verify/msp/<bab>_<slug>.py`, exit 0.
- [ ] Bank soal: pola 6/subbab auto-verifiable (tanpa `uraian` baru), pembahasan lengkap.
- [ ] `npm run lint:materi` lolos, `npm run validate:soal` lolos untuk bab terkait, `npm run lint` lolos.
- [ ] Build Turbopack heap 3072 exit 0; cek halaman 200/307/401.
- [ ] Coverage baris subbab terkait diperbarui (SELESAI/PERLU_CEK jujur); `docs/PROGRESS.md` diperbarui.
- [ ] `AUTOPILOT_QUEUE.md` tidak disentuh; hanya folder bab batch yang diubah; bundle dibuat & terverifikasi.

| Batch | Branch usulan | Subbab (aksi) | Prasyarat batch | DoD khusus batch |
|---|---|---|---|---|
| **B-1 Fondasi skema & Bab 1 retrofit** | `msp-final-b1-skema-bab1` | C-4/C-6 config (ExamScope `fondasi-uas`); 1.1, 1.2, 1.3, 1.4 (REVISI MINOR: tag + Bagian I/II); YAML Bab 1 rombak (konversi 17 uraian) | ~~Persetujuan pemilik atas C-4~~ — **sudah disetujui 2026-12-05** (R-7 ditutup); tidak ada prasyarat keputusan tersisa | `validate:soal` Bab 1 tanpa uraian; tag tampil di sidebar |
| **B-2 Bab 2 YAML** | `msp-final-b2-bab2-yaml` | 2.1 YAML konversi 5 uraian (+1 soal); perbaiki 4 pembahasan KaTeX (2.4/2.5); MDX tidak diubah | B-1 (skema tag) tidak wajib | 0 uraian Bab 2; render pembahasan bersih |
| **B-3 Bab 3 pecah I** | `msp-final-b3-bab3a` | 3.1 `ukuran-pemusatan` + 3.2 `ukuran-letak` (pecah), 3.3 (urutan 3) | — | Redirect/alias slug lama `ukuran-pemusatan-dan-letak` diputuskan; prasyarat antar-file diperbarui |
| **B-4 Bab 3 pecah II + 3.6** | `msp-final-b4-bab3b` | 3.4 (urutan 4), 3.5 (urutan 5), 3.6 `hubungan-dua-variabel-dan-etika` (BUAT BARU) | B-3 | Duplikat soal `msp-03-04-003` diganti; Bab 3 = 36 soal |
| **B-5 Bab 4 pecah** | `msp-final-b5-bab4` | 4.1, 4.2, 4.3 (pecah), 4.4 (slug lama) | — | 15 soal lama terdistribusi; prasyarat 4.1 = 1.2+2.4 |
| **B-6 Bab 4 praktikum + Bab 5 awal** | `msp-final-b6-bab45a` | 4.5 `praktikum-peluang-dasar` (BUAT BARU), 5.1, 5.2 (BUAT BARU) | B-5; R-5 (rekonstruksi praktikum) | Sumber Bab 5 = deck asli `Chapter 5.pdf` hlm 1–21 (R-1 ditutup 2026-12-05); korelasi ρXY dilabeli turunan; Bagian II portofolio blueprint terpenuhi |
| **B-7 Bab 5 lanjut** | `msp-final-b7-bab5b` | 5.3, 5.4, 5.5 (BUAT BARU) | B-6 | Bagian I perbandingan 3 sebaran (5.5); FKT dilatih; Bab 5 = 30 soal |
| **B-8 Bab 6** | `msp-final-b8-bab6` | 6.1, 6.2, 6.3, 6.4 (BUAT BARU) | B-6 (5.1) | Manipulasi luas/simetri manual + invers normal (6.1); QQ-Plot 3 pola (6.2); Bab 6 = 24 soal |
| **B-9 Bab 7 fondasi** | `msp-final-b9-bab7a` | 7.1, 7.2 (BUAT BARU), 7.4 (BUAT BARU) | B-8 (6.1), B-7 (5.3) | Prasyarat 7.3 kini nyata; tag Fondasi Wajib UAS |
| **B-10 Bab 7 rombak TLP** | `msp-final-b10-bab7b` | 7.3 (ROMBAK TOTAL) + YAML Bab 7 rombak total | B-9 | 2 PNG baru prefix benar (0 gambar 404); `gratis: false`; Bab 7 = 24 soal |
| **B-11 Bab 8 pecah** | `msp-final-b11-bab8a` | 8.1, 8.2, 8.3 (pecah), 8.4 (slug lama) | B-10 | Tautan prasyarat slug telanjang diperbaiki; foto papan dibaca visual |
| **B-12 Bab 8 lanjut + Bab 9 retrofit** | `msp-final-b12-bab8b9` | 8.5 (pecah), 8.6 (BUAT BARU), 9.1 (prasyarat+konversi uraian), 9.2 (retrofit) | B-11 | Bab 8 = 36 soal; review Tabel Z di 9.2 |
| **B-13 Bab 9–10 retrofit** | `msp-final-b13-bab9b10` | 9.3, 9.4 (retrofit + KamusSimbol), 10.1, 10.2 (retrofit + KamusSimbol) | B-12 | Bab 9 = 24 soal; jembatan notasi diperluas |
| **B-14 Bab 10–11** | `msp-final-b14-bab10b11` | 10.3 (hapus sitasi tak terverifikasi), 10.4, 10.5 (retrofit), 11.1 (pecah) | B-13 | Sitasi 10.3 bersih; Bab 10 YAML tidak berubah |
| **B-15 Bab 10 Chi-Square** | `msp-final-b15-bab10chi` | 10.6, 10.7 (BUAT BARU) + `uasTopics` Bab 10 (C-3) | B-14 (10.4), B-12 (9.1); R-2 (sumber dosen bila tersedia; bila tidak, label jujur di coverage) | Bab 10 = 42 soal; syarat frekuensi harapan ≥5 ditegaskan; beda independensi vs homogenitas |
| **B-16 Bab 11–13 pecah** | `msp-final-b16-bab11b13` | 11.2, 11.3, 11.4 (urutan+retrofit), 13.1 (retrofit) | B-14 | Bab 11 = 24 soal; 13.1 memakai satuan **square feet** + catatan singkat salah ketik satuan slide-14 (keputusan pemilik 2026-12-05) |
| **B-17 Bab 13 pecah + penutup** | `msp-final-b17-bab13b` | 13.2, 13.3 (pecah), 13.4 (urutan+retrofit); audit coverage penuh; `uasTopics` Bab 13 (C-5) | B-16 | Bab 13 = 24 soal; seluruh materi Bab 13 konsisten square feet + catatan salah ketik slide-14 terverifikasi ada; coverage 100% terverifikasi ulang; total 348 soal |

Total: 17 batch wajib, tanpa batch bersyarat (batch Bab 12 bersyarat pada rancangan awal gugur oleh keputusan pemilik 2026-12-05; subbab Chi-Square dikerjakan pada B-15). Urutan dapat diparalelkan per bab yang tidak berurutan prasyaratnya (mis. B-3/B-5 bersamaan di akun berbeda dengan branch terpisah), tetapi **B-6→B-7→B-8→B-9→B-10 adalah rantai keras** (5.1→6.1→7.2→7.3) dan retrofit blueprint Bab 8–13 (B-11…B-17) sebaiknya sesudah fondasi selesai agar review Tabel Z/kovariansi bisa menunjuk subbab fondasi yang sudah ada.

---

### Konfirmasi kepatuhan Fase 3

- Branch `plan-master-msp` @ `dff4a36`, tree bersih di awal fase; **nol file repo diubah/ditambah/dihapus** selama fase ini (verifikasi akhir `git status --short` kosong — lihat laporan).
- Output fase ini hanya `/tmp/audit-msp/03-desain-kurikulum.md`. Tidak ada commit/bundle/push. `AUTOPILOT_QUEUE.md` tidak dibaca.
- Perakitan `docs/MASTER_PLAN_MSP.md` adalah Fase 4 (tidak dikerjakan di sini).

---

## Lampiran A — Cara Memverifikasi Ulang Temuan

Seluruh temuan dokumen ini dapat diperiksa ulang dari repo dengan alat/perintah berikut (persis yang dipakai pada Fase 1–2):

**Inventaris sumber (Fase 1):**

- PDF: `pdfinfo <file>` (jumlah halaman/metadata), `pdftotext <file> -` (ekstrak teks; 0 karakter = scan/gambar), `pdftoppm -png <file> <prefix>` (render untuk dibaca visual).
- PPT/PPTX: `soffice --headless --convert-to pdf <file>` lalu `pdftotext` pada hasil konversi (menghitung slide + mengekstrak teks).
- XLSX: Python `openpyxl` (daftar lembar, dimensi, isi sel/rumus). DOCX: Python `python-docx` (paragraf + tabel).
- Duplikat biner: `md5sum` atas seluruh berkas biner di `research/msp/sumber/pdf-asli/`.
- Keterbacaan ekstrak: hitung karakter isi per file `hlm-*.md`/`slide-*.md` (ambang < 250 karakter = judul saja) dan cek keberadaan folder `sources/` di root repo.

**Audit konten (Fase 2):**

- Jalankan seluruh skrip verifikasi: `python3 scripts/verify/msp/*.py` — hasil audit: 32/32 exit 0.
- Hitung ulang independen angka kritis dengan Python/scipy (skrip kerja audit `/tmp/audit-msp/recalc.py`, keluaran `/tmp/audit-msp/recalc-out.txt`) — hasil audit: 119/119 cocok.
- Cek silang programatik: setiap `hasil` contoh MDX harus muncul pada output skrip terkait — hasil audit: 118 contoh, 0 mismatch. Berkas kerja: `/tmp/audit-msp/mdx-meta.txt`, `/tmp/audit-msp/verify-run.txt`, `/tmp/audit-msp/yaml-audit.py`, `/tmp/audit-msp/asset-check.py`.
- Lint & validasi proyek: `npm run lint:materi` (hasil audit: 58 materi lolos, semua matkul, exit 0), `npm run validate:soal` (hasil audit: hanya Bab 7 dan Bab 8 MSP ditandai < 15 soal).
- Build: `NODE_OPTIONS=--max-old-space-size=3072 npx next build` (Turbopack; build webpack berulang kali OOM-killed di VM pada heap 3072).

Catatan: berkas kerja audit berada di `/tmp/audit-msp/` dan tidak di-commit ke repo (`/tmp` bersifat sementara). Perintah di atas dapat dijalankan ulang kapan pun dari repo untuk mereproduksi temuan.

## Lampiran B — Keputusan yang Dibutuhkan Pemilik

Keputusan berikut menghalangi atau memengaruhi batch eksekusi (rujukan: Risk Register BAGIAN 5):

1. **Deck asli Bab 5 & 6 (R-1) — [SUDAH DIPUTUSKAN/TERPENUHI 2026-12-05].** Pemilik menambahkan `Chapter 5.pdf` (48 hlm) & `Chapter 6.pdf` (41 hlm) ke `research/msp/sumber/` (commit `8fa5832`); keduanya dibaca 100% dan TERBACA PENUH (BAGIAN 1 §1G). Pemetaan 9 subbab Bab 5/6 di BAGIAN 3 sudah diperbarui ke halaman deck asli; R-1 ditutup. Yang tersisa dari butir ini hanya catatan turunan: koefisien korelasi ρXY tidak ada di deck Bab 5 (diturunkan dari kovarians pada 5.2, dilabeli).
2. **Status Bab 12 & Chi-Square (R-2, R-3) — [SUDAH DIPUTUSKAN 2026-12-05].** Pemilik memutuskan: Bab 12 tidak ada dan tidak keluar di UAS (R-3 ditutup; Bab 12 tidak didaftarkan di `curriculum.ts`); topik Chi-Square dianggap ada dalam cakupan UAS dan ditempatkan sebagai subbab Bab 10 (10.6/10.7, Batch B-15). Yang masih terbuka dari butir ini hanya penyediaan sumber dosen chi-square (R-2).
3. **Perluasan tipe `ExamScope` (R-7 / perubahan C-4) — [SUDAH DIPUTUSKAN 2026-12-05].** Pemilik menyetujui penambahan `'fondasi-uas'` pada `src/config/curriculum.ts` (terutama untuk Bab 7, plus penyesuaian label/filter UAS). Perubahan C-4 BAGIAN 4 berstatus disetujui dan dikerjakan pada B-1; fallback narasi tidak lagi diperlukan.
4. **Notasi proporsi dosen (R-6) — [SUDAH DIPUTUSKAN 2026-12-05].** Pemilik mengunci notasi proporsi ke **π** mengikuti dosen/Levine, bukan p/p0 gaya UNPAD. Portal memakai π (proporsi populasi) + p (proporsi sampel) sebagai notasi utama; p̂/p0 hanya disebut sebagai jembatan baca slide UNPAD (lihat keputusan notasi di BAGIAN 4).
5. **Satuan data rumah Bab 13 (R-8) — [SUDAH DIPUTUSKAN 2026-12-05].** Pemilik memutuskan satuan tetap **square feet** agar 100% konsisten dengan tabel data slide-15 dan perhitungan prediksi slide-22. Materi Bab 13 wajib memuat catatan singkat bahwa slide-14 sempat salah ketik satuan, tetapi seluruh data dan hitungan resmi mengikuti square feet (kewajiban dicatat di BAGIAN 3 baris 13.1 & BAGIAN 6 B-16/B-17; bagian satuan Risk R-8 ditutup).
6. **Berkas sumber yang hilang (R-4, R-5, R-14).** Foto papan resolusi penuh untuk `materi dan pengerjaan soal.pdf` (7 hlm), biner XLSX praktikum Bab 4 & 5, dan naskah UAS 2025 lengkap (cacah kasus Soal 3) — bila masih ada.
7. **Pembersihan `research/msp/` (R-9, R-10).** Putuskan nasib klaster Kelompok 6 (±16 file, termasuk PDF 26 MB) dan 10 file template Canva + 2 gambar tak terkait: dipindah/dihapus atau dibiarkan dengan label "bukan sumber".
8. **Angka final total subbab.** Angka "53" Fase 3 tidak cocok dengan penjumlahan tabelnya (56); revisi 2026-12-05 memakai **58** (penjumlahan tabel termasuk +2 subbab Chi-Square Bab 10). Konfirmasi akhir tetap dilakukan saat batch pemecahan pertama (B-3) dijalankan, sesuai catatan ketidakcocokan di awal dokumen ini.
