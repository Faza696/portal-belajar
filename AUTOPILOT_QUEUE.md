# Autonomous Production Queue — Portal Belajar (`Ruang Statistika`)

> **Aturan Eksekusi Otonom:**
> - Kerjakan **1 subbab terverifikasi per sesi** (ambil baris `[ ]` paling atas).
> - Wajib patuhi `AGENTS.md`, `SERAH_TERIMA.md`, dan skill `courseware-authoring`:
>   1. Render halaman PDF/PPTX sumber primer dari `~/sumber-dosen/Statistika/` (read-only!) ke `/home/azureuser/.hermes/cache/scratch/` via `.venv/bin/python` (`pymupdf` / `soffice --headless --convert-to pdf`) lalu periksa secara visual dengan `vision_analyze`.
>   2. Tulis skrip verifikasi Python di `scripts/verify/<matkul>/<bab>_<subbab>.py` (cetak JSON map `id -> hasil`, dan render grafik editorial ke `content/statistika/aset-berbayar/<matkul>/`, cek visual via `vision_analyze`).
>   3. Tulis MDX di `content/statistika/<matkul>/materi/<bab-slug>/<subbab-slug>.mdx` (pakai 10 heading standar `lint-materi.mjs`, gaya tutor sebaya anti-AI-slop, hindari `\$` di dalam `$...$` — tulis `\$` di luar math!).
>   4. Tambah **minimal 5 soal auto-verifiable** (`pg`, `benar-salah`, atau `isian` numerik ber-`toleransi` + `hitungan: true` — **DILARANG `uraian`**) ke `content/statistika/<matkul>/soal/<bab-slug>.yaml`.
>   5. Perbarui `content-audit/statistika/<matkul>/coverage.md` dan centang `[x]` pada baris ini di `AUTOPILOT_QUEUE.md`.
>   6. Jalankan verifikasi penuh berurutan:
>      `PATH="$PWD/.venv/bin:$PATH" npm run lint:materi && npm run lint && NODE_OPTIONS="--max-old-space-size=1536" SITE=umum npm run build && NODE_OPTIONS="--max-old-space-size=1536" SITE=statistika npm run build`
>   7. Stage hanya file terkait (JANGAN commit `preview-beranda.*`, `staging/`, `tsconfig.tsbuildinfo`, `.venv/`), lalu **`git commit` + `git push origin main`**.
>   8. Jika ada sumber primer yang hilang/tak terbaca, tandai `[BLOCKED: alasan]` di baris antrean dan lanjut ke baris `[ ]` berikutnya agar sesi tidak macet.

## Prioritas 1 — Fokus UAS: Metode Statistika Parametrik (MSP)

