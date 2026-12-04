# Rancangan Lengkap: Portal Belajar Berbayar (Statistika & Mata Kuliah Umum)

> Dokumen ini adalah **gambaran besar** proyek: ide, tujuan akhir, prioritas, batasan arsitektur, dan cara kerja yang diinginkan pemilik. Detail teknis dan aturan operasionalnya ada di `AGENTS.md`, `SERAH_TERIMA.md`, dan folder `docs/`. Kalau ada keraguan antar-dokumen, file ini menjelaskan **"kenapa"**, sedangkan `AGENTS.md` dan `docs/` menjelaskan **"bagaimana"**.
>
> Diperbarui 3 Desember 2026 sebagai dokumen acuan utama lintas sesi/agent dan selaras dengan `docs/01`–`09`, `docs/SKILLS.md`, `SERAH_TERIMA.md`, serta `docs/PROGRESS.md`.

---

## 1. Ide inti dalam satu paragraf

Saya mahasiswa S-1 Statistika Unpad. Saya ingin membuat **website rangkuman mata kuliah yang benar-benar lengkap** (materi + latihan soal dengan pembahasan langkah demi langkah) dan membagikannya ke teman-teman dengan harga **sangat murah (Rp2.000)**. Uangnya bukan untuk mencari untung, melainkan bentuk **penghargaan atas usaha** saya. Situs pertama (`Ruang Statistika`) untuk mahasiswa Statistika (Kalkulus I, Aljabar Linier, Metode Statistika Parametrik / MSP). Situs kedua nanti (`Ruang Umum`) untuk mata kuliah wajib lintas jurusan (Pendidikan Agama, Pendidikan Kewarganegaraan, Pancasila, Bahasa Indonesia), memakai **satu codebase, satu database, dan satu panel admin**.

---

## 2. Tujuan akhir (urut dari yang PALING penting)

1. **Materi yang lengkap, runtut, dan mudah dipahami.** Ini yang paling penting. Versi HTML lama saya tolak karena terlalu ringkas (banyak konsep dan langkah pengerjaan dilompati) sekaligus terlalu kaku menyalin slide dosen mentah-mentah. **Jangan meringkas dan jangan sekadar salin-tempel PPT.** Materi wajib 100% utuh isinya, tetapi diurai ulang dengan bahasa manusiawi agar mahasiswa yang baru belajar paham tanpa harus bertanya ke AI lagi.
2. **Latihan soal dengan pembahasan lengkap.** Setiap contoh dan soal latihan harus menampilkan transformasi langkah per langkah (satu baris = satu operasi + alasannya).
3. **Tampilan yang enak dibaca dan rapi**, terutama di HP. Arah tampilan yang disepakati adalah **"Editorial Akademik Hangat"** (lihat bagian 6).
4. **Sistem bayar yang sederhana**: QRIS statis → unggah bukti → saya cek manual di HP → kode akses dikirim ke email.
5. **Bisa dikembangkan** ke situs kedua (`SITE=umum`) dari codebase yang sama tanpa mengulang infrastruktur.

Yang **tidak** menjadi prioritas sekarang (opsional Fase 8, baru boleh dikerjakan setelah inti selesai **dan** disetujui pemilik): mode ujian + timer, sinkronisasi progres ke cloud, kalkulator matriks/distribusi, grafik interaktif, cetak PDF per bab, otomatisasi pembayaran (payment gateway), dan AI tutor.

---

## 3. Pengguna, situs, dan keputusan proyek (K1–K11)

| Situs (`SITE`) | Nama produk | Prefix kode | Pengguna | Mata kuliah | Status |
|---|---|---|---|---|---|
| `statistika` | **Ruang Statistika** | `ST` | Mahasiswa Statistika | Kalkulus I, Aljabar Linier, Metode Statistika Parametrik (MSP) | **Sedang dibangun** |
| `umum` | **Ruang Umum** | `UM` | Mahasiswa lintas jurusan | Pendidikan Agama, Pendidikan Kewarganegaraan, Pancasila, Bahasa Indonesia | Belum dimulai (sumber tersedia di `D:\belajar\Umum`, build sudah diverifikasi) |

Target awal sekitar 20–100 pembeli (teman seangkatan). Paket berlaku per produk: kode `ST-...` hanya membuka `Ruang Statistika`, dan kode `UM-...` hanya membuka `Ruang Umum`.

### Ringkasan keputusan pelaksanaan (K1–K11, `docs/01_PRODUK_DAN_SCOPE.md`)

