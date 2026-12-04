# 07 — Inventaris Sumber

Root Kalkulus, Aljabar Linier, dan MSP adalah D:/belajar/. Root praktikum msp adalah C:/Users/andra/Downloads/. Folder-folder ini READ-ONLY. Salin/render ke `portal-belajar/sources/` kalau perlu diproses.

## Prioritas sumber
1. **Primer**: materi dosen (PDF/PPT), foto papan tulis, soal PR/kuis/UTS asli.
2. **Sekunder**: hasil kerja agent sebelumnya (HTML, JSON, skrip Python). Boleh dipakai untuk mempercepat (soal, verifikasi, teks yang sudah diekstrak), tetapi setiap isinya harus dicek ulang terhadap sumber primer dan TIDAK boleh menentukan kedalaman materi.

## Kalkulus I — `kalkulus\`
- Primer: `materi 1.pdf` (14 MB), `materi 2.pdf`, `materi dan latsol baru.pdf`, `WhatsApp Image 2026-11-18 at 10.15.15.pdf`, `WhatsApp Image 2026-11-18 at 14.20.48.pdf` (dua file terakhir berisi foto, jadi wajib dibaca sebagai gambar).
- Arsip UTS & UAS asli: `Soal_UTS_Kalkulus_I_Statistika_Equation.pdf` (batas UTS Bab 1–5), `UAS KALKULUS 1 2024 (BU JULITA).jpg`, `UAS KALKULUS 1 2025.jpg` (fokus Bab 6–8: turunan transenden/invers, integral substitusi, limit $e$, luas, dan volume benda putar).
- Sekunder: `index.html` ("Titik Temu", versi terbaru 25/11/2026), `kalkulusss.html` (versi lama), `tmp\pdfs\*.jpg` (render halaman), `tmp\AUDIT-2026-11-11.md`, `tmp\AUDIT-2026-11-12.md`, `tmp\check-calculus.py`.

## Aljabar Linier — `aljabar linier\`
- Primer (per pertemuan): `14102026.pdf`, `21102026 .pdf` (perhatikan ada spasi di nama file), `04112026.pdf`, `11112026.pdf`, `P13. Transformasi linear.pdf`, `materi tambahan.pdf`, `materi dan bahas kuis tahun lalu.pdf`, `ilovepdf_merged (10).pdf` (17,8 MB; cek isinya, kemungkinan gabungan materi), `CATATAN PR.docx`.
- Arsip lanjutan & UAS asli (wajib masuk jalur UAS Bab 2–7): `02122026.pdf` (28 hlm foto papan nilai eigen, multiplisitas aljabar/geometri, diagonalisasi $D=P^{-1}AP$, dan remedial UAS) dan `UAS ALIN 2025 (BU ANIT).jpg` (ruang hasil kali dalam, basis ortogonal/ortonormal & Gram–Schmidt, transformasi linear $\operatorname{Ker}(T)$/$R(T)$, serta nilai eigen & diagonalisasi).
- Sekunder: `index.html` / `Aljabar_Linier_2026.html` (fokus Kuis II pertemuan 8 & 9), `src\data_part1.py`, `src\data_part2_p8.py`, `src\data_part3_p9.py`, `src\data_part4_p13.py`, `src\data_quiz2.py`, `src\data_extra.py`, `src\data_hvs.py`, `src\data_sources.py`, `src\math_engine.py`, `materi_final.json`, `verifikasi\` (hasil pemeriksaan + `materi_tambahan_teks.txt`), `tests\test_math.py`, dan PDF cetak (`Cetak_*.pdf`, `PR_*.pdf`, `Lembar_Latihan_FINAL.pdf`, `Buku_Aljabar_Linier_FINAL.pdf`).

## MSP — `MSP\` dan `praktikum msp\`
- Primer: `Chapter 1 (1).pdf`, `Chapter 2 (1).pdf`, `Chapter 3.pdf`, `Chapter 4.pdf`, `Chapter 7 (1)_merged.pdf`, `Chapter 9.pdf`, `Chapter 10.pdf`, `Chapter 11.pdf`, `Chapter07.ppt`, `Chapter08.ppt`, `Chapter09.ppt`, `Chapter10.ppt`, `Chapter11.ppt`, `Chapter13 fix.ppt`, `Pendugaan parameter.ppt`, `Pengujian Hipotesis.pptx`, `materi dan pengerjaan soal.pdf`, `latihan Soal Chapter5 sebaran Diskret (1).pdf/.docx`, `LATIHAN SOAL CHAPTER 6 (1).pdf/.docx`, `CHAPTER 11 JUNA MANTAP.xlsx`, serta arsip **`UAS MSP 2025.xlsx`** (Soal 1a–1d Bab 8–10, Soal 2a–2b Bab 11 ANOVA & Tukey–Kramer, Soal 3 Bab 9 proporsi — **PERLU_CEK**: pada sheet `Soal 3`, jumlah dari 200 wanita hamil yang mengalami sakit kepala tidak tertulis di berkas Excel). Praktikum: `praktikum msp\Praktikum 2_Chapter 4_MSP.xlsx`, `praktikum msp\Praktikum 2_Latihan Soal Chapter 5_MSP.xlsx`.
- PDF gabungan mencakup Bab 7 (hlm. 1-37) dan Bab 8 (hlm. 38-81). Chapter08.ppt merupakan versi presentasi. Bab 5 dan 6 memiliki latihan primer serta salinan slide sekunder. Bab 12 belum ditemukan dalam inventaris primer. Cocokkan batas cakupan semester dengan RPS bila tersedia.
- Sekunder: `MSP_Chapter_5_9_FINAL.html` (25,5 MB, Ch 5–13), `MSP_UTS_Final_Revisi_TabelZ_Grafik.html`, `MSP_Chapter_7_8_*.html`, `07_Modul_Belajar_Lengkap_V10.html`, `Cheatsheet_Rumus_dan_QA_Kelompok6.html`, `src\v2\ch10\*.json`, `src\v2\ch11\*.json`, `src\v2\ch13\*.json`, `src\v2\data\base_latest.json`, `tmp\v2\new_decks_text.json`, `tmp\v2\data.json` (26 MB), `src\v2\data\slides_webp.json` (gambar slide dalam base64; bisa diekstrak menjadi file WebP), `output\pdf\MSP_*.pdf`, `infografis-msp\lembar_perhitungan_msp_bab_1_11.md`.
- Bukan materi kuliah (tugas kelompok/infografis/presentasi): file "Kampus Elite...", "Blue Modern...", "Teal Modern...", "Biru Kuning...", "Kuning dan Biru...", "Green Modern...", "Desain tanpa judul.pptx", dan folder `infografis-msp\PAKET_FINAL_MSP_2026`. Abaikan kecuali pemilik meminta.

## Alat ekstraksi
- PDF → teks & PNG: `pip install pymupdf` (`fitz`), render 150–200 dpi.
- `.pptx` → `python-pptx`. `.ppt` (format lama) → konversi ke PDF dengan LibreOffice (`soffice --headless --convert-to pdf`) kalau sudah terpasang. Kalau belum, tanyakan ke pemilik (boleh install LibreOffice) atau pakai teks yang sudah diekstrak di `MSP\tmp\...`.
- `.docx` → `python-docx`. `.xlsx` → `openpyxl` (baca juga rumus Excel-nya, bukan hanya nilainya).
- Hasil: `research/<matkul>/sumber/<nama-file>/hlm-XX.md` + `sources/<matkul>/<nama-file>/hlm-XX.png`.