- [x] `msp` | `09-uji-hipotesis-satu-sampel` | `konsep-dan-prosedur-pengujian` (9.1) — Selesai
- [x] `msp` | `09-uji-hipotesis-satu-sampel` | `uji-z-satu-rataan` (9.2) — Selesai
- [x] `msp` | `09-uji-hipotesis-satu-sampel` | `uji-t-satu-rataan` (9.3) — Selesai (`d690cae`)
- [x] `msp` | `09-uji-hipotesis-satu-sampel` | `uji-satu-proporsi` (9.4) — Selesai (Bab 9 MSP 100% tuntas!)
- [ ] `msp` | `10-uji-dua-sampel` | `dua-rataan-ragam-diketahui` (10.1) | Sumber: `MSP/Chapter 10.pdf` hlm. 1–11, `MSP/Pengujian Hipotesis.pptx` slide 18–19 & 23
- [ ] `msp` | `10-uji-dua-sampel` | `dua-rataan-ragam-tidak-diketahui` (10.2) | Sumber: `MSP/Chapter 10.pdf` hlm. 12–21, `MSP/Pengujian Hipotesis.pptx` slide 20 & 24, `MSP/UAS MSP 2025.xlsx` Soal 1d
- [ ] `msp` | `10-uji-dua-sampel` | `data-berpasangan` (10.3) | Sumber: `MSP/Chapter 10.pdf` hlm. 22–33, `MSP/Pengujian Hipotesis.pptx` slide 22 & 25–26, `MSP/UAS MSP 2025.xlsx` Soal 1b–1c
- [ ] `msp` | `10-uji-dua-sampel` | `dua-proporsi-independen` (10.4) | Sumber: `MSP/Chapter 10.pdf` hlm. 34–42, `MSP/Pendugaan parameter.ppt` slide 29–33
- [ ] `msp` | `10-uji-dua-sampel` | `uji-kesamaan-ragam` (10.5) | Sumber: `MSP/Chapter 10.pdf` hlm. 43–53, `MSP/Pengujian Hipotesis.pptx` slide 21
- [ ] `msp` | `11-analisis-ragam` | `anova-satu-arah` (11.1–11.2) | Sumber: `MSP/Chapter 11.pdf` hlm. 1–28, `MSP/UAS MSP 2025.xlsx` Soal 2a
- [ ] `msp` | `11-analisis-ragam` | `uji-lanjut-tukey-dan-asumsi` (11.3) | Sumber: `MSP/Chapter 11.pdf` hlm. 29–34, `MSP/UAS MSP 2025.xlsx` Soal 2b, `MSP/CHAPTER 11 JUNA MANTAP.xlsx`
- [ ] `msp` | `11-analisis-ragam` | `anova-dua-arah` (11.4) | Sumber: `MSP/Chapter 11.pdf` hlm. 35–48
- [ ] `msp` | `13-regresi-linear-sederhana` | `model-dan-estimasi-ols` (13.1) | Sumber: `MSP/Chapter13 fix.ppt` slide 1–23
- [ ] `msp` | `13-regresi-linear-sederhana` | `variasi-determinasi-dan-diagnostik` (13.2–13.3) | Sumber: `MSP/Chapter13 fix.ppt` slide 24–47
- [ ] `msp` | `13-regresi-linear-sederhana` | `inferensi-slope-dan-korelasi` (13.4) | Sumber: `MSP/Chapter13 fix.ppt` slide 48–59
- [ ] `msp` | `08-selang-kepercayaan` | `selang-kepercayaan-rataan` (8.1–8.3) | Sumber: `MSP/Chapter 7 (1)_merged.pdf` hlm. 40–58, `MSP/Chapter08.ppt` slide 1–21, `MSP/UAS MSP 2025.xlsx` Soal 1c
- [ ] `msp` | `08-selang-kepercayaan` | `selang-proporsi-dan-ukuran-sampel` (8.4–8.5) | Sumber: `MSP/Chapter 7 (1)_merged.pdf` hlm. 59–70, `MSP/Chapter08.ppt` slide 22–33

## Prioritas 2 — Fokus UAS: Aljabar Linear

- [ ] `aljabar-linier` | `02-ruang-vektor` | `ruang-vektor-dan-aksioma` (2.1) | Sumber: `aljabar linier/P7  9-Ruang Vektor.pdf`, `aljabar linier/14102026.pdf`
- [ ] `aljabar-linier` | `02-ruang-vektor` | `subruang-vektor` (2.2) | Sumber: `aljabar linier/P7  9-Ruang Vektor.pdf`, `aljabar linier/21102026 .pdf`
- [x] `aljabar-linier` | `03-kombinasi-pembangun-dan-basis` | `kombinasi-linier` (3.1) — Selesai
- [ ] `aljabar-linier` | `03-kombinasi-pembangun-dan-basis` | `span-dan-kebebasan-linear` (3.2–3.3) | Sumber: `aljabar linier/P9. Basis dan Dimensi.pdf`, `aljabar linier/04112026.pdf`, `aljabar linier/KUIS 2 ALIN 2025 (BU ANIT).jpg`
- [ ] `aljabar-linier` | `03-kombinasi-pembangun-dan-basis` | `basis-dan-dimensi` (3.4) | Sumber: `aljabar linier/P9. Basis dan Dimensi.pdf`, `aljabar linier/11112026.pdf`
- [ ] `aljabar-linier` | `04-ruang-terkait-matriks` | `ruang-baris-kolom-dan-solusi` (4.1–4.2) | Sumber: `aljabar linier/P11. Ruang kolom, baris, dan ruang solusi..pdf`
- [ ] `aljabar-linier` | `05-transformasi-linear` | `transformasi-linear-kernel-range` (5.1–5.2) | Sumber: `aljabar linier/P13. Transformasi linear.pdf`, `aljabar linier/UAS ALIN 2025 (BU ANIT).jpg`
- [ ] `aljabar-linier` | `06-ruang-hasil-kali-dalam` | `hasil-kali-dalam-dan-gram-schmidt` (6.1) | Sumber: `aljabar linier/P12. Ruang Hasilkali Dalam.pdf`, `aljabar linier/UAS ALIN 2025 (BU ANIT).jpg`
- [ ] `aljabar-linier` | `07-nilai-eigen-dan-diagonalisasi` | `nilai-eigen-vektor-eigen-diagonalisasi` (7.1) | Sumber: `aljabar linier/P15. Nilai dan Vektor Eigen.pdf`, `aljabar linier/UAS ALIN 2025 (BU ANIT).jpg`