| Kode | Keputusan yang berlaku |
|---|---|
| **K1** | Nama produk: **Ruang Statistika** dan **Ruang Umum**. |
| **K2** | Preview lokal terlebih dahulu; tinjau ToS komersial & konfirmasi hosting produksi sebelum peluncuran (Fase 6). |
| **K3** | Email kode akses memakai **Gmail SMTP** khusus proyek (App Password, rute Node.js). |
| **K4** | Notifikasi pesanan baru ke pemilik lewat **Telegram teks saja** (opsional, tanpa foto atau data pribadi pembeli). |
| **K5** | Masa berlaku lisensi default **tanpa kedaluwarsa** (`expires_at = null`; dapat diisi admin bila perlu). |
| **K6** | Batas perangkat: **1 perangkat per lisensi** (`max_devices = 1`); admin dapat melakukan reset perangkat untuk pindah HP/laptop. |
| **K7** | Pratinjau gratis (`gratis: true`): subbab pertama dan 3 soal contoh per mata kuliah. |
| **K8** | Pembayaran memakai **QRIS resmi milik pemilik** (`Vandy Creative Creator` di `SITE=statistika`); gunakan data uji selama pengembangan. |
| **K9** | Inventaris & pemetaan RPS dikerjakan di Fase 1; celah sumber dikonfirmasi di checkpoint pemilik. |
| **K10** | Hosting produksi memakai subdomain terlebih dahulu (domain sendiri opsional). |
| **K11** | Urutan matkul prioritas: **MSP → Aljabar Linier → Kalkulus I** (dengan prioritas langsung saat ini pada bab **Fokus UAS**, lihat bagian 7). |

---

## 4. Alur pembayaran, admin, dan keamanan arsitektur

Saya **tidak mau sistem bayar yang ribet**. Alurnya (`docs/03_PEMBAYARAN_DAN_ADMIN.md`):

1. Pembeli membuka halaman **Beli** (`/beli`), lalu mengisi **nama lengkap + email** (WhatsApp opsional sebagai cadangan).
2. Website menampilkan **gambar QRIS** pemilik (penerima `Vandy Creative Creator`), nominal **Rp2.000**, dan instruksi pembayaran.
3. Pembeli membayar lalu **mengunggah screenshot bukti bayar** (`jpg`/`png`/`webp`/`heic`, maks. 5 MB, dikompres browser ke WebP maks. 1600px sebelum dikirim, disimpan di bucket Storage privat `payment-proofs`).
4. Sistem mengirim notifikasi **Telegram teks saja** ke HP pemilik (`ORD-XXXXXX`, `Rp2.000`, tautan `/admin`).
5. Pemilik membuka **panel admin (`/admin`)** di HP (tersedia manifest PWA agar bisa dipasang di layar utama), melihat foto bukti (signed URL 10 menit), lalu menekan **Setujui** atau **Tolak** (dengan alasan).
6. Saat disetujui secara atomik (`approve_order` di Postgres), sistem **membuat kode unik** (`ST-XXXX-XXXX`, tanpa karakter ambigu `0/O/1/I`) dan **mengirimkannya ke email** pembeli lewat Gmail SMTP. Bila email gagal, admin tetap menampilkan kode beserta tombol Salin + WhatsApp manual.
7. Pembeli memasukkan **email + kode** di halaman **Masuk** (`/masuk`), perangkat didaftarkan (`max_devices = 1`), lalu cookie akses diterbitkan dan materi berbayar terbuka.

