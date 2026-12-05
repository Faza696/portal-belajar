# Progress Proyek

| Tanggal | Fase | Ringkasan |
|---|---|---|
| 2026-11-30 | Pra-Fase 0 | Dokumen prompt dan guideline dibuat. |
| 2026-11-30 | Fase 0 | Git lokal diinisialisasi, aturan pengabaian dan contoh konfigurasi dibuat, serta panduan layanan dan pembagian peran model dicatat. |

## Status saat ini

- Keputusan K1-K11 sudah didelegasikan pemilik dan tercatat di [keputusan proyek](01_PRODUK_DAN_SCOPE.md#7-keputusan-pelaksanaan).
- Konfigurasi lokal siap untuk Checkpoint 0. Inventaris Fase 1 sedang dikerjakan. Status dan celah sumber mengikuti hasil inventaris.
- [Panduan persiapan layanan](09_PERSIAPAN_LAYANAN.md) mencatat GitHub private, Supabase, Gmail SMTP, Telegram opsional, dan QRIS. Akses layanan dan aset produksi disiapkan pada tahap integrasi.
- Uji kandidat hosting menunggu kerangka aplikasi. Lakukan sebelum integrasi pembayaran, lalu konfirmasi pilihan produksi di Fase 6.

## 2026-12-01 — Lanjutan Fase 1

- Inventaris awal dan catatan cakupan per unit MSP serta Kalkulus I sudah tersimpan. Pemetaan bab, subbab, contoh, dan soal masih berlangsung, termasuk pemeriksaan render halaman visual.
- Outline dan catatan cakupan Aljabar Linier sudah tersedia dari sesi sebelumnya.
- Checkpoint 1 belum siap. Kerangka situs menyusul setelah outline ketiga mata kuliah siap ditinjau.

## Checkpoint 1 siap ditinjau (1 Desember 2026)

Sol menyelesaikan outline dan matriks cakupan ketiga matkul. Astra memeriksa target file dari 1.707 tautan pada enam dokumen, batas Bab 8 MSP serta keunikan 29 judul subbab Kalkulus setelah koreksi. Status ini menggantikan catatan sebelumnya.

- [MSP](../research/msp/outline.md): 56 subbab, 847 unit sumber. Presentasi primer Bab 5/6 dan cakupan resmi Bab 12 masih terbuka.
- [Aljabar Linier](../research/aljabar-linier/outline.md): 103 baris cakupan. Redaksi PR3 dan penomoran latihan transformasi perlu diperiksa.
- [Kalkulus I](../research/kalkulus/outline.md): 8 bab, 29 subbab, 55 baris cakupan. Empat baris ditandai PERLU_CEK.

Tahap berikutnya setelah tinjauan outline ialah kerangka aplikasi dan preview lokal. Celah pada sumber tetap terlacak sampai produksi subbab terkait.

## Fase 2 · Kerangka aplikasi

- Kerangka Next.js 16, Fumadocs MDX, Tailwind CSS 4, dan KaTeX tersedia di kode. Konfigurasi `SITE` memilih koleksi konten saat build. Landing, dashboard, materi, dan bank soal memiliki rute tersendiri. Tema serta progres baca disimpan di browser.
- Loader publik mengeluarkan materi yang tidak ditandai `gratis: true` dari rute, metadata dan navigasi. Loader latihan memfilter soal gratis sebelum data dikirim ke klien. Integrasi lisensi dan pembayaran berada pada Fase 4.
- Untuk menjalankan Next.js secara lokal dari folder proyek, gunakan `npm.cmd install` lalu `npm.cmd run dev` dan buka [http://localhost:3000](http://localhost:3000). Untuk memeriksa konfigurasi situs umum, atur `$env:SITE = 'umum'` sebelum menjalankan dev atau build.
- Materi uji MSP **Teorema Limit Pusat** mempunyai tiga contoh, tiga soal, dan dua diagram. Dua belas baris pada matriks cakupan mencatat bagian sumber yang digunakan. Panduan penggunaan skrip verifikasi tersedia di [scripts/verify/README.md](../scripts/verify/README.md).
- Skrip Python menghitung lima hasil numerik. Kelimanya cocok dengan `hasil` di MDX dan YAML, jawaban numerik, dan angka yang ditampilkan dalam kotak pembahasan. Uji fungsi validator menerima hasil cocok dan menolak hasil berbeda, ID verifikasi yang hilang, serta frasa pengganti penjelasan. Ketiga soal memenuhi distribusi tingkat 1/1/1 untuk pratinjau. Mode produksi tetap mensyaratkan lima soal per subbab dan 15 soal per bab.
- [Pratinjau statis](preview/index.html) lulus uji Chrome pada 30 kombinasi, mencakup lima halaman pada lebar 360, 768, dan 1280 piksel dengan tema terang dan gelap. Navigasi, penggantian tema, penyimpanan progres, dan interaksi latihan juga lulus. Hasil ini berlaku untuk pratinjau statis.
- Pemeriksaan sintaks 21 file TypeScript/TSX dan konfigurasi serta skrip JavaScript lulus. Pemeriksaan tipe strict untuk validator soal, skema soal, dan parser angka lulus dengan TypeScript 5.9.3 dan tipe Node 24 dari instalasi serta cache lokal.
- Dari artefak cache npm yang tersedia, paket YAML, Zod, TSX, dan esbuild dipulihkan ke `node_modules` di D:. `npm.cmd run lint:materi -- --preview` meluluskan satu materi. `npm.cmd run validate:soal -- --preview` meluluskan tiga soal dalam satu bank. Skrip verifikasi Python kembali menghasilkan lima hasil.
- Instalasi lengkap masih terhambat. Percobaan offline dengan cache proyek mencatat `ENOTCACHED` untuk `@tailwindcss/postcss`. Pencarian cache lokal tidak menemukan Fumadocs. Paket runtime Next.js yang ditemukan di aplikasi lain tidak menyertakan CLI build. `npm.cmd run build` berhenti karena CLI Next.js tidak tersedia, dan `npm.cmd run lint` berhenti sebelum pemeriksaan tipe aplikasi karena CLI Fumadocs belum tersedia.

### Verifikasi Next.js saat registry npm dapat dijangkau

Jalankan dari PowerShell di folder proyek. Setelan lingkungan berlaku untuk proses PowerShell tersebut dan menempatkan direktori sementara, cache, serta prefix npm di D:.

```powershell
$env:TEMP = Join-Path $PWD '.dev-d\tmp'
$env:TMP = $env:TEMP
$env:npm_config_cache = Join-Path $PWD '.dev-d\npm-cache'
$env:npm_config_prefix = Join-Path $PWD '.dev-d\npm-global'
$env:npm_config_userconfig = Join-Path $PWD '.dev-d\npmrc'
$env:npm_config_offline = 'false'
$env:npm_config_update_notifier = 'false'
$env:NEXT_TELEMETRY_DISABLED = '1'
New-Item -ItemType Directory -Force -Path $env:TEMP, $env:npm_config_cache, $env:npm_config_prefix | Out-Null

npm.cmd install --registry=https://registry.npmjs.org/ --no-audit --no-fund
if ($LASTEXITCODE -ne 0) { throw 'Instalasi dependensi belum berhasil.' }
npm.cmd run lint:materi -- --preview
if ($LASTEXITCODE -ne 0) { throw 'Lint materi pratinjau gagal.' }
npm.cmd run validate:soal -- --preview
if ($LASTEXITCODE -ne 0) { throw 'Validasi soal pratinjau gagal.' }
foreach ($site in 'statistika', 'umum') {
    $env:SITE = $site
    npm.cmd run lint
    if ($LASTEXITCODE -ne 0) { throw "Lint aplikasi $site gagal." }
    npm.cmd run build
    if ($LASTEXITCODE -ne 0) { throw "Build $site gagal." }
}
```

Untuk uji render situs Statistika, setel `$env:SITE = 'statistika'`, jalankan `npm.cmd run dev`, lalu buka [localhost:3000](http://localhost:3000). Periksa halaman materi dan latihan di lebar 360 px dan 1280 px. Ulangi untuk `SITE=umum` setelah menghentikan server.

## 2026-12-01 - Fase 3 dan Checkpoint 3

| Mata kuliah | Subbab pilot | Contoh | Latihan | Verifikasi |
|---|---|---:|---:|---|
| MSP | [Teorema Limit Pusat](../content/statistika/msp/materi/07-penarikan-sampel/teorema-limit-pusat.mdx) | 3 | 5, termasuk 3 gratis | 8 hasil berkunci ID dan 400 sel tabel normal baku |
| Kalkulus I | [Luas di antara dua kurva](../content/statistika/kalkulus/materi/07-aplikasi-integral/luas-antara-dua-kurva.mdx) | 3 | 5 | 8 hasil berkunci ID |
| Aljabar Linier | [Kombinasi Linier](../content/statistika/aljabar-linier/materi/03-kombinasi-pembangun-dan-basis/kombinasi-linier.mdx) | 7 | 5 | 12 hasil berkunci ID memakai SymPy |

- Kedua skrip validasi lulus dalam `--pilot` untuk tiga subbab dan 15 soal. `--preview` meluluskan satu subbab dan tepat tiga soal gratis MSP. `validate:soal` tanpa argumen menolak ketiga bank pilot karena setiap bab produksi memerlukan 15 soal.
- Lima uji perubahan pada salinan terisolasi lulus. Validator menolak bank pilot berisi empat soal, hasil Python berbeda, empat soal gratis di pratinjau, pembahasan contoh tanpa Diketahui dan Ditanya, serta ID contoh yang tidak tercakup skrip Python. Pratinjau tetap meluluskan tiga soal gratis saat perubahan hanya mengenai soal berbayar.
- TypeScript 5.9.3 meluluskan pemeriksaan tipe strict untuk validator soal, skema soal, dan parser jawaban numerik.
- [Paket review offline](review-fase-3-offline.zip) memuat [halaman awal review](review-fase-3/index.html), tiga materi, tiga halaman latihan, dan 15 pembahasan. Buka `index.html` setelah mengekstrak ZIP. Paket untuk pemilik ini mencakup 12 soal premium dan disimpan lokal.
- Chrome meluluskan 28 skenario dari isi ZIP yang telah diekstrak, mencakup ketujuh halaman pada lebar 360 dan 1280 piksel dengan tema terang dan gelap. HTTP/HTTPS diblokir. Tautan, 6 gambar atau diagram, 808 rumus, 15 pembahasan, dan penggantian tema lolos. Seluruh halaman bebas dari overflow halaman dan galat browser selama uji. Hasil ini berlaku untuk review offline.
- Pemilik meninjau kedalaman materi, kejelasan langkah, dan gaya di Checkpoint 3 sebelum produksi massal. Catatan sumber yang memerlukan konfirmasi tetap tercatat di matriks cakupan masing-masing mata kuliah.

## 2026-12-02 — Fase 4, pembayaran QRIS Statistika

- Halaman `/beli` memakai gambar QRIS yang diberikan pemilik. Hash SHA-256 berkas publik dan sumber cocok. Dekode lokal membaca nama merchant `Vandy Creative Creator` dan CRC `5830` yang sesuai dengan hasil perhitungan. Gambar asli 1200 × 1700 piksel dan salinan dengan lebar 360, 300, dan 260 piksel dapat dipindai oleh decoder lokal.
- Mode review menggunakan bukti simulasi dan melewati pembayaran. Pengujian pada aplikasi pembayaran di HP pemilik termasuk dalam Checkpoint 4.
- Pengujian ulang `node --conditions=react-server --import tsx --test scripts/test/payments.test.mjs scripts/test/phase4-flow.test.mjs` lulus 4/4. Dengan data simulasi, pengujian mencakup pengajuan bukti, persetujuan dan penolakan, status, pengiriman ulang kode, akses premium, batas perangkat, serta pencabutan lisensi. Panel admin mendukung kedua paket. [Panduan review lokal](REVIEW_FASE_4.md).
- Migrasi `0001_init.sql` dan `0002_admin_order_stats.sql` serta uji `supabase/tests/payment_flow.sql` tersedia untuk pemeriksaan pada PostgreSQL. Uji integrasi di atas menggunakan fixture lokal. Pengiriman SMTP Gmail nyata dan operasi di Supabase produksi masih menunggu konfigurasi layanan.
- Build Statistika dan pemeriksaan TypeScript lulus. Pengujian HTTP pada hasil build menemukan dan memperbaiki masalah materi premium yang hilang dari daftar pembeli. Setelah perbaikan, sesi berlisensi dapat membuka isi materi, navigasi, pencarian dan soal premium. Tamu hanya menerima konten gratis, termasuk pada respons navigasi klien. Pengujian memakai cookie lokal dan mencakup penolakan perangkat atau produk yang tidak cocok.
- Chrome menampilkan komponen halaman pembayaran dan panel admin dengan CSS aplikasi pada 360 dan 1280 piksel tanpa luapan horizontal. Halaman pembayaran menampilkan QRIS pemilik, nama merchant, harga Rp2.000 serta tautan perbesar dan simpan. Panel admin diuji dengan pesanan simulasi.
- Kedua konfigurasi situs lulus `npm.cmd run build`, `npm.cmd run lint`, dan 15 pemeriksaan HTTP tamu per situs. Build memakai Webpack. Di lingkungan Windows ini, `$env:UV_THREADPOOL_SIZE='1'` mengatasi galat sporadis saat pembuatan direktori. Build terakhir tanpa `SITE` mengembalikan keluaran ke Statistika. Manifest rute gratis sekarang dibuat ulang untuk situs yang dipilih saat dev/build. Checkpoint 4 menunggu review pemilik di HP.

## 2026-12-02 — Satu perangkat per lisensi

- Ketetapan pemilik berlaku untuk Statistika dan Umum, termasuk kode manual. Admin dapat mereset perangkat. Setelah reset, permintaan akses berikutnya dari sesi lama ditolak. Untuk lisensi lama, migrasi mempertahankan perangkat yang paling awal terdaftar.
- Uji unit dan integrasi dengan fixture lulus, termasuk masuk ulang, dua perangkat mendaftar bersamaan, batas pada kode manual dan pesanan, serta token lama setelah reset. Pemeriksaan TypeScript lulus. Migrasi 0003 dan uji SQL tersedia. Penerapan dan pengujian pada PostgreSQL asli belum dilakukan.
- Build dan lint lulus untuk kedua situs. Chrome meluluskan enam pemeriksaan halaman masuk, ketentuan, dan lisensi admin pada lebar 360 dan 1280 piksel. Build lokal dikembalikan ke Statistika.

## 2026-12-02 — Verifikasi SQL migrasi dan pembayaran

- Dua suite SQL lulus pada database lokal terisolasi bernama portal_migration_test, menggunakan mesin PostgreSQL 19.0 dalam PGlite 0.6.1. Role dan tabel storage.buckets yang diperlukan disiapkan untuk uji. Ketiga berkas migrasi dijalankan tanpa perubahan.
- single_device_migration.sql meluluskan pemilihan perangkat pertama pada data lama, pemecah seri saat timestamp sama, penolakan perangkat lain serta reset dan pendaftaran perangkat pengganti. payment_flow.sql juga lulus setelah migrasi. Uji ini tidak mencakup pengiriman Gmail atau layanan Storage Supabase yang dihosting.

- Perbaikan formulir pembeli: validasi nama, email, nomor WhatsApp opsional dan persetujuan dipakai bersama oleh formulir dan API. Kesalahan data pembeli ditampilkan di kolom terkait dan bukti yang sudah dipilih dipertahankan setelah koreksi. Delapan uji otomatis lulus. Chrome pada 360 dan 1280 piksel berhasil mengunggah bukti simulasi dan menerima HTTP 201 dengan WhatsApp kosong dan dengan nomor +62 berisi spasi. Launcher review memakai Webpack agar pemrosesan bukti berjalan di Windows.


## 2026-12-03 - Panduan review Checkpoint 4 di Android

- [Panduan review](REVIEW_FASE_4.md#review-di-hp-android-lewat-usb) mencatat port forwarding Chrome melalui USB dan cara memakai tangkapan layar Mode uji sebagai bukti simulasi. Konfigurasi launcher mendengarkan di `127.0.0.1` pada port bawaan `3414`, sehingga review lewat USB dapat memakai URL yang sama di HP dan PC tanpa membuka akses melalui LAN.
- Delapan uji otomatis lulus saat dijalankan ulang dengan `node --conditions=react-server --import tsx --test scripts/test/*.test.mjs scripts/buyer-details.test.ts`.
- Checkpoint 4 masih menunggu pengujian pemilik di HP fisik.


## 2026-12-03 - Checkpoint 4 diterima dan Fase 5 dibuka

- Pemilik menerima alur simulasi Fase 4 setelah review di laptop. Uji HP fisik ditunda. Pemilik mengizinkan produksi materi Fase 5.
- [Serah terima](../SERAH_TERIMA.md) mencatat status, keputusan, batas verifikasi, dan titik mulai untuk agen penerus. Urutan produksi mengikuti K11, dimulai dari MSP, lalu Aljabar Linier dan Kalkulus I.

## Titik lanjut per 3 Desember 2026

MSP 1.2 **Populasi, sampel, dan asal data** sudah tersedia berdasarkan Chapter 1 (1).pdf halaman 7–11. Tiga contoh dan lima latihan lolos verifikasi Python. Build Statistika, pemeriksaan TypeScript dan lint materi lulus. Uji Chrome lokal membuka halaman lewat navigasi, memeriksa lima pembahasan dan memastikan halaman muat di lebar 360 dan 1280 piksel. Bukti tampilan ada di .dev-d/portal-msp-qa. Audit MSP 1.1 dan verifikator angkanya juga tersedia.

**Mulai sesi berikutnya di MSP 1.3 Jenis variabel dan skala pengukuran.** Baca research/msp/outline.md dan halaman sumber yang dipetakan, lalu ikuti docs/04 dan docs/05. Bab 1 kini memiliki 11 latihan dari target minimal 15 untuk bab lengkap. Validasi bank soal penuh masih melaporkan kekurangan jumlah soal pada bab yang sedang diproduksi. Uji laptop telah diterima Faza untuk Checkpoint 4. Uji HP fisik bisa dilakukan saat portal lebih mudah diakses.

## 2026-12-03 - Bab 1 MSP selesai

Bab 1 MSP selesai. Ada 4 subbab, 12 contoh berpembahasan dan 21 latihan. Matriks cakupan mencatat 20 halaman Chapter 1 (1).pdf SELESAI dan 0 PERLU_CEK untuk sumber bab ini. Tambahan sesi ini ialah 1.3 Jenis variabel dan skala pengukuran (hlm. 12–17) dan 1.4 Penataan lembar Excel (hlm. 18–20), masing-masing dengan 3 contoh serta 5 latihan. Hasil hitung kedua subbab lolos verifikasi Python. Navigasi materi memakai urutan subbab dari frontmatter.

**Mulai sesi berikutnya di MSP 2.1 Data kategorik**, bersumber dari Chapter 2 (1).pdf hlm. 1–7. Ikuti research/msp/outline.md untuk tabel frekuensi dan persentase, diagram batang, lingkaran dan Pareto serta persentase kumulatif. Baca dokumen sumber termasuk gambar, lalu perbarui matriks cakupan dan progres setelah pengujian. Validasi bank soal seluruh proyek masih melaporkan kurang dari 15 soal pada tiga bab lain yang sedang diproduksi (Aljabar Linier 03, Kalkulus 07, MSP 07).

Build Statistika, TypeScript dan lint materi lulus. Uji Chrome pada lebar 360 dan 1280 piksel membuka lima pembahasan di masing-masing subbab baru. Urutan menu 1.1 sampai 1.4 dan pengalihan tamu dari materi Excel ke halaman masuk juga sudah diuji.

## 2026-12-03 - MSP 2.1 Data kategorik selesai

MSP 2.1 **Data kategorik** selesai berdasarkan `Chapter 2 (1).pdf` hlm. 1–7 (`1` subbab, `3` contoh berpembahasan, `5` latihan uraian, dan `3` grafik berbayar di `content/statistika/aset-berbayar/msp/`). Matriks cakupan mencatat 7 halaman pertama `Chapter 2 (1).pdf` (`hlm-01` s.d. `hlm-07`) berstatus `SELESAI` dan `0 PERLU_CEK`.

Perbaikan teknis pada sesi ini meliputi pemindahan aset gambar berbayar dari `public/materi/berbayar/` ke `content/statistika/aset-berbayar/msp/` yang disajikan melalui `/materi-berbayar/...` (`unoptimized` di `Gambar`, ditelusuri di `next.config.mjs`, dan dicek di `scripts/validation.mjs`), serta perbaikan `scripts/generate-free-routes.mjs` agar mengabaikan `aset-berbayar` dan direktori `materi` yang belum ada.

Verifikasi yang lulus: `python scripts/verify/msp/02_data-kategorik.py` (7/7 ID cocok), `npm.cmd run lint:materi` (8 materi produksi), `npm.cmd run validate:soal -- --pilot` (15/15 soal pilot), 8/8 uji unit & integrasi pembayaran/akses, serta `npm.cmd run lint` dan `npm.cmd run build` untuk `SITE=umum` dan `SITE=statistika`. `npm.cmd run validate:soal` penuh masih melaporkan kurang dari 15 soal hanya pada 4 bab yang sedang diproduksi (`aljabar-linier/03`, `kalkulus/07`, `msp/02`, `msp/07`). Uji HTTP & Chrome headless lokal (fixture Supabase) pada 1280×900 dan 360×800 memastikan pengalihan tamu (307) dan penolakan aset berbayar (401), pemuatan 3 gambar berbayar, 165 elemen KaTeX, pembukaan seluruh langkah contoh dan 5 pembahasan latihan, serta nol luapan horizontal.

## 2026-12-03 - Rombak UI Editorial, Jalur Cepat UAS, dan MSP 9.1

Menindaklanjuti masukan pemilik proyek terkait tampilan, pendekatan pedagogi yang ramah pembaca, transparansi pemakaian skill, dan prioritas materi pasca-UTS untuk persiapan UAS:

1. **Rombak UI "Editorial Akademik Hangat" (mode terang & gelap)**:
   - Mengganti palet dan komponen di `src/app/portal.css`, `src/app/belajar/[...slug]/reader.css`, `src/components/materi/materi.module.css`, `src/components/latihan/latihan.module.css`, `src/app/uas/uas.module.css`, dan komponen layout (`src/app/page.tsx`, `src/app/belajar/page.tsx`, `src/components/ui/site-header.tsx`, `src/app/belajar/[...slug]/layout.tsx`).
   - Merapikan sidebar reader agar menampilkan label manusiawi (`Daftar Bab & Subbab` dan `Bab N · Judul [UAS]`) alih-alih nama folder slug mentah (`01 pendahuluan`), memperbaiki perataan kiri penjelasan di dalam `<Rumus>`, serta membagi persamaan lebar agar nol luapan horizontal.
2. **Arsitektur Fokus UAS (`/uas`, lencana `ujian: pra-uts | uas`, & filter `?fokus=uas`)**:
   - Menambahkan `src/config/curriculum.ts`, `ujian` pada frontmatter MDX dan metadata bank soal (`MSP` Bab 8–11 & 13, `Aljabar Linier` Bab 2–7 mulai Ruang Vektor, `Kalkulus I` Bab 6–8), halaman hub `/uas`, serta filter `Fokus ujian` pada `BankSoal` dan `/latihan/[matkul]`.
   - Memetakan file arsip UAS dosen di `docs/07_INVENTARIS_SUMBER.md` dan menandai `PERLU_CEK` pada `D:\belajar\Statistika\MSP\UAS MSP 2025.xlsx` Sheet `Soal 3` (cacah responden sakit kepala dari 200 ibu hamil tidak tercantum di file sumber).
3. **Subbab percontohan UAS — MSP 9.1 `Konsep dan prosedur pengujian hipotesis`**:
   - Menambahkan lima komponen bantu pemahaman manusiawi (`<BahasaGampang>`, `<KapanDipakai>`, `<KamusSimbol>`, `<FokusUAS>`, `<CekPaham>`) ke `src/components/materi/index.tsx` dan `docs/04_STANDAR_MATERI.md`, lalu menerapkannya pada `content/statistika/msp/materi/09-uji-hipotesis-satu-sampel/konsep-dan-prosedur-pengujian.mdx` (`3` contoh berpembahasan, `2` grafik berbayar di `content/statistika/aset-berbayar/msp/`, dan `5` latihan di `09-uji-hipotesis-satu-sampel.yaml` termasuk arsip UAS MSP 2025 Soal 1a/1b).
   - Matriks cakupan `content-audit/statistika/msp/coverage.md` mencatat `Chapter 9.pdf` hlm. 1–14 & 50–51, `Chapter09.ppt` slide 1–14 & 50–51, `Pendugaan parameter.ppt` slide 34–35, dan `Pengujian Hipotesis.pptx` slide 1–5 berstatus `SELESAI`.
4. **Skill lokal `.agents/skills` yang diterapkan**:
   - `frontend-design` & `web-design-guidelines` (hirarki tipografi, palet editorial terang/gelap, target sentuh & kontras), `humanizer` (gaya penulisan analogi & penjelasan alami bahasa Indonesia di MSP 9.1), serta `matplotlib` / `scientific-visualization` + `scipy` (`scripts/verify/msp/09_konsep-dan-prosedur-pengujian.py` dan dua gambar PNG editorial).

Verifikasi lulus setelah suntingan akhir: `02_data-kategorik.py` (7/7 ID), `09_konsep-dan-prosedur-pengujian.py` (6/6 ID), `lint:materi` (9 materi produksi), `validate:soal -- --pilot` (15 soal), 8/8 uji unit & integrasi, `npm.cmd run lint`, dan `npm.cmd run build` untuk `SITE=umum` dan `SITE=statistika`. `npm.cmd run validate:soal` penuh masih keluar `1` hanya karena `< 15 soal` pada 5 bab yang belum rampung (`aljabar-linier/03`, `kalkulus/07`, `msp/02`, `msp/07`, `msp/09`). Uji QA v2 (`node .dev-d/portal-msp-qa/qa-v2.mjs`) lulus penuh (`GUEST_SECURITY_PASSED`, `ALL_V2_QA_PASSED`: `/uas`, filter `?fokus=uas`, MSP 9.1 mode terang/gelap 1280px & mobile 360px, `hasDaftarBabLabel: true`, `bab1Count: 1`, `formulaClipsHorizontally: false`, `399` elemen KaTeX, `2` gambar berbayar termuat penuh, `5` pembahasan latihan terbuka, nol galat konsol/HTTP).

**Mulai sesi berikutnya sesuai keputusan review MSP 9.1**: lanjutkan produksi bab prioritas **Fokus UAS** terlebih dahulu (**MSP 9.2 Uji rataan satu sampel ($\sigma$ diketahui & tidak diketahui)** pada `Chapter 9.pdf` hlm. 15–32, lalu selesaikan Bab 9–11 & 13 MSP, Bab 2–7 Aljabar Linier, dan Bab 6–8 Kalkulus I) sebelum menuntaskan bab Pra-UTS (termasuk MSP 2.2).

## 2026-12-04 - Pembaruan Standar Pedagogis, Baseline Git, dan MSP 9.2 Selesai

1. **Git baseline & pembaruan aturan permanen:**
   - Menambahkan pengecualian `.venv/`, `__pycache__/`, `*.pyc`, dan `.pytest_cache/` di `.gitignore`, lalu membuat commit baseline awal (`4cedfde`).
   - Memperketat `AGENTS.md`, `docs/04_STANDAR_MATERI.md`, dan `docs/05_STANDAR_LATIHAN_SOAL.md` (`7fde252`): mengunci standar gaya penulisan pedagogis tutor sebaya (konkret dulu sebelum definisi, bedah makna rumus, jelaskan "kenapa" di setiap langkah, tunjuk jebakan semester 1), melarang tipe `uraian` pada materi produksi baru (wajib auto-verifikasi: `pg`, `isian` numerik + `toleransi` + verifikasi Python, `benar-salah`), serta mewajibkan `git commit` per subbab selesai.
2. **Subbab MSP 9.2 — `Uji Z satu rataan` selesai:**
   - **Materi:** `content/statistika/msp/materi/09-uji-hipotesis-satu-sampel/uji-z-satu-rataan.mdx` (`4` contoh berpembahasan lengkap: berat cokelat dua sisi + *p-value* + SK 95%, tagihan ponsel ekor kanan + konversi tabel `0–z` vs kumulatif + *p-value*, volume air minum kemasan 220 mL Slide 10, dan evaluasi aturan penolakan pengeluaran mahasiswa UNPAD Slide 9; `3` grafik Editorial berbayar di `content/statistika/aset-berbayar/msp/`; catatan cek cepat Excel; dan `6` kesalahan umum).
   - **Bank soal:** `content/statistika/msp/soal/09-uji-hipotesis-satu-sampel.yaml` bertambah `6` soal auto-verifikasi (`msp-09-02-001` s.d. `msp-09-02-006`: `2` PG, `3` isian numerik bertoleransi, `1` benar-salah, `0` uraian). Total Bab 9 kini `11` soal.
   - **Verifikasi Python & Grafik:** `scripts/verify/msp/09_uji-z-satu-rataan.py` (`8/8` ID cocok) dan 3 grafik PNG (`uji-z-dua-sisi-cokelat.png`, `uji-z-ekor-kanan-ponsel.png`, `uji-z-ekor-kiri-unpad.png`) sudah diperiksa visual.
   - **Cakupan:** `content-audit/statistika/msp/coverage.md` diperbarui (`Chapter 9.pdf` hlm. 15–36, `Chapter09.ppt` slide 15–36, dan `Pengujian Hipotesis.pptx` slide 9–10 berstatus `SELESAI`; slide 6–8 berstatus `SEBAGIAN (9.2 SELESAI, 9.3 BELUM)`).
   - **Hasil uji lulus:** `lint:materi` (`10` materi produksi lolos), `validate:soal --pilot` (`15` soal lolos; `validate:soal` penuh 0 error pada seluruh soal 9.2 dan hanya melaporkan 5 bab belum mencapai 15 soal), `lint` & `build` untuk `SITE=umum` dan `SITE=statistika` (memakai `NODE_OPTIONS="--max-old-space-size=1536"` di VPS RAM 1 GB), serta `8/8` uji unit/integrasi lulus.

**Mulai sesi berikutnya di MSP 9.3 (`Uji t satu rataan`)** bersumber dari `Chapter 9.pdf` hlm. 37–43, `Chapter09.ppt` slide 37–43, `Pengujian Hipotesis.pptx` slide 6–8 & 11 (produktivitas karyawan farmasi $n=18$), serta arsip `UAS MSP 2025.xlsx` Soal 1a (BMI wanita bukan perokok). Setelah 9.3 selesai, total soal Bab 9 akan melampaui ambang minimal `15` soal.

## 2026-12-05 - Subbab MSP 10.3 Data Berpasangan Selesai

- Materi baru `content/statistika/msp/materi/10-uji-dua-sampel/data-berpasangan.mdx` ("Data berpasangan (uji t dan selang kepercayaan)", Bab 10 urutan 3, `gratis: false`, estimasi 45 menit): definisi $D_i$ dan $\mu_D$ dengan penegasan arah selisih per contoh, cabang $Z$ bila $\sigma_D$ diketahui, uji $t$ berpasangan $\text{db}=n-1$, selang kepercayaan $\mu_D$, prosedur 7 langkah, catatan Excel ($T.TEST$ berpasangan / $T.INV$), 2 grafik editorial yang sudah ada (`uji-t-berpasangan-komplain-curah-hujan.png`, `uji-t-berpasangan-diet-uas.png`), dan 4 contoh terverifikasi: 001 mudah Customer Service Training ($t=-1{,}6550$, gagal tolak $H_0$ dua sisi $\alpha=0{,}01$), 002 sedang curah hujan UNPAD ($t=0{,}039$, gagal tolak $H_0$), 003 sedang program diet ($\bar{D}=5{,}1$, SK 95% $[4{,}2436; 5{,}9564]$), 004 ujian UAS MSP 2025 Soal 1b–1c ($t=2{,}1461$ menolak $H_0$ ekor kanan; SK 95% dua sisi $[-0{,}0838; 3{,}1838]$ memuat 0 — dibedah kenapa tidak kontradiksi).
- Bank soal `content/statistika/msp/soal/10-uji-dua-sampel.yaml` bertambah 6 soal `msp-10-03-001` s.d. `006` (Bab 10 kini 18 soal): 001 pg tingkat 1 konsep desain berpasangan, 002 benar-salah tingkat 1 derajat bebas, 003 isian tingkat 2 hitungan $t=3{,}00$, 004 pg tingkat 2 hitungan $t=-2{,}40$ ekor kiri, 005 isian tingkat 3 batas bawah SK 95% $6{,}34$, 006 benar-salah tingkat 3 hubungan SK dua sisi vs. uji satu sisi. Tanpa `uraian`.
- Verifikasi: `python3 scripts/verify/msp/10_data-berpasangan.py` lolos (7 kunci cocok); `npm run lint:materi` 15 materi lolos; `npm run validate:soal -- --pilot` 15 soal lolos; `npm run validate:soal` penuh exit 1 hanya karena 4 bab belum rampung <15 soal (aljabar-linier 03, kalkulus 07, msp 02, msp 07) tanpa error soal 10.3; `npm run lint` lolos; build `SITE=umum` dan `SITE=statistika` keduanya lolos. Cek server produksi: `/belajar` 200, subbab baru mengarahkan tamu ke `/masuk` (307), gambar berbayar 401 tanpa lisensi. Cek visual 360px/1280px dengan browser tidak dilakukan (tidak ada Chrome di VM Linux); kedua grafik diperiksa visual terpisah dan label/nilai kritisnya cocok dengan hitungan.
- Cakupan: `Chapter 10.pdf` hlm-22..33, `Chapter10.ppt` slide-22..33, `Pendugaan parameter.ppt` slide-23..28, dan `Pengujian Hipotesis.pptx` slide-22, 25, 26 ditandai SELESAI ke subbab 10.3 (slide-25 sebelumnya salah petak 10.1/10.2, kini diperbaiki). `materi dan pengerjaan soal.pdf` hlm-05 tetap PERLU_CEK karena ekstrak hanya berisi 1 gambar tanpa teks dan butirnya berbagi dengan 10.4. Sumber primer `~/sumber-dosen` tidak tersedia di VM Linux; penulisan memakai ekstrak repo di `research/msp/sumber/` + data UAS yang ter-encode di skrip verifikasi. Skill `courseware-authoring` tidak ditemukan di `.agents/skills/`; gaya mengikuti `AGENTS.md` + `docs/04` dan pola 10.2.
- `AUTOPILOT_QUEUE.md` baris 10.3 dicentang selesai. Titik mulai berikutnya: antrean 10.4 `dua-proporsi-independen` (Bab 10 urutan 4). Commit lokal saja sesuai perintah pemilik (tanpa push).

## 2026-12-05 - Subbab MSP 10.4 Dua Proporsi Independen Selesai

- Materi baru `content/statistika/msp/materi/10-uji-dua-sampel/dua-proporsi-independen.mdx` ("Dua proporsi independen (uji Z dan selang kepercayaan)", Bab 10 urutan 4, `gratis: false`, estimasi 45 menit): penduga titik $p_1-p_2$ bagi $\pi_1-\pi_2$, syarat pendekatan normal $n_1\pi_1, n_1(1-\pi_1), n_2\pi_2, n_2(1-\pi_2) \ge 5$ (dicek via $\bar{p}$ untuk uji / $p_1,p_2$ untuk selang), uji $Z$ berproporsi gabungan $\bar{p}=(X_1+X_2)/(n_1+n_2)$ khusus $H_0:\pi_1=\pi_2$ (termasuk catatan varian patokan tak-nol), selang kepercayaan ber-SE tak tergabung, bedah kenapa uji memakai pooled sedangkan selang unpooled, prosedur 7 langkah, catatan Excel ($NORM.S.DIST$/$NORM.S.INV$), 2 grafik editorial baru (`uji-z-dua-proporsi-dua-sisi.png`, `sk-dua-proporsi-tikus-ujian.png`), dan 4 contoh terverifikasi: 001 mudah Adaptasi dua cabang ($Z=2{,}8284$, tolak $H_0$ dua sisi), 002 sedang Proposition A sumber ($Z=-1{,}3101$, gagal tolak $H_0$), 003 sedang tikus viral infection sumber (SK 95% $[0{,}0499; 0{,}4301]$ arah perlakuan dikurangi kontrol; arah literal Grup 1$-$Grup 2 dan jembatan notasi $\pi$ vs $p$ dibedah eksplisit), 004 ujian Adaptasi ($Z=1{,}9069$ menolak $H_0$ ekor kanan; SK 95% dua sisi $[-0{,}0024; 0{,}3024]$ memuat 0 — dibedah kenapa tidak kontradiksi).
- Skrip verifikasi baru `scripts/verify/msp/10_dua-proporsi-independen.py` (scipy `norm`, mendukung `--details`/`--render-charts`) menghitung semua angka contoh dan soal hitungan; kedua PNG diperiksa visual dan label/nilai kritis/keputusannya cocok dengan hitungan.
- Bank soal `content/statistika/msp/soal/10-uji-dua-sampel.yaml` bertambah 6 soal `msp-10-04-001` s.d. `006` (Bab 10 kini 24 soal): 001 pg tingkat 1 konsep galat baku gabungan, 002 benar-salah tingkat 1 galat baku selang, 003 isian tingkat 2 hitungan $Z=2{,}45$, 004 pg tingkat 2 hitungan $Z=2{,}00$ ekor kanan, 005 isian tingkat 3 batas bawah SK 95% $0{,}0174$, 006 benar-salah tingkat 3 hubungan uji satu sisi vs. selang dua sisi. Tanpa `uraian`.
- Verifikasi: `python3 scripts/verify/msp/10_dua-proporsi-independen.py` lolos (7 kunci cocok); `npm run lint:materi` 16 materi lolos; `npm run validate:soal -- --pilot` 15 soal lolos; `npm run validate:soal` penuh hanya melaporkan 4 bab belum rampung <15 soal (aljabar-linier 03, kalkulus 07, msp 02, msp 07) tanpa error soal 10.4; `npm run lint` lolos; build `SITE=umum` dan `SITE=statistika` keduanya lolos. Cek server produksi: `/belajar` 200, subbab baru mengarahkan tamu ke `/masuk` (307), gambar berbayar 401 tanpa lisensi. Cek visual 360px/1280px dengan browser tidak dilakukan (tidak ada Chrome di VM Linux); kedua grafik diperiksa visual terpisah.
- Cakupan: `Chapter 10.pdf` hlm-34..42, `Chapter10.ppt` slide-34..42, dan `Pendugaan parameter.ppt` slide-29..33 (23 baris) ditandai SELESAI ke subbab 10.4. `materi dan pengerjaan soal.pdf` hlm-05 tetap PERLU_CEK dengan catatan diperbarui: subbab 10.3 dan 10.4 sudah selesai, tetapi sumber gambar-saja belum terverifikasi karena file render `hlm-05.png` tidak ditemukan di repo/VM. Sumber primer `~/sumber-dosen` tidak tersedia di VM Linux; penulisan memakai ekstrak repo di `research/msp/sumber/` + skrip verifikasi. Skill `courseware-authoring` tidak ditemukan di `.agents/skills/`; gaya mengikuti `AGENTS.md` + `docs/04` dan pola 10.3.
- `AUTOPILOT_QUEUE.md` baris 10.4 dicentang selesai. Titik mulai berikutnya: antrean 10.5 `uji-kesamaan-ragam` (Bab 10 urutan 5). Commit lokal saja di branch `bot-msp` sesuai perintah pemilik (tanpa push; bundle disiapkan agen utama).

## 2026-12-05 - Subbab MSP 10.5 Uji Kesamaan Ragam Selesai

- Materi baru `content/statistika/msp/materi/10-uji-dua-sampel/uji-kesamaan-ragam.mdx` ("Uji kesamaan ragam (uji F dua ragam)", Bab 10 urutan 5, `gratis: false`, estimasi 45 menit): statistik $F = s_1^2/s_2^2$ dengan dua derajat bebas (pembilang $n_1-1$, penyebut $n_2-1$), cara membaca tabel $F$ (kolom pembilang, baris penyebut), nilai kritis $F_U$ dan $F_L = 1/F_U^{*}$ berderajat bebas ditukar, tiga arah hipotesis, prosedur 7 langkah, jembatan konvensi label tetap (Chapter 10) vs ragam lebih besar di atas (slide UNPAD), catatan Excel ($F.INV.RT$/$F.INV$/$F.DIST.RT$/$F.TEST$), ringkasan Bab 10 dari hlm. 52–53, 2 grafik editorial baru (`uji-f-dua-ragam-dua-sisi.png`, `uji-f-dua-ragam-ekor-kiri-ujian.png`), dan 4 contoh terverifikasi: 001 mudah Adaptasi dua lini pengisian ($F=4{,}0000$, tolak $H_0$ dua sisi), 002 sedang NYSE vs NASDAQ sumber ($F=1{,}2559$, gagal tolak $H_0$; tabel dosen $F_U=2{,}33$, $F_L=0{,}41$), 003 sedang Adaptasi mesin baru ekor kiri ($F=0{,}3600$, tolak $H_0$), 004 ujian Adaptasi uji $F$ lalu *pooled* $t$ ($F=1{,}4400$ gagal tolak ragam; $t=2{,}2904$ tolak $H_0$ rataan, jalur Welch memberi keputusan sama).
- Skrip verifikasi baru `scripts/verify/msp/10_uji-kesamaan-ragam.py` (scipy `stats.f`, mendukung `--details`/`--render-charts`) menghitung semua angka contoh dan soal hitungan termasuk *p-value* dan cek konsistensi rujukan $F$ di MDX 10.2 ($F_{0{,}025;\,11,14}=3{,}0946$ dan $F_{0{,}025;\,9,9}=4{,}0260$); kedua PNG diperiksa visual dan label/nilai kritis/keputusannya cocok dengan hitungan.
- Bank soal `content/statistika/msp/soal/10-uji-dua-sampel.yaml` bertambah 6 soal `msp-10-05-001` s.d. `006` (Bab 10 kini 30 soal): 001 pg tingkat 1 konsep statistik $F$ dan derajat bebas, 002 benar-salah tingkat 1 rumus $F_L$ berderajat bebas tertukar, 003 isian tingkat 2 hitungan $F=2{,}25$, 004 pg tingkat 2 hitungan $F=4{,}00$ dua sisi, 005 isian tingkat 3 batas bawah $F_L=0{,}4154$, 006 benar-salah tingkat 3 batas tafsir gagal menolak uji $F$ untuk pilihan *pooled*. Tanpa `uraian`.
- Verifikasi: `python3 scripts/verify/msp/10_uji-kesamaan-ragam.py` lolos (7 kunci cocok); `npm run lint:materi` 17 materi lolos; `npm run validate:soal -- --pilot` 15 soal lolos; `npm run validate:soal` penuh hanya melaporkan 4 bab belum rampung <15 soal (aljabar-linier 03, kalkulus 07, msp 02, msp 07) tanpa error soal 10.5; `npm run lint` lolos; build `SITE=umum` dan `SITE=statistika` keduanya lolos. Cek server produksi: `/belajar` 200, subbab baru mengarahkan tamu ke `/masuk` (307), kedua gambar berbayar 401 tanpa lisensi. Cek visual 360px/1280px dengan browser tidak dilakukan (tidak ada Chrome di VM Linux); kedua grafik diperiksa visual terpisah.
- Cakupan: `Chapter 10.pdf` hlm-43..53, `Chapter10.ppt` slide-43..53, dan `Pengujian Hipotesis.pptx` slide-21 (23 baris) ditandai SELESAI ke subbab 10.5, termasuk ringkasan Bab 10 (hlm-52..53/slide-52..53) yang dicakup kotak ringkasan bab di MDX. `materi dan pengerjaan soal.pdf` hlm-06 dan hlm-07 tetap PERLU_CEK dengan catatan diperbarui: subbab 10.2 dan 10.5 sudah selesai, tetapi sumber gambar-saja belum terverifikasi karena file render `hlm-06.png`/`hlm-07.png` tidak ditemukan di repo/VM. Sumber primer `~/sumber-dosen` tidak tersedia di VM Linux; penulisan memakai ekstrak repo di `research/msp/sumber/` + skrip verifikasi. Skill `courseware-authoring` tidak ditemukan di `.agents/skills/`; gaya mengikuti `AGENTS.md` + `docs/04` dan pola 10.4.
- `AUTOPILOT_QUEUE.md` baris 10.5 dicentang selesai. Titik mulai berikutnya: antrean 11.1–11.2 `anova-satu-arah` (Bab 11). Commit lokal saja di branch `bot-msp` sesuai perintah pemilik (tanpa push; bundle disiapkan agen utama setelah subbab berikutnya).

## 2026-12-05 - Subbab MSP 11.1–11.2 ANOVA Satu Arah Selesai

- Materi baru `content/statistika/msp/materi/11-analisis-ragam/anova-satu-arah.mdx` ("ANOVA satu arah (uji F dan tabel ANOVA)", Bab 11 urutan 1, `gratis: false`, estimasi 60 menit, folder Bab 11 baru; Bab 11 sudah terdaftar di `src/config/curriculum.ts` sehingga tidak perlu registrasi config tambahan): faktor/taraf/unit percobaan/perlakuan dan desain acak lengkap, kenapa ANOVA bukan uji $t$ berulang (peluang galat keluarga $1 - (0{,}95)^3 \approx 0{,}1426$ untuk tiga uji), hipotesis $H_0: \mu_1 = \dots = \mu_c$ melawan $H_1$ tidak semua sama, partisi $SST = SSA + SSW$ (rumus definisi + rumus hitung berfaktor koreksi), derajat bebas $(c - 1, n_T - c, n_T - 1)$, $MSA$/$MSW$, statistik $F = MSA/MSW$ yang selalu ekor kanan, tabel ANOVA lengkap, prosedur 7 langkah, catatan Excel *Anova: Single Factor*, asumsi sebatas pengantar sumber (uji lanjut dan pemeriksaan asumsi formal ditunda ke 11.3), 2 grafik editorial baru (`anova-satu-arah-sebaran-club.png`, `anova-satu-arah-kurva-f.png`), dan 4 contoh terverifikasi: 001 mudah Adaptasi tiga metode belajar ($F = 27{,}0000$, tolak $H_0$), 002 sedang tiga club golf sumber ($F = 25{,}2755$, tolak $H_0$; tabel dosen $F_U = 3{,}89$, *p-value* $4{,}99 \times 10^{-5}$), 003 sedang Adaptasi membaca tabel ANOVA jadi empat merek ban ($F = 3{,}0000$, gagal menolak $H_0$), 004 ujian Adaptasi tiga metode pelatihan $n$ tak sama ($F = 33{,}2000$, tolak $H_0$ dengan batas tafsir pasangan yang dibedah eksplisit).
- Skrip verifikasi baru `scripts/verify/msp/11_anova-satu-arah.py` (scipy `stats.f`, mendukung `--details`/`--render-charts`) menghitung ANOVA dari data mentah dan dari tabel ringkasan, termasuk cek $SST = SSA + SSW$ dan kesetaraan rumus hitung; kedua PNG diperiksa visual dan label/nilai kritis/keputusannya cocok dengan hitungan.
- Bank soal baru `content/statistika/msp/soal/11-analisis-ragam.yaml` berisi 6 soal `msp-11-01-001` s.d. `006` (Bab 11 kini 6 soal): 001 pg tingkat 1 konsep $H_1$, 002 benar-salah tingkat 1 batas tafsir penolakan $H_0$, 003 isian tingkat 2 hitungan $F = 6{,}75$, 004 pg tingkat 2 hitungan $F = 3{,}00$ gagal menolak, 005 isian tingkat 3 hitungan $F = 11{,}00$ bergrand mean tertimbang, 006 benar-salah tingkat 3 batas tafsir gagal menolak. Tanpa `uraian`.
- Verifikasi: `python3 scripts/verify/msp/11_anova-satu-arah.py` lolos (7 kunci cocok); `npm run lint:materi` 18 materi lolos (Bab 11 ikut terhitung); `npm run validate:soal -- --pilot` 15 soal lolos; `npm run validate:soal` penuh exit 1 hanya karena 5 bab belum mencapai 15 soal (aljabar-linier 03, kalkulus 07, msp 02, msp 07, dan Bab 11 yang baru berisi 6 soal) tanpa error soal 11.1–11.2; `npm run lint` lolos; build `SITE=umum` dan `SITE=statistika` keduanya lolos. Cek server produksi: `/belajar` 200, subbab Bab 11 baru mengarahkan tamu ke `/masuk` (307), kedua gambar berbayar 401 tanpa lisensi. Cek visual 360px/1280px dengan browser tidak dilakukan (tidak ada Chrome di VM Linux); kedua grafik diperiksa visual terpisah.
- Cakupan: `Chapter 11.pdf` hlm-01..28 dan `Chapter11.ppt` slide-01..33 (61 baris) ditandai SELESAI ke subbab 11.1–11.2. Data `UAS MSP 2025.xlsx` Soal 2a yang disebut antrean tidak ditemukan ekstraknya di repo (berkas hanya disebut di `docs/07_INVENTARIS_SUMBER.md`, tidak ada folder ekstraknya di `research/msp/sumber/`), sehingga contoh tingkat ujian memakai adaptasi terverifikasi dan angka UAS tidak dikarang. Sumber primer `~/sumber-dosen` tidak tersedia di VM Linux; penulisan memakai ekstrak repo di `research/msp/sumber/` + skrip verifikasi. Skill `courseware-authoring` tidak ditemukan di `.agents/skills/`; gaya mengikuti `AGENTS.md` + `docs/04` dan pola 10.5.
- `AUTOPILOT_QUEUE.md` baris 11.1–11.2 dicentang selesai. Titik mulai berikutnya: antrean 11.3 `uji-lanjut-tukey-dan-asumsi` (Bab 11). Commit lokal saja di branch `bot-msp` sesuai perintah pemilik (tanpa push; bundle disiapkan agen utama).

## 2026-12-05 - Subbab MSP 11.3 Uji Lanjut Tukey dan Asumsi Selesai

- Materi baru `content/statistika/msp/materi/11-analisis-ragam/uji-lanjut-tukey-dan-asumsi.mdx` ("Uji lanjut Tukey dan asumsi ANOVA (Tukey–Kramer dan Levene)", Bab 11 urutan 2, `gratis: false`, estimasi 60 menit): syarat masuk uji lanjut (hanya sesudah ANOVA menolak $H_0$), prosedur Tukey–Kramer (selisih absolut semua pasangan, $Q_U$ rentang terstudentisasi dari tabel E.9, *critical range* Kramer untuk $n$ sama dan tak sama), tiga asumsi ANOVA (keacakan/kebebasan, normalitas, kesamaan ragam), uji Levene berbasis **median** sesuai sumber (ANOVA atas $Z_{ij} = |X_{ij} - \text{median}_j|$, termasuk jembatan ke uji $F$ dua ragam Subbab 10.5 untuk $c = 2$), prosedur 7 langkah, catatan lembar hitung JUNA, 2 grafik editorial baru (`tukey-kramer-selisih-club.png`, `levene-club-simpangan-absolut.png`), dan 4 contoh terverifikasi: 001 mudah Adaptasi tiga metode belajar (*critical range* $2{,}5052$, semua pasangan signifikan), 002 sedang Tukey tiga club golf sumber (*critical range* 5% $16{,}2980$, sumber $16{,}285$; semua pasangan signifikan pada 5%, pasangan Club 2–Club 3 tidak signifikan pada 1%), 003 sedang Levene club sumber/JUNA ($F_{\text{Levene}} = 0{,}0924$, gagal menolak $H_0$ ragam sama), 004 ujian Adaptasi alur lengkap ANOVA $\rightarrow$ Tukey–Kramer $\rightarrow$ Levene dengan $n$ tak sama (*critical range* terbesar $2{,}5831$; ketiga pasangan signifikan; Levene $F = 0{,}1026$ gagal menolak).
- Skrip verifikasi baru `scripts/verify/msp/11_uji-lanjut-tukey-dan-asumsi.py` (scipy `studentized_range` untuk $Q_U$ dan `stats.levene` sebagai cek silang hitungan manual, mendukung `--details`/`--render-charts`) menghitung semua angka contoh dan soal hitungan, termasuk perbandingan $Q_U$ tabel dosen vs. scipy; kedua PNG diperiksa visual dan label/batas/keputusannya cocok dengan hitungan (satu perbaikan label grafik Levene dilakukan lalu render ulang).
- Bank soal `content/statistika/msp/soal/11-analisis-ragam.yaml` bertambah 6 soal `msp-11-02-001` s.d. `006` (Bab 11 kini 12 soal): 001 pg tingkat 1 konsep syarat masuk Tukey–Kramer, 002 benar-salah tingkat 1 *critical range* pada $n$ tak sama, 003 isian tingkat 2 hitungan *critical range* $7{,}54$, 004 pg tingkat 2 hitungan *critical range* $16{,}29$ dengan keputusan pasangan, 005 isian tingkat 3 hitungan $F_{\text{Levene}} = 0{,}80$, 006 benar-salah tingkat 3 batas tafsir gagal menolak Levene. Tanpa `uraian`.
- Verifikasi: `python3 scripts/verify/msp/11_uji-lanjut-tukey-dan-asumsi.py` lolos (7 kunci cocok); `npm run lint:materi` 19 materi lolos; `npm run validate:soal -- --pilot` 15 soal lolos; `npm run validate:soal` penuh exit 1 hanya karena 5 bab belum mencapai 15 soal (aljabar-linier 03, kalkulus 07, msp 02, msp 07, dan Bab 11 yang kini berisi 12 soal) tanpa error soal 11.3; `npm run lint` lolos; build `SITE=umum` dan `SITE=statistika` keduanya lolos (satu perbaikan parse MDX pada atribut `latex` dan sel tabel nilai absolut dilakukan lalu build diulang sampai lolos). Cek server produksi: `/belajar` 200, subbab baru mengarahkan tamu ke `/masuk` (307), kedua gambar berbayar 401 tanpa lisensi. Cek visual 360px/1280px dengan browser tidak dilakukan (tidak ada Chrome di VM Linux); kedua grafik diperiksa visual terpisah.
- Cakupan: `Chapter 11.pdf` hlm-29..34, `Chapter11.ppt` slide-34..41, dan `CHAPTER 11 JUNA MANTAP.xlsx` lembar-01 (15 baris) ditandai SELESAI ke subbab 11.3. Data `UAS MSP 2025.xlsx` Soal 2b yang disebut antrean tidak ditemukan ekstraknya di repo (pencarian menyeluruh `UAS`/`Soal 2` di `research/msp/` hanya menemukan soal Chapter 5), sehingga contoh tingkat ujian memakai adaptasi terverifikasi dan angka UAS tidak dikarang. Dua selisih penulisan pada lembar JUNA dicatat jujur di materi: label $Q_U$ tertulis db "112" (maksudnya 12) dan $F(0{,}01;\,2;\,12)$ tertulis $8{,}93$ (nilai eksak $6{,}9266$); keduanya tidak mengubah keputusan Contoh 2 dan 3. Sumber primer `~/sumber-dosen` tidak tersedia di VM Linux; penulisan memakai ekstrak repo di `research/msp/sumber/` + skrip verifikasi. Skill `courseware-authoring` tidak ditemukan di `.agents/skills/`; gaya mengikuti `AGENTS.md` + `docs/04` dan pola 11.1–11.2.
- `AUTOPILOT_QUEUE.md` baris 11.3 dicentang selesai. Titik mulai berikutnya: antrean 11.4 `anova-dua-arah` (Bab 11). Commit lokal saja di branch `bot-msp` sesuai perintah pemilik (tanpa push; bundle disiapkan agen utama).