## Prioritas 3 — Fokus UAS: Kalkulus I

- [ ] `kalkulus` | `06-antiturunan-dan-integral-tentu` | `integral-tak-tentu-dan-substitusi` (6.1) | Sumber: `kalkulus/materi 2.pdf`, `kalkulus/UAS KALKULUS 1 2024 (BU JULITA).jpg`, `kalkulus/UAS KALKULUS 1 2025.jpg`
- [ ] `kalkulus` | `06-antiturunan-dan-integral-tentu` | `integral-tentu-riemann-dan-tdk` (6.2) | Sumber: `kalkulus/materi 2.pdf`, `kalkulus/materi dan latsol baru.pdf`
- [x] `kalkulus` | `07-aplikasi-integral` | `luas-antara-dua-kurva` (7.2) — Selesai
- [ ] `kalkulus` | `07-aplikasi-integral` | `volume-benda-putar` (7.3) | Sumber: `kalkulus/WhatsApp Image 2026-11-18 at 10.15.15.pdf`, `kalkulus/UAS KALKULUS 1 2024 (BU JULITA).jpg`, `kalkulus/UAS KALKULUS 1 2025.jpg`
- [ ] `kalkulus` | `08-fungsi-invers-dan-transenden` | `fungsi-invers-ln-dan-eksponensial` (8.1–8.3) | Sumber: `kalkulus/WhatsApp Image 2026-11-18 at 14.20.48.pdf`, `kalkulus/WhatsApp Image 2026-11-24 at 21.08.43.pdf`, `kalkulus/UAS KALKULUS 1 2025.jpg`
- [ ] `kalkulus` | `08-fungsi-invers-dan-transenden` | `logaritma-umum-dan-invers-trigonometri` (8.4–8.5) | Sumber: `kalkulus/WhatsApp Image 2026-11-25 at 14.40.35.pdf`, `kalkulus/UAS KALKULUS 1 2024 (BU JULITA).jpg`

## Prioritas 4 — Penuntasan Pra-UTS (MSP & Aljabar Linear)

- [ ] `msp` | `02-penyajian-data` | `data-numerik-dan-distribusi-frekuensi` (2.2) | Sumber: `MSP/Chapter 2 (1).pdf` hlm. 8–13
- [ ] `msp` | `02-penyajian-data` | `histogram-poligon-dan-ogive` (2.3) | Sumber: `MSP/Chapter 2 (1).pdf` hlm. 14–22
- [ ] `msp` | `03-ukuran-deskriptif` | `ukuran-pemusatan-dan-letak` (3.1–3.2) | Sumber: `MSP/Chapter 3.pdf` hlm. 1–20
- [ ] `msp` | `03-ukuran-deskriptif` | `ukuran-penyebaran-dan-bentuk` (3.3–3.5) | Sumber: `MSP/Chapter 3.pdf` hlm. 21–40
- [ ] `msp` | `04-peluang-dasar` | `peluang-dasar-dan-bayes` (4.1–4.4) | Sumber: `MSP/Chapter 4.pdf`
