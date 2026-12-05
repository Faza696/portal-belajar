# Rubrik Evaluasi & Standar Kualitas HTML MSP (Edisi Fundamental Tanpa Kompromi)

Dokumen ini menjadi acuan wajib setiap siklus audit, perbaikan, dan pembangunan ulang di folder `C:\Users\andra\Downloads\MSP`.

---

## Mandat Kerja, Kebijakan Model & Protokol Eksekusi (Pemilik Proyek)

1. **Perbaikan Harus Nyata & Fundamental — Boleh Bangun Ulang dari Nol (`From Scratch`)**:
   - Dilarang keras melakukan tambal-sulam permukaan (*band-aid patch*) jika arsitektur HTML, CSS cascade, JavaScript, rendering matematika, atau alur pedagogi ternyata rapuh atau cacat secara fundamental.
   - Jika merancang ulang atau membangun ulang dari nol (*clean rebuild*) di `src/v2/` lebih sehat daripada menumpuk *monkey-patch* di `src/` atau mengedit file monolitik secara rapuh, agen **diwajibkan dan diizinkan membangun ulang dari nol**.

2. **Kebijakan Model, Argon Terkendali & Kolaborasi ChatGPT Eksternal (Pemilik Proyek)**:
   - **`gemini-4-hydrogen-xhigh` (`Gemini 4 Hydrogen XHigh`) tetap menjadi eksekutor utama** pada seluruh pekerjaan pengembangan, audit, dan perbaikan (hanya kuota sesi 5 jam, tanpa *weekly limiter* tersendiri).
   - **Argon HANYA Saat Benar-Benar Dibutuhkan**: `gemini-4-argon-*` boleh digunakan secara sangat selektif hanya jika akun aktif memiliki sisa kuota Argon dan memang benar-benar dibutuhkan untuk pekerjaan berat/khusus; dilarang menghamburkannya untuk tugas rutin yang mampu dikerjakan `gemini-4-hydrogen-xhigh`.
   - **Cadangan Kuota & Kolaborasi ChatGPT Plus (`Astra` / `Sol`)**:
     - Untuk meringankan kuota Antigravity, pekerjaan penulisan kurikulum/soal Chapter 10 dan audit silang matematika dapat didelegasikan ke AI eksternal **ChatGPT (`Astra` / `Sol`)** yang dijalankan pemilik di direktori yang sama, dengan kontrak berkas terpisah wajib di [CONTRACT.md](file:///C:/Users/andra/Downloads/MSP/src/v2/ch10/CONTRACT.md).
     - Cadangan model di Antigravity bila Hydrogen XHigh terbatas: model non-Gemini (`claude-opus-5-5-high`, `claude-sonnet-5-5-high`, `gpt-oss-120b-medium`) bila tersedia kuota, atau `gemini-3.8-flash-high`.
   - **Kunci Imutabilitas Chapter 5 & Chapter 6 (`CH5_CH6_LOCKED`)**:
     - Selama penyempurnaan Chapter 10 berlangsung, materi, soal, kuis, dan slide **Chapter 5 & Chapter 6** dilarang keras diubah (`ch5_6_baseline.sha256.json`) agar pemilik dapat terus mempelajarinya tanpa gangguan.

3. **Protokol Anti-Mangkrak (Wajib Handoff Log / PR Catatan)**:
   - Setiap agen, sub-agen, pekerja *swarm*, atau sesi automasi yang terkena batas kuota sesi 5 jam atau kendala teknis sebelum tugas selesai **WAJIB** menulis catatan PR/*handoff* terstruktur ke `HANDOFF.md` (atau `tmp/handoff_*.md` untuk pekerja *swarm* yang kemudian direkap ke `HANDOFF.md`) **dan** `AUDIT_LOG.md` sebelum berhenti.
   - Catatan wajib memuat: **(a)** status terkini & `ACTIVE_SESSION_LOCK` (`READY_FOR_CONTINUATION`), **(b)** berkas tersentuh & bagian yang sudah selesai, **(c)** sisa item beserta kendala yang dihadapi, dan **(d)** perintah lanjutan eksak agar sesi/agen berikutnya dapat langsung melanjutkan tanpa mengulang pekerjaan.

4. **Protokol Eksekusi Satu Jalur (`Satu Jalur` & Anti-"3 Chat Terpisah")**:
   - **Dilarang keras** memicu banyak jalur, automasi, atau chat paralel yang saling bertabrakan atau menimpa hasil jalur lain.
   - Sebelum mengedit berkas apa pun, setiap sesi/agen **WAJIB membaca `HANDOFF.md` dan `AUDIT_LOG.md`**:
     - Periksa blok `ACTIVE_SESSION_LOCK` di bagian paling atas `HANDOFF.md`. Jika `status: ACTIVE_IN_PROGRESS` dengan umur `< 90 menit` (`ttl_minutes: 90`), **langsung akhiri giliran tanpa membuat jalur baru dan tanpa mengedit berkas apa pun**.
     - Jika seluruh target aktif sudah berstatus `PASS` terverifikasi lengkap, **langsung akhiri giliran tanpa membuat perubahan kontradiktif**.
   - Automasi terjadwal (`sidecar.json`) disetel oleh pemilik ke ritme `0 */2 * * *` (setiap 2 jam) dengan judul sesi tunggal `--title=MSP HTML Satu Jalur`.
   - Seluruh pekerjaan perbaikan dan build berpusat pada **SATU jalur kanonik mandiri** di dalam repositori:
     `src/v2/` (dengan folder aset kanonik `src/v2/data/`, bebas ketergantungan path eksternal `SCRATCH`) → `MSP_Chapter_5_9_FINAL.html` + sinkronisasi `msp_chapter_5_9_edisi_terpadu (1).html` + pembaruan `MSP_Chapter_5_9_PAKET_FINAL.zip`.

5. **Dilarang Memberi Status `PASS` Secara Prematur**:
   - Status `PASS` hanya sah jika **verifikator independen lintas-model** (`claude-opus-5-5-high` / `claude-sonnet-5-5-high`) mengonfirmasi **0 cacat fundamental** melalui pengujian DOM/Playwright menyeluruh **DAN inspeksi visual langsung terhadap screenshot (`read_file`)** di desktop (`1440px`), tablet (`768px`), mobile (`320px`, `360px`, `390px`), mode gelap, serta mode cetak.

---

## Inventaris & Aturan Sumber vs Hasil Build

- **Jalur build kanonik tunggal (`src/v2/` → `MSP_Chapter_5_9_FINAL.html`, `msp_chapter_5_9_edisi_terpadu (1).html`, & `MSP_Chapter_5_9_PAKET_FINAL.zip`)**:
  - Seluruh data sumber, aset WebP (`src/v2/data/`), stylesheet (`src/v2/styles.css`), skrip aplikasi (`src/v2/app.js`), builder (`src/v2/build_data.py`, `src/v2/build_final.py`), dan suite verifikasi (`src/v2/verify_all.cjs`) harus mandiri di dalam `C:\Users\andra\Downloads\MSP`, tanpa ketergantungan path `SCRATCH` eksternal.
  - Kedua target HTML aktif dan paket ZIP distribusi harus disinkronkan dari build kanonik `src/v2/` yang sama agar tidak ada celah konten, slide, soal, kuis, atau fitur yang tertinggal maupun regresi.
  - Folder `src/` lama (Gen 1–3) dan berkas sementara `tmp/` lama diperlakukan sebagai referensi historis/read-only.
  - Gunakan Python runtime ber-`lxml`/`pypdfium2`: `C:\Users\andra\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`.
  - Gunakan `node` + Playwright (`C:/Users/andra/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright`) + Chrome (`C:/Program Files/Google/Chrome/Application/chrome.exe`).
- **File arsip lama** (`MSP_Chapter_7_8_FINAL.html`, `v9`–`v11`, `MSP_UTS_Final_Revisi_TabelZ_Grafik.html`):
  - Berstatus `ARCHIVE` (hanya dirujuk sebagai sumber/riwayat; jangan diubah kecuali diminta).

---

## Kriteria Evaluasi Berjenjang

### Level 1 — Fundamental Arsitektur, HTML5, DOM & Tipografi Matematika (Wajib Lulus)
1. **Arsitektur Bersih**: Kode sumber CSS/JS/HTML terstruktur bersih tanpa tumpukan *string-replacement patch* yang saling menimpa.
2. **Dokumen & Semantik Valid**: `<!doctype html>`, `<html lang="id">`, `<meta charset="utf-8">`, `<meta name="viewport">`, landmark semantik (`<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<footer>`), tepat satu `<h1>` aktif per tampilan, dan **0 lompatan level heading** (`h1 -> h2 -> h3`).
3. **Integritas DOM & Aset**: 0 `id` duplikat, 0 tautan `#anchor` atau rute rusak, semua `<img>` punya `alt` valid dan ter-decode normal, payload `studyData` valid JSON tanpa karakter `<` liar, 0 dependensi eksternal agar berjalan penuh offline.
4. **Tipografi & Rendering Matematika Fundamental**:
   - Pecahan, akar kuadrat (`√` dengan garis atas/vinculum yang benar-benar menaungi radikan atau SVG/CSS math yang rapi), pangkat, indeks bawah (`x̄`, `p̂₁`, `μ₁ − μ₂`), dan tabel (`<thead>`, `<tbody>`, `<th scope>`) tidak terpotong, tidak bertumpuk, dan tidak memisahkan aksen dari huruf dasarnya.

### Level 2 — Akurasi Konten, Pedagogi & Kesesuaian Sumber Kuliah (Wajib Lulus)
1. **Audit terhadap Sumber Asli**: Rumus, definisi, arah selisih, asumsi uji/interval (CLT, normalitas, `np >= 5`, `df` Welch vs pooled, Uji F kesamaan ragam, serta prosedur papan tulis `Diket/Dit` → `[Pra-uji F]` → `a)–e)` + kurva), angka contoh, soal, dan kunci pembahasan sesuai materi asli (`Chapter07.ppt`, `Chapter08.ppt`, `Chapter09.ppt`, `Pendugaan parameter.ppt`, `Pengujian Hipotesis.pptx`, `materi dan pengerjaan soal.pdf`, `Chapter 7 (1)_merged.pdf`, `Chapter 9.pdf`, serta berkas latihan Ch. 5 & 6).
2. **Keutuhan Pedagogi**: Penjelasan dari nol hingga mahir koheren, tidak berulang-ulang secara membingungkan, tidak ada bagian terpotong atau placeholder.

### Level 3 — Visual Nyata, Responsivitas, Aksesibilitas, Fungsionalitas JS & Cetak (Wajib Lulus)
1. **Inspeksi Visual Wajib (`read_file` pada screenshot)**:
   - Pastikan secara visual di desktop (`1440px`), tablet (`768px`), dan mobile (`320px`, `360px`, `390px`) bahwa **tidak ada sidebar/elemen fixed yang menutupi konten**, tidak ada teks/tombol topbar yang terpotong atau membungkus canggung, spasi & hierarki visual nyaman dibaca, dan mode gelap (`body.dark`) punya kontras tinggi.
2. **Deteksi Oklusi & Overflow Programatik**:
   - Bukan hanya `scrollWidth <= innerWidth + 1`, melainkan juga uji bounding-box / `elementFromPoint` untuk memastikan sidebar, header, atau dialog tidak menutupi judul maupun konten utama pada mobile maupun desktop.
3. **Fungsionalitas & A11y**: 0 `pageerror` dan console error di seluruh rute, seluruh kalkulator/kuis/simulasi/pencarian/ekspor-impor cadangan bekerja akurat, semua kontrol punya label aksesibel dan `:focus-visible`, dan `@media print` rapi.

### Level 4 — Improvisasi Nilai Tambah (Hanya Setelah Level 1–3 Lulus Sempurna)
- Visualisasi konsep statistik interaktif yang lebih intuitif, ergonomi belajar, dan kelengkapan fitur bantu ujian.