Catatan operasional & keamanan ringkas:
- **"Dua aplikasi" cukup satu codebase:** `/admin` berada di aplikasi Next.js yang sama dengan proteksi `ADMIN_PASSWORD` (`timingSafeEqual`) + cookie `admin` JWT `httpOnly`. Untuk teman yang membayar tunai, tersedia fitur **Buat Kode Manual**.
- **Berbagi kode & risiko:** Saya sadar kode Rp2.000 bisa dibagikan; pencegahannya cukup ringan (terikat email, **maksimal 1 perangkat aktif**, plus reset perangkat & pencabutan lisensi oleh admin).
- **Retensi bukti bayar 30 hari:** Bukti transfer yang sudah diproses lebih dari 30 hari dihapus lewat tugas terjadwal (`scripts/run-proof-retention.mjs` memanggil `/api/internal/proof-retention`) dengan tombol admin sebagai cadangan.
- **Otomatisasi payment gateway** (Midtrans/Xendit/Tripay/Duitku) ditunda setelah MVP; kolom `payment_method` di database sudah disiapkan bila suatu saat diaktifkan.
- **Stack & penguncian akses (`docs/02_ARSITEKTUR_TEKNIS.md`):** Next.js 16 (App Router, `src/proxy.ts`), TypeScript strict, Fumadocs (`fumadocs-ui`/`core`/`mdx`), Tailwind CSS 4, KaTeX, Supabase (Postgres + Storage privat, diakses **hanya dari modul `server-only`** dengan RLS aktif tanpa policy publik), JWT HS256 (`jose`) di cookie `httpOnly` 180 hari, dan validasi `zod`. Repo GitHub wajib **private**, dan arsitektur bebas vendor lock-in (dapat berjalan di Node/Vercel/Netlify dengan peninjauan ToS sebelum produksi).
- **Proteksi aset berbayar:** Gambar materi berbayar **dilarang** ditaruh di `public/`; aset disimpan di `content/<site>/aset-berbayar/<matkul>/` dan disajikan lewat `/materi-berbayar/[...path]` yang memeriksa cookie lisensi (`Cache-Control: private, no-store`). `/api/search` publik, JSON publik, dan sitemap dilarang membocorkan isi berbayar.

---

## 5. Standar materi & latihan soal (bagian terpenting)

Kontrak lengkap ada di `docs/04_STANDAR_MATERI.md` dan `docs/05_STANDAR_LATIHAN_SOAL.md`. Aturan intinya:

- **Cakupan 100% dari sumber dosen.** Setiap definisi, teorema, rumus, contoh, latihan/PR, kuis/UTS/UAS, dan catatan papan tulis harus masuk dan dilacak di `content-audit/<site>/<matkul>/coverage.md`.
- **Wajib membaca sumber visual terlebih dahulu.** File PDF/PPT/foto dosen harus dilihat gambar halamannya (`sources/.../hlm-XX.png`) agar diagram, matriks, dan tulisan tangan tidak terlewat.
- **Tidak ada langkah yang dilompati.** Satu baris = satu transformasi, dengan alasan di setiap baris. Operasi Baris Elementer (OBE) ditulis beserta matriks hasilnya; uji hipotesis selalu mengikuti **7 langkah baku**.
- **Pendekatan manusiawi (standar MSP 9.1).** Setiap subbab wajib ramah pembaca tanpa mengurangi keketatan matematika dengan memakai lima komponen bantu di `src/components/materi/index.tsx`:
  - `<BahasaGampang>` (analogi sehari-hari sebelum formalitas matematis),
  - `<KapanDipakai>` (peta cepat memilih rumus/metode dari ciri soal),
  - `<KamusSimbol>` (tabel arti notasi di bab terkait),
  - `<FokusUAS>` (pola soal UAS/ujian yang sering muncul + jebakannya),
  - `<CekPaham>` (pertanyaan refleksi singkat buka/tutup).
- **Kuota & struktur subbab:** Struktur 10 bagian wajib lengkap; minimal **3 contoh berjenjang** (mudah/sedang/sulit termasuk semua contoh sumber) dan minimal **5 soal latihan uraian per subbab** (minimal **15 soal** per bab tuntas) dengan pembahasan bertahap.
- **Verifikasi otomatis & grafik terstruktur:** Frasa pemalas ("jelas", "dengan mudah", "dst", "...", "analog", "sisanya sama", dll.) dicek dengan `npm.cmd run lint:materi`. Semua angka contoh dan latihan wajib diverifikasi skrip Python (`scripts/verify/<matkul>/`). Grafik dibuat dengan skrip Python `matplotlib` (bukan gambar base64), dan grafik berbayar disimpan di `content/<site>/aset-berbayar/<matkul>/`.
- **Satu subbab per langkah kerja.** Jangan menulis satu bab sekaligus dalam satu giliran. HTML lama hanya sumber sekunder untuk mengambil soal/verifikasi, bukan acuan gaya atau kedalaman.
- **Tandai celah secara jujur.** Jika sumber buram, tidak terbaca, atau datanya kurang, beri status `PERLU_CEK` di `coverage.md` dan tanyakan ke pemilik. **Dilarang mengarang data.**

---

## 6. Arah tampilan & peta halaman

