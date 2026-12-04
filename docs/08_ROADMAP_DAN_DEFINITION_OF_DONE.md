# 08 — Roadmap & Definition of Done

## FASE 0 — Persiapan
- Baca semua docs. Cek skill yang tersedia (Vercel/Next.js, Supabase, chrome-devtools) dan baca SKILL.md yang relevan.
- Gunakan keputusan K1–K11 dalam docs/01. Catat dependensi eksternal dan uji kandidat hosting sebelum integrasi pembayaran.
- Siapkan: `git init`, `.gitignore` (node_modules, .env*, sources/, .next), dan perbarui `docs/PROGRESS.md`.
- Beri pemilik panduan langkah demi langkah untuk menyiapkan: akun GitHub (repo private), akun Supabase (proyek baru, region Singapore), akun Gmail khusus + App Password, bot Telegram (opsional), dan file QRIS.

**CHECKPOINT 0**: konfigurasi awal siap, keputusan dan dependensi tercatat.

## FASE 1 — Inventaris & Silabus
- Ekstrak semua sumber primer (docs/07) ke `research/`.
- Susun `research/<matkul>/outline.md`: bab → subbab. Setiap subbab mencantumkan daftar sumber (file + halaman/slide) dan daftar butir isi (definisi, rumus, contoh, soal).
- Buat `content-audit/statistika/<matkul>/coverage.md` (tabel: sumber | butir | lokasi di web | status `BELUM/SELESAI/PERLU_CEK`).
- Laporkan celah sumber (materi yang tampaknya ada di silabus tetapi file-nya tidak ada).

**CHECKPOINT 1**: pemilik menyetujui outline ketiga matkul.

## FASE 2 — Kerangka aplikasi & desain
- Scaffold Next.js + Fumadocs + Tailwind + KaTeX + komponen MDX (docs/06 bagian 4) + konfigurasi multi-situs.
- Buat landing, dashboard, halaman materi dengan konten contoh, halaman latihan dengan 3 soal contoh, mode gelap, dan tampilan responsif.
- Buat `lint:materi`, `validate:soal`, dan struktur `scripts/verify`.
- Jalankan preview lokal dan ambil screenshot.

**CHECKPOINT 2**: pemilik menyetujui tampilan (berikan 2 alternatif gaya kalau pemilik belum yakin).

## FASE 3 — Pilot materi
- Tulis 1 subbab lengkap per matkul (pilih subbab yang padat hitungan) + minimal 5 soal per subbab, sesuai docs/04 & docs/05, lengkap dengan skrip verifikasinya.

**CHECKPOINT 3**: pemilik menilai kedalaman & gaya. Revisi docs/04 sesuai masukan sebelum produksi massal.

## FASE 4 — Pembayaran & admin
- Migrasi SQL, bucket, modul server, `/beli`, `/status`, `/masuk`, middleware gating, admin lengkap (PWA), email, Telegram, rate limit, dan halaman ketentuan.
- Tes unit: generator kode, normalisasi kode, validasi.
- Tes end-to-end Playwright: beli + upload → admin menyetujui → email terkirim (`EMAIL_MODE=log`) → masuk dengan kode → materi terbuka; perangkat yang sama dapat masuk lagi dan perangkat kedua ditolak; lisensi dicabut → akses hilang dalam ≤24 jam (uji dengan token yang `iat`-nya dibuat lama).

Uji juga penolakan akses melalui payload, cache, aset dan pencarian, pratinjau gratis, kegagalan email, pengajuan ulang, registrasi perangkat bersamaan, serta semua kasus docs/03 bagian terakhir.

**CHECKPOINT 4**: pemilik mencoba alur lengkap dari HP (dengan pembayaran Rp2.000 sungguhan atau mode uji).

## FASE 5 — Produksi materi (fase terpanjang)
- Urutan matkul sesuai jawaban K11.
- Untuk setiap subbab, ikuti docs/04 bagian 4. Setiap kali satu bab selesai, buat laporan singkat (jumlah subbab, contoh, soal, butir coverage SELESAI/PERLU_CEK); pemilik boleh me-review sampelnya.
- Setelah semua bab selesai: lembar rumus per matkul dan bank soal lengkap.

**CHECKPOINT 5** (per matkul): coverage 100% SELESAI (atau PERLU_CEK yang sudah dijawab pemilik).

## FASE 6 — QA & peluncuran
- Semua tes & lint lolos, Lighthouse, cek di HP, cek keamanan (docs/03 bagian 10). Coba akses konten berbayar tanpa cookie: harus ditolak, termasuk lewat `/api/search` dan URL file.
- Putuskan hosting produksi (K2), set env produksi, domain (K10), dan cron anti-pause Supabase.
- Siapkan teks promosi singkat yang bisa dibagikan pemilik ke grup angkatan.

**CHECKPOINT 6**: peluncuran.

## FASE 7 — Situs umum
- `SITE=umum`, konten di `content/umum/`, proyek hosting kedua, produk `paket-umum`, QRIS (boleh sama). Ikuti standar docs/04 bagian 8.

## FASE 8 — Opsional (atas persetujuan pemilik)
- Mode ujian + timer, sinkronisasi progres ke Supabase, kalkulator matriks/distribusi, grafik interaktif, cetak PDF per bab, pembayaran otomatis (docs/03 bagian 9).

## Definition of Done — per subbab
- [ ] Struktur 10 bagian lengkap (docs/04 bagian 2)
- [ ] Semua butir sumber di coverage berstatus SELESAI
- [ ] Minimal 3 contoh (semua contoh sumber tercakup, ketiga tingkat terwakili), pembahasan tanpa lompatan
- [ ] Minimal 5 soal latihan dengan pembahasan lengkap
- [ ] Skrip verifikasi ada & lolos
- [ ] `lint:materi` & `validate:soal` lolos
- [ ] Sudah dicek tampil di 360px & 1280px (mode terang & gelap)

## Definition of Done — MVP situs statistika
- [ ] Coverage ketiga matkul 100%
- [ ] Alur beli → verifikasi → kode → akses berhasil diuji dari HP
- [ ] Konten berbayar tidak bisa diakses tanpa kode
- [ ] Lighthouse HP minimal 90, tidak ada error di konsol
- [ ] PROGRESS.md mutakhir; README berisi cara menjalankan proyek dan cara menambah materi/soal

## Format laporan ke pemilik (di setiap checkpoint)
1. Yang sudah selesai (dengan tautan/screenshot)
2. Yang belum selesai & alasannya
3. Pertanyaan/keputusan yang dibutuhkan (bernomor, dengan opsi + rekomendasi)
4. Langkah berikutnya