- **Tema "Editorial Akademik Hangat" (`docs/06_DESAIN_UI.md`):** Mode terang berbasis kertas hangat (`#f8f5ee`, kartu `#fffdf9`) dan mode gelap *Midnight Study Lamp* (`#0e1117`). Tipografi tenang dan mudah dipindai, tanpa gaya "template AI" (tidak memakai gradien ramai atau emoji berlebihan).
- **Aksen warna per mata kuliah:** `teal` untuk MSP, `violet` untuk Aljabar Linier, dan `blue` untuk Kalkulus I.
- **Ergonomi baca & mobile-first:** Sidebar memakai label manusiawi (`Daftar Bab & Subbab` dan `Bab N · Judul [UAS]`), bukan slug mentah. Kotak `<Rumus>` rata kiri untuk penjelasannya dan dipecah agar tidak terpotong di desktop (`1280px`) maupun HP (`360px`) dengan nol luapan horizontal, target sentuh minimal `44px`, dan target skor Lighthouse HP minimal `90`.
- **Peta rute aktual (`src/app/`):**
  - Sudah aktif dibangun: `/` (Landing), `/beli`, `/status`, `/masuk`, `/ketentuan`, `/belajar` (Dashboard), `/belajar/[...slug]` (Reader MDX), `/uas` (Jalur Cepat Fokus UAS), `/latihan` & `/latihan/[matkul]/[[...bab]]` (Bank soal + filter `?fokus=uas`), `/admin` & `/admin/login`, serta `/materi-berbayar/[...path]`.
  - Belum dibuat (dikerjakan di akhir Fase 5 setelah materi lengkap): **Lembar rumus** per mata kuliah.

---

## 7. Prioritas saat ini: FOKUS UAS

Menghadapi **UAS**, struktur portal tetap mempertahankan materi Bab 1–akhir secara utuh, tetapi memisahkan dan menyorot materi pasca-UTS lewat halaman `/uas`, lencana `ujian: pra-uts | uas`, tag `[UAS]` di sidebar, serta filter `Fokus ujian` (`?fokus=uas`) di bank soal.

Pemetaan resmi di `src/config/curriculum.ts` dan arsip UAS di `docs/07_INVENTARIS_SUMBER.md`:

| Mata kuliah | Bab Fokus UAS | Cakupan utama & arsip UAS terkait |
|---|---|---|
| **MSP** | **Bab 8–11 & 13** (dimulai dari Bab 9) | Selang kepercayaan, uji hipotesis 1 & 2 sampel, ANOVA + Tukey–Kramer, regresi linear sederhana. Arsip: `UAS MSP 2025.xlsx`. |
| **Aljabar Linier** | **Bab 2–7** (dimulai dari Ruang Vektor) | Ruang vektor, span/basis, rank–nullitas, transformasi linear ($\operatorname{Ker}(T), R(T)$), hasil kali dalam & Gram–Schmidt, nilai eigen & diagonalisasi. Arsip: `UAS ALIN 2025 (BU ANIT).jpg`, `02122026.pdf`. |
| **Kalkulus I** | **Bab 6–8** | Antiturunan & TDK, luas & volume benda putar, fungsi invers & transenden ($\ln, e^x, a^x$, invers trig, limit bentuk $e$). Arsip: `UAS KALKULUS 1 2024 (BU JULITA).jpg`, `UAS KALKULUS 1 2025.jpg`. |

**Urutan produksi yang ditetapkan:**
1. Review pemilik atas subbab percontohan **MSP 9.1** dan alur `/uas`.
2. Lanjutkan seluruh bab **Fokus UAS** terlebih dahulu: **MSP 9.2** (*Uji rataan satu sampel*, `Chapter 9.pdf` hlm. 15–32) → tuntaskan Bab 9, 10, 11, 13, dan Bab 8 MSP → Bab 2–7 Aljabar Linier → Bab 6–8 Kalkulus I.
3. Kembali menuntaskan bab **Pra-UTS** yang masih tersisa (dimulai dari **MSP 2.2** *Data numerik dan distribusi frekuensi* di `Chapter 2 (1).pdf` hlm. 8–13).

---

## 8. Status proyek (per 3 Desember 2026)

| Fase | Status | Catatan capaian & posisi terakhir |
|---|---|---|
| 0 — Persiapan & keputusan K1–K11 | **Selesai** | Keputusan K1–K11 tercatat di `docs/01`; repo dan `.gitignore` aktif. |
| 1 — Inventaris & outline 3 matkul | **Selesai** | MSP 56 subbab (`research/msp/outline.md`), Kalkulus 8 bab/29 subbab (`research/kalkulus/outline.md`), Aljabar Linier 103 baris cakupan. |
| 2 — Kerangka aplikasi & UI Editorial | **Selesai** | Next.js 16 + Fumadocs + Tailwind 4 + KaTeX; rombak UI Editorial Akademik Hangat (terang/gelap) dan hub `/uas` lulus build `statistika` & `umum`. |
| 3 — Pilot materi | **Selesai** | 3 subbab pilot (`TLP` MSP Bab 7, `Luas antara dua kurva` Kalkulus Bab 7, `Kombinasi linier` Aljabar Linier Bab 3). |
| 4 — Pembayaran QRIS & admin | **Dibangun & diuji simulasi** | Lulus 8/8 uji unit/integrasi & retensi bukti; **uji bayar Rp2.000 sungguhan dari HP pemilik belum** (Checkpoint 4). |
| 5 — Produksi materi | **Sedang berjalan (9 subbab)** | Selesai: MSP Bab 1 (`4` subbab: `1.1`–`1.4`, `12` contoh, `21` latihan), **MSP 2.1**, **MSP 9.1** (flagship Fokus UAS: `3` contoh, `2` grafik berbayar, `5` latihan termasuk arsip UAS MSP 2025), ditambah `3` subbab pilot. Bab yang masih `< 15 soal` pada `validate:soal`: `aljabar-linier/03`, `kalkulus/07`, `msp/02`, `msp/07`, `msp/09`. |
| 6 — QA & peluncuran | **Belum** | Menunggu materi Statistika 100%, uji bayar HP, tinjauan ToS hosting produksi, domain/subdomain, dan cron anti-pause Supabase. |
| 7 — Situs umum (`SITE=umum`) | **Belum** | Menunggu Situs Statistika selesai dan arahan pemilik. |
| 8 — Fitur opsional | **Belum** | Hanya setelah MVP beres dan disetujui pemilik. |

Riwayat rinci per sesi selalu tercatat di `docs/PROGRESS.md`, dan instruksi serah-terima singkat ada di `SERAH_TERIMA.md` (bagian bawah).

---

## 9. Lokasi file & aturan drive D

Drive `C:` hampir penuh. **Semua paket baru, cache, profil browser uji, berkas sementara, dan keluaran proyek wajib berada di drive `D:`.** Satu-satunya folder sumber yang masih berada di `C:` (sifatnya **read-only**, tidak boleh diubah atau ditambah) adalah folder praktikum MSP lama.

| Isi | Lokasi | Status akses |
|---|---|---|
| Proyek website (kode, konten, docs) | `D:\belajar\portal-belajar\` | Aktif dikerjakan |
| Aset grafik berbayar | `D:\belajar\portal-belajar\content\<site>\aset-berbayar\<matkul>\` | Dilayani via `/materi-berbayar/...` |
| Sumber Statistika (PDF/PPT/foto/arsip UAS dosen) | `D:\belajar\Statistika\{kalkulus, aljabar linier, MSP}\` | **Read-only** |
| Sumber praktikum MSP (2 file Excel Bab 4–5) | `C:\Users\andra\Downloads\praktikum msp\` | **Read-only** |
| Sumber mata kuliah umum | `D:\belajar\Umum\{PAI, Kewarganegaraan, Pancasila, Bahasa Indonesia}\` | **Read-only** (untuk Fase 7) |
| Cache npm/pip, matplotlib config, temp, skrip & profil QA | `D:\belajar\portal-belajar\.dev-d\` | Wajib untuk cache & temp |

> [!IMPORTANT]
> Beberapa dokumen awal (`PROMPT_UNTUK_AGENT.md`, sebagian `docs/` lama) masih mungkin menyebut path lama `C:\Users\andra\Downloads\...`. Perlakukan seluruh sumber Statistika utama sesuai tabel di atas, dan perbarui teks lama bila menemukannya.

---

## 10. Cara kerja yang diharapkan dari agent

1. **Urutan baca wajib di awal sesi:** `RANCANGAN_LENGKAP.md` (file ini) → `AGENTS.md` → `SERAH_TERIMA.md` → `docs/01`–`09` & `docs/SKILLS.md` → bagian paling bawah `docs/PROGRESS.md`.
2. **Kerjakan satu subbab per langkah** mengikuti prioritas **Fokus UAS** (bagian 7) dan alur produksi `docs/04_STANDAR_MATERI.md`.
3. **Manfaatkan skill lokal `.agents/skills/` dan bersikap transparan.** Selalu daftar dan jelaskan skill yang benar-benar dipakai di akhir langkah:
   - Penulisan & pedagogi: `humanizer`
   - UI, aksesibilitas & Next.js: `frontend-design`, `web-design-guidelines`, `vercel-react-best-practices`
   - Angka, simbolik & grafik: `matplotlib`, `scientific-visualization`, `sympy`, `statistical-analysis`
   - Basis data & QA: `supabase`, `supabase-postgres-best-practices`, `playwright`, `verification-before-completion`
   - Jika aturan `AGENTS.md` #24 terkait pembagian model tidak dapat dijalankan pada konfigurasi saat ini, nyatakan dengan jujur tanpa mengklaim pekerjaan dikerjakan oleh model yang tidak digunakan.
4. **Verifikasi wajib setelah setiap subbab selesai:**
   - Skrip Python (`python scripts/verify/<matkul>/<subbab>.py`)
   - Lint konten & validasi bank soal (`npm.cmd run lint:materi`, `npm.cmd run validate:soal -- --pilot`, dan `npm.cmd run validate:soal` — catat bab yang masih `< 15 soal`)
   - Uji unit & integrasi pembayaran (`node --conditions=react-server --import tsx --test scripts/test/*.test.mjs scripts/buyer-details.test.ts`)
   - Typecheck & build produksi kedua situs (`npm.cmd run lint`, lalu `npm.cmd run build` dengan `SITE=umum` dan terakhir `SITE=statistika`)
   - Uji Chrome headless pada `360px` & `1280px` (mode terang & gelap) serta pengecekan penolakan akses tamu (`307`/`401`).
5. **Aturan lingkungan Windows/PowerShell:** Selalu pakai `npm.cmd`/`npx.cmd`, matikan daemon `next start` yang sedang berjalan sebelum menjalankan `build` agar `.next/` tidak terkunci, setel `NEXT_TELEMETRY_DISABLED='1'` dan `UV_THREADPOOL_SIZE='1'`, serta arahkan `TEMP`, `TMP`, `MPLCONFIGDIR`, `npm_config_cache`, `npm_config_prefix`, `npm_config_userconfig`, dan `PIP_CACHE_DIR` ke `D:\belajar\portal-belajar\.dev-d\...`.
6. **Berhenti di setiap checkpoint** dengan laporan singkat berbahasa Indonesia: apa yang selesai, apa yang belum, pertanyaan bernomor (beserta opsi + rekomendasi), dan langkah berikutnya.
7. **Kalau limit sesi hampir habis:** wajib perbarui `docs/PROGRESS.md` dan `SERAH_TERIMA.md` agar sesi berikutnya dapat langsung melanjutkan tanpa menebak.

---

## 11. Yang belum diputuskan / masih terbuka

- **Review subbab percontohan UAS (MSP 9.1 & `/uas`):** Konfirmasi apakah gaya bahasa `<BahasaGampang>`, tampilan Editorial Akademik Hangat, dan alur `/uas` sudah pas sebelum memproduksi massal bab-bab Fokus UAS berikutnya.
- **Uji bayar sungguhan Rp2.000** dari HP pemilik (Checkpoint 4) memakai QRIS produksi di `/beli` hingga kode masuk email dan dibuka di HP.
- **Hosting produksi & domain (Fase 6):** Paket gratis Vercel (Hobby) melarang penggunaan komersial (penjualan Rp2.000 termasuk transaksi berbayar). Perlu membandingkan ToS & biaya terbaru Vercel vs Netlify vs Cloudflare sebelum peluncuran, serta memilih subdomain gratis atau domain sendiri.
- **Celah sumber (`PERLU_CEK`):**
  - `D:\belajar\Statistika\MSP\UAS MSP 2025.xlsx` Sheet `Soal 3`: jumlah wanita hamil yang mengalami sakit kepala dari sampel `200` responden tidak tercantum di file Excel.
  - Presentasi primer MSP Bab 5/6 & batas resmi Bab 12 terhadap RPS.
  - Redaksi soal PR3 Aljabar Linier dan 4 baris `PERLU_CEK` pada Kalkulus I.
- **Jadwal mulai situs kedua (`SITE=umum`)** setelah Situs Statistika selesai dan diluncurkan.

---

## 12. Ringkasan satu kalimat untuk agent

> **Prioritaskan bab Fokus UAS terlebih dahulu; tulis materi 100% lengkap dengan bahasa manusiawi tanpa lompatan langkah dan pembahasan latihan yang bisa diikuti pemula; jaga tampilan Editorial Akademik Hangat tetap rapi di HP, pembayaran tetap sederhana (QRIS + admin manual + kode 1 perangkat via email), seluruh proses/cache tetap di drive `D:`, dan jangan pernah meringkas.**
