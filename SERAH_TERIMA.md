# Serah terima Portal Belajar

Status per 3 Desember 2026. Pemilik menerima Checkpoint 4 setelah mencoba alur simulasi di laptop dan mengizinkan Fase 5. Uji Android fisik ditunda. Titik kerja berikutnya adalah produksi materi per subbab mengikuti outline dan matriks cakupan.

## Mulai di sini

Repositori kerja Windows berada di `D:\belajar\portal-belajar`. Baca [AGENTS.md](AGENTS.md), [prompt kerja](PROMPT_UNTUK_AGENT.md), [keputusan produk](docs/01_PRODUK_DAN_SCOPE.md), [catatan progres](docs/PROGRESS.md), dan [inventaris sumber lama](docs/07_INVENTARIS_SUMBER.md), dan [roadmap serta kriteria selesai](docs/08_ROADMAP_DAN_DEFINITION_OF_DONE.md). Lampiran inventaris memperinci sumber dan pekerjaan tersisa.

Pastikan sesi benar-benar terhubung ke Windows dan dapat membaca drive D. Sesi Linux cloud sebelumnya tidak dapat membaca drive tersebut. Beralihlah ke lingkungan Windows sebelum mengklaim pekerjaan lokal telah diperiksa. Sebuah pratinjau statis atau ZIP dapat lebih lama dari aplikasi. Cocokkan jenis artefak, versi konten, dan URL dengan tugas sebelum menggunakannya sebagai bukti.

## Keputusan produk dan alur akses

Satu basis kode memakai `SITE=statistika` atau `SITE=umum`. Ambil konfigurasi dari `src/config/sites.ts`. Prioritasnya materi dan latihan. Kalkulator, lab, simulasi pembelajaran, dan AI memerlukan persetujuan setelah fungsi inti siap.

Pembayaran manual memakai QRIS statis, unggah bukti, verifikasi admin, dan kode akses melalui email. Statistika menampilkan Rp2.000 pada halaman yang telah diuji. Satu lisensi mengizinkan satu perangkat pada kedua situs, termasuk kode manual. Admin bisa mereset perangkat. Sesudah reset, sesi lama kehilangan akses pada permintaan berikutnya. Migrasi data lisensi lama mempertahankan perangkat yang terdaftar paling awal.

Gunakan TypeScript strict dan konfigurasi yang mengizinkan pergantian hosting. Database dan penyimpanan berkas menggunakan Supabase. Kunci service role dan secret hanya tersedia di modul server yang memakai `import "server-only"`. Periksa bahwa `.env.local` terabaikan. Lindungi konten premium di semua permukaan, termasuk navigasi, pencarian, sitemap, rute, dan data yang dikirim ke klien.

| Keputusan | Pilihan pemilik |
|---|---|
| K1 | Ruang Statistika dan Ruang Umum |
| K2 | Review lokal. Uji kelayakan hosting untuk penggunaan berbayar masih perlu dikonfirmasi dan keputusan produksi diambil di Fase 6. |
| K3 | Gmail SMTP khusus proyek |
| K4 | Telegram teks saja |
| K5 | Lisensi tanpa kedaluwarsa secara default |
| K6 | Satu perangkat per lisensi, dengan reset oleh admin |
| K7 | Subbab pertama dan tiga soal per mata kuliah sebagai pratinjau |
| K8 | QRIS pemilik untuk penggunaan nyata dan data contoh untuk pengembangan |
| K9 | Inventaris dan pencocokan RPS di Fase 1, konfirmasi celah dengan pemilik |
| K10 | Subdomain hosting |
| K11 | Urutan produksi MSP, Aljabar Linier, lalu Kalkulus I |

## Cara menulis materi Fase 5

- Kerjakan satu subbab per langkah. Ikuti sumber primer dosen berupa PDF, slide, dan foto papan tulis. HTML lama menjadi sumber soal dan pembanding verifikasi. Pertahankan semua definisi, teorema, sifat, rumus, contoh, latihan, serta catatan. Tambah halaman jika diperlukan.
- Catat masing-masing unit dalam `content-audit/<site>/<matkul>/coverage.md`. Tandai sumber kabur atau ambigu dengan `PERLU_CEK` dan minta konfirmasi pemilik. Pelihara tautan sumber dan nomor halaman agar pemeriksaan bisa diulang.
- Jelaskan untuk pembaca pemula. Awali contoh dengan **Diketahui** dan **Ditanya**, jelaskan alasan memilih metode, lalu tampilkan satu transformasi per baris sampai jawaban. Gunakan pecahan vertikal dengan KaTeX. Hindari simpulan instan dan frasa yang menggantikan langkah.
- Pada MSP, tabel Z memakai luas antara 0 dan z untuk z positif. Gambar kurva, tandai batas, arsir daerah yang ditanyakan, lalu jelaskan simetri serta penjumlahan atau pengurangan luas sebelum membaca tabel. Jangan mencampur nilai luas 0–z dengan peluang kumulatif.
- Pada Aljabar Linier, tulis baris target terlebih dahulu pada operasi baris, misalnya `R_2 \leftarrow R_2 - 3R_1`. Tunjukkan matriks setelah setiap perubahan. Pada Kalkulus, gambar atau tandai batas jika grafik diperlukan untuk memahami soal.
- Hubungkan angka hasil ke ID verifikasi Python di `scripts/verify`. Cocokkan output Python dengan MDX, YAML soal, dan angka yang ditampilkan. Gunakan ketentuan produksi lima soal per subbab serta 15 per bab. Pilot dan pratinjau sengaja punya mode validasi masing-masing.
- Gunakan alat, skill proyek, dan skill relevan dalam cakupan persetujuan pemilik. Untuk pembagian model yang diizinkan, jalankan implementasi, instalasi, dan perubahan dengan GPT‑6.2‑Sol. Gunakan GPT‑6.2‑Astra untuk rencana, audit, serta verifikasi. Laporkan saat model yang diminta tidak tersedia.

## Peta kerja dan hasil uji

| Bagian | Bukti dan lokasi |
|---|---|
| Outline MSP | [Outline](research/msp/outline.md), 56 subbab dan 847 unit sumber. Presentasi primer Bab 5/6 dan cakupan resmi Bab 12 masih perlu dicek. |
| Outline Aljabar Linier | [Outline](research/aljabar-linier/outline.md), 103 baris cakupan. Redaksi PR3 serta nomor latihan transformasi masih perlu dicek. |
| Outline Kalkulus I | [Outline](research/kalkulus/outline.md), 29 subbab dalam delapan bab. Empat baris bertanda PERLU_CEK. |
| Pilot MSP | Teorema Limit Pusat, tiga contoh, lima latihan, tiga latihan gratis, dan tabel normal baku. |
| Pilot Kalkulus I | Luas di antara dua kurva, tiga contoh dan lima latihan. |
| Pilot Aljabar Linier | Kombinasi Linier, tujuh contoh dan lima latihan. |
| Review offline pilot | `docs/review-fase-3-offline.zip` dan `docs/review-fase-3/index.html`. Paket memuat pembahasan premium untuk review pemilik. |
| Implementasi | `src/`, `content/`, `content-audit/`, `scripts/`, `supabase/`, dan `.env.example`. Baca dokumentasi Next.js di `node_modules/next/dist/docs/` sebelum mengubah kode. |
| Review pembayaran | [Panduan Fase 4](docs/REVIEW_FASE_4.md). Mode uji memakai fixture lokal serta email yang dicatat di terminal. |
| Uji database | Tiga migrasi dan suite SQL pembayaran serta perangkat tunggal telah diuji di PostgreSQL lokal terisolasi melalui PGlite. Integrasi produksi dengan Supabase dan Gmail menunggu konfigurasi. |

Catatan build dan lint terakhir untuk kedua situs tersedia di `docs/PROGRESS.md`. Chrome pada lebar 360 dan 1280 piksel telah dipakai memeriksa halaman pembayaran dan beberapa alur admin. Pengujian aplikasi terpisah dari pengujian versi pratinjau statis. Uji otomatis terakhir pada Fase 4 lulus 8 dari 8.

## Roadmap setelah Checkpoint 4

1. Fase 5 memproduksi materi satu subbab per langkah. Laporkan jumlah subbab, contoh, soal, dan status cakupan setiap bab. Setelah seluruh bab siap, susun lembar rumus dan lengkapi bank soal. Checkpoint 5 berlaku per mata kuliah dan meminta cakupan penuh atau jawaban pemilik untuk butir PERLU_CEK.
2. Fase 6 memverifikasi akses publik dan premium, tampilan HP, Lighthouse, konsol browser, hosting, domain, layanan produksi, dan kesiapan peluncuran. Uji fisik HP masih termasuk pekerjaan sebelum peluncuran. Checkpoint 6 adalah keputusan peluncuran.
3. Fase 7 mengisi dan menerbitkan Ruang Umum dengan produk terpisah. Mata kuliah sasaran ialah Agama, PPKn, Pancasila, dan Bahasa Indonesia.
4. Fase 8 hanya berjalan atas persetujuan pemilik, setelah fungsi inti selesai.

## Evaluasi cara kerja sebelumnya

- Sesi Linux cloud tidak punya akses ke drive D dan tidak dapat memverifikasi workspace pemilik. Pemeriksaan akses lingkungan seharusnya dilakukan sebelum membuka atau mengubah berkas. Jika executor terputus, simpan rancangan sementara dan terapkan pada workspace Windows setelah sambungan pulih.
- Pratinjau lama sempat menjadi acuan meski kode dan konten aktif telah berubah. Ini membuat review sulit ditafsirkan. Saat menawarkan review gunakan artefak yang sesuai, sertakan versi atau tanggal dan jelaskan berkas yang benar-benar diuji.
- Instalasi dependensi sempat terhambat oleh registry dan cache lokal yang belum lengkap. Uji statis tetap bisa membantu, tetapi laporan harus menyebutkan ruang lingkupnya dan build baru dinyatakan lulus setelah terminal mengonfirmasi hasil.
- Materi HTML lama ditolak karena terlalu singkat, sulit dibaca, dan melewatkan langkah hitungan. Bandingkan tiap unit dengan sumber dosen dan baca hasil render seperti pembaca pemula sebelum menyatakan subbab selesai.

## Perintah Windows

Gunakan `npm.cmd` dan `npx.cmd` dari PowerShell. Jalankan alat yang sudah tersedia. Semua pemasangan baru, cache, berkas sementara instalasi, profil khusus, hasil ekstraksi dan keluaran baru proyek harus berada di D. Sebelum memasang dependensi, periksa tujuan setiap alat. Gunakan instruksi di `docs/PROGRESS.md` atau periksa `scripts/dev-d.ps1`.

```powershell
Set-Location D:\belajar\portal-belajar
$env:TEMP = Join-Path $PWD '.dev-d\tmp'
$env:TMP = $env:TEMP
$env:npm_config_cache = Join-Path $PWD '.dev-d\npm-cache'
$env:npm_config_prefix = Join-Path $PWD '.dev-d\npm-global'
$env:npm_config_userconfig = Join-Path $PWD '.dev-d\npmrc'
$env:PIP_CACHE_DIR = Join-Path $PWD '.dev-d\pip-cache'
$env:NEXT_TELEMETRY_DISABLED = '1'
New-Item -ItemType Directory -Force -Path $env:TEMP, $env:npm_config_cache, $env:npm_config_prefix, $env:PIP_CACHE_DIR | Out-Null

npm.cmd run lint:materi -- --pilot
npm.cmd run validate:soal -- --pilot
node --conditions=react-server --import tsx --test scripts/test/*.test.mjs scripts/buyer-details.test.ts
foreach ($site in 'statistika', 'umum') {
    $env:SITE = $site
    npm.cmd run lint
    if ($LASTEXITCODE -ne 0) { throw "Lint gagal untuk $site" }
    npm.cmd run build
    if ($LASTEXITCODE -ne 0) { throw "Build gagal untuk $site" }
}
Remove-Item Env:SITE
```

Jalankan skrip Python yang terdaftar pada [panduan verifikasi](scripts/verify/README.md). Untuk pemeriksaan produksi gunakan validator tanpa `--pilot` sesuai cakupan produksi. Periksa tampilan lebar 360 dan 1280 piksel. Pada Windows, catatan progres merekam bahwa `UV_THREADPOOL_SIZE=1` mengatasi galat sporadis pembuatan direktori ketika build. Launcher pembayaran memakai Webpack dalam mode dev dan mengikat alamat loopback 127.0.0.1.

## Git, layanan, dan checkpoint

Per 3 Desember, Git lokal telah diinisialisasi dan belum memiliki commit awal ataupun remote. Berkas proyek masih ada di ruang kerja lokal. Periksa lagi dengan `git status -sb`, `git log -1 --oneline`, dan `git remote -v` sebelum penyerahan berikutnya. GitHub wajib private. Jaga sumber premium, paket review lokal, bukti pembayaran, sandi, dan konfigurasi produksi selama membuat snapshot atau menyelaraskan repo. Konfirmasi akses dan status repo private sebelum push.

Lihat [persiapan layanan](docs/09_PERSIAPAN_LAYANAN.md) untuk Supabase, Gmail SMTP, Telegram opsional dan QRIS. Simulasi lokal tidak membuktikan pengiriman Gmail nyata atau operasi Storage Supabase yang dihosting. Jadwalkan verifikasi hosting dan layanan produksi sesuai roadmap. Pastikan migrasi diuji sebelum penerapan produksi dan periksa batas akses langsung setelah deploy. Uji Android yang ditunda dapat memakai panduan USB dengan akses localhost.

Perbarui `docs/PROGRESS.md` setiap akhir sesi. Berhenti pada checkpoint pemilik berikutnya. Saat melaporkan hasil, bedakan bukti uji unit, fixture, SQL lokal, build, tampilan browser, dan layanan produksi.

## Pesan untuk agen penerus

> Lanjutkan Portal Belajar Fase 5 dari workspace Windows di drive D. Baca AGENTS, serah terima, progres, outline, cakupan, dan sumber dosen. Pilih satu subbab sesuai urutan dan kerjakan seluruh isinya sampai hasil numerik serta tampilan terverifikasi. Catat celah sumber, hasil pemeriksaan, dan pekerjaan berikutnya. Simpan batas tahap serta privasi materi berbayar. Pemilik sudah menerima Checkpoint 4 melalui laptop dan menunda uji Android.

## Lampiran inventaris

Gunakan inventaris serah terima untuk menelusuri rute, struktur repositori, sumber, dan tahap yang belum selesai.

## Lampiran inventaris teknis Portal Belajar

Akar proyek Windows adalah `D:\belajar\portal-belajar`. Jalankan perintah dari akar tersebut melalui PowerShell. Hasil inspeksi menunjukkan Git `2.43.0.windows.1` di `C:\Program Files\Git\cmd\git.exe`, Node.js `26.13.0` di `C:\Program Files\nodejs\node.exe`, npm `11.20.0` di direktori Node.js, dan Python di `C:\Python310\python.exe`. Pada pemeriksaan awal, perintah `code` dan `rg` belum tersedia melalui PATH. Proyek mensyaratkan Node.js >= 20.9.

| Area | Pemakaian dan lokasi |
|---|---|
| TypeScript dan TSX | Aplikasi web dan komponen React di `src/`. TypeScript strict, Next.js App Router, React dan React DOM. Baca dokumentasi Next.js yang ikut terpasang di `node_modules/next/dist/docs/` sebelum menulis kode Next.js. |
| Markdown, MDX, dan LaTeX | Materi di `content/`, pengindeksan Fumadocs, tampilan matematika melalui KaTeX. Markdown juga untuk dokumentasi dan jejak cakupan materi pada `content-audit/`. |
| JavaScript, CSS, dan HTML | Konfigurasi dan skrip Node.js `.mjs`/`.cjs`, Tailwind CSS dan PostCSS, serta paket pratinjau HTML/CSS/JS di `docs/preview/` dan `docs/review-fase-3/`. |
| Python | Verifikasi angka setiap contoh dan pembahasan di `scripts/verify/`. |
| SQL dan YAML | Skema/migrasi Supabase di `supabase/`, serta YAML untuk data soal dengan validasi Zod. |
| Git dan GitHub | `git remote -v` kosong dan cabang `main` belum memiliki commit saat diperiksa. Remote Portal Belajar yang kelak dipakai wajib privat sesuai `AGENTS.md`. URL upstream skill di bagian bawah adalah rujukan eksternal untuk alat agen. |

Perintah proyek sesuai `package.json` dan `AGENTS.md`.

```powershell
Set-Location 'D:\belajar\portal-belajar'
npm.cmd run dev
npm.cmd run build
npm.cmd start
npm.cmd run lint
npm.cmd run lint:materi
npm.cmd run validate:soal
```

`build` menjalankan Next.js dengan webpack dan `lint` menjalankan Fumadocs MDX lalu `tsc --noEmit`. Tinjau hasil verifikasi Python untuk subbab yang disentuh dan cek tampilan pada 360 px serta 1280 px sebelum menyatakan pekerjaan selesai. Jalankan `npm.cmd` dan `npx.cmd` di PowerShell. Arahkan semua instalasi baru, cache, direktori sementara, profil alat dan hasil ekstraksi proyek ke drive D:. Untuk runtime yang sudah tersedia di C:, arahkan hasil dan cache proyek yang baru ke D:. Periksa `TEMP`, `TMP`, `npm_config_cache`, `PIP_CACHE_DIR`, dan prefix instalasi global jika relevan.

Versi yang dideklarasikan di manifest meliputi Next.js `^16.0.0`, React dan React DOM `^19.2.0`, TypeScript `^5.9.0`, Tailwind CSS dan plugin PostCSS `^4.1.0`, TSX `^4.20.0`, Fumadocs Core, UI dan MDX `latest`, KaTeX `^0.16.22`, remark-math `^6.0.0`, rehype-katex `^7.0.1`, Lucide React `latest`, next-themes `^0.4.6`, React Markdown `^10.1.0`, remark-gfm `^4.0.1`, YAML `^2.8.0`, Zod `^4.0.0`, Nodemailer `^10.6.2`, server-only `^0.0.1` dan Fontsource Variable Inter, JetBrains Mono dan Plus Jakarta Sans masing-masing `^5.3.0`. Referensi ini berguna bila lingkungan baru perlu mencocokkan paket aktual melalui `npm.cmd ls --depth=0`.

Satu codebase menerima `SITE=statistika` atau `SITE=umum`. Resolusi situs dan mata kuliah ada di `src/config/sites.ts`. Penyimpanan file dan database menggunakan Supabase dalam rancangan proyek. Pembayaran tetap manual melalui QRIS statis, bukti unggah, verifikasi admin, dan kode akses lewat email. Periksa ketersediaan dan konfigurasi layanan menurut `docs/09_PERSIAPAN_LAYANAN.md`. Nilai rahasia disimpan pada environment server.

### Versi yang terpasang saat diperiksa

PowerShell 7.6.9 dan Python 3.10.11. Paket npm di direktori lokal `node_modules` melaporkan versi berikut.

`@fontsource-variable/inter 5.3.0
@fontsource-variable/jetbrains-mono 5.3.0
@fontsource-variable/plus-jakarta-sans 5.3.0
fumadocs-core 16.19.8
fumadocs-ui 16.19.8
fumadocs-mdx 15.6.4
katex 0.16.47
lucide-react 1.85.0
next 16.4.6
nodemailer 10.6.2
next-themes 0.4.6
react 19.3.1
react-dom 19.3.1
rehype-katex 7.0.1
remark-math 6.0.0
server-only 0.0.1
yaml 2.9.1
zod 4.4.3
react-markdown 10.1.0
remark-gfm 4.0.1
@tailwindcss/postcss 4.3.5
@types/mdx 2.0.14
@types/node 24.13.5
@types/nodemailer 8.0.2
@types/react 19.3.3
@types/react-dom 19.3.0
tailwindcss 4.3.5
tsx 4.23.1
typescript 5.9.3`.

### VS Code

Rekomendasi proyek di `.vscode/extensions.json` adalah `bradlc.vscode-tailwindcss`, `unifiedjs.vscode-mdx`, dan `redhat.vscode-yaml`. Ketiganya tidak terlihat di direktori ekstensi profil default `$env:USERPROFILE/.vscode/extensions`. Profil tersebut berisi folder `battlebas.kivy-vscode` 0.5.5, `blackboxapp.blackbox` 2.8.51, `blackboxapp.blackboxagent` 3.5.46, `ms-python.debugpy` 2025.16.0 dan 2026.6.0, `ms-python.python` 2025.20.0 dan 2026.10.0, `ms-python.vscode-pylance` 2025.6.2 dan 2025.10.4, serta `ms-python.vscode-python-envs` 1.2.0, 1.14.0 dan 1.20.1. Folder versi lama dapat tertinggal. Status aktif atau pemakaian ekstensi tersebut pada proyek belum terverifikasi karena CLI `code` tidak ditemukan di PATH. Periksa profil VS Code yang dipakai bila status ini diperlukan.

### Katalog skill proyek

Ada 57 direktori skill lokal di `D:\belajar\portal-belajar\.agents\skills`. Buka sesi Codex dari akar proyek, panggil nama seperti `$typescript-pro`, atau baca `.agents/skills/<nama>/SKILL.md` secara langsung jika pemilih skill tidak menampilkannya. Kehadiran folder menunjukkan ketersediaan panduan. Status penggunaan historis per skill harus didukung log pekerjaan atau catatan fase.

- **Pengembangan portal**. `vercel-react-best-practices`, `vercel-composition-patterns`, `frontend-design`, `web-design-guidelines`, `systematic-debugging`, `verification-before-completion`, `context-optimization`, `humanizer`, `gh-address-comments`, `gh-fix-ci`, `playwright`, `screenshot`.
- **Data/statistik**. `exploratory-data-analysis`, `literature-review`, `matplotlib`, `networkx`, `polars`, `pymc`, `scientific-visualization`, `scikit-learn`, `seaborn`, `simpy`, `statistical-analysis`, `statsmodels`, `sympy`.
- **Bahasa/backend**. `api-designer`, `cli-developer`, `cpp-pro`, `csharp-developer`, `fastapi-expert`, `golang-pro`, `graphql-architect`, `java-architect`, `kotlin-specialist`, `nestjs-expert`, `php-pro`, `python-pro`, `rust-engineer`, `sql-pro`, `swift-expert`, `typescript-pro`.
- **Desain/materi/perencanaan**. `codebase-design`, `domain-modeling`, `internal-comms`, `pdf`, `tdd`, `theme-factory`, `to-questionnaire`, `writing-for-agents`.
- **Platform**. `architecture-blueprint-generator`, `docker-build-strategies`, `docker-project-foundations`, `git-commit`, `github-actions-efficiency`, `next-bundle-optimizer`, `supabase`, `supabase-postgres-best-practices`.

Daftar kelompok di atas menggunakan nama direktori lokal. Cocokkan pemetaan per paket, commit, lisensi, dependensi, dan syarat alat dari `docs/SKILLS.md`, `docs/skill-provenance.md`, `docs/skills-data.md`, `docs/skills-languages.md`, `docs/skills-creative.md`, dan `docs/skills-platform.md`. Simpan asal dan atribusi ketika mengalihkan paket. Ke-13 skill data adalah adaptasi lokal dari K-Dense AI.

- Vercel React best practices, composition patterns, dan web design guidelines berasal dari [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb). Aturan audit UI lokal juga mencatat sumber [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md).
- Frontend design berasal dari [anthropics/skills](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/frontend-design). Systematic debugging dan verification before completion berasal dari [obra/superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7).
- GitHub comments, GitHub CI, Playwright dan screenshot berasal dari [openai/skills](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated). Playwright juga memiliki atribusi Microsoft di `NOTICE.txt`. Catatan asal context optimization dan humanizer ada di `SOURCE.md` dalam folder skill terkait.

- Context optimization berasal dari [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/tree/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1) dan humanizer dari [blader/humanizer](https://github.com/blader/humanizer/tree/a32f24407364c74c812b43c15926d638bee1e072), keduanya MIT.
- Kumpulan data diadaptasi dari [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/4c84072e38c381581b8217a314211d24cc20a4d3), dengan hash blob sumber per skill di katalog. Kumpulan bahasa dan backend disalin lengkap dari [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/111c923e6f2dd4ce293265af55662f1c36deb823/plugin/skills) dengan pemeriksaan hash blob dan lisensi MIT.
- Theme factory, internal comms, dan PDF berasal dari [anthropics/skills](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba), Apache 2.0. Codebase design, domain modeling, TDD, writing for agents, dan to questionnaire berasal dari [mattpocock/skills](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643), MIT.
- Skill platform berasal dari [supabase/agent-skills](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7) (Supabase dan PostgreSQL, MIT), [docker/skills](https://github.com/docker/skills/tree/19943770ff36bcc38582d7df221e9c3679072705) (Docker, Apache 2.0), [vercel/next.js](https://github.com/vercel/next.js/tree/b21ccf2babd93895829ae67b865011a323bce0b8) (Next bundle optimizer, MIT), dan [github/awesome-copilot](https://github.com/github/awesome-copilot/tree/c6c7ee0fccacd621aa968a4aa2a486caafe6e794) (Git commit, GitHub Actions efficiency dan architecture blueprint generator, MIT).

### Alat QA yang tercatat digunakan

QA preview offline menjalankan Chrome desktop headless dan mencatat 30 kombinasi halaman, viewport, dan tema di `docs/screenshots/preview-qa.jsonl`. Skrip QA mendukung `CHROME_PATH` jika Chrome terpasang di jalur lain. Generator preview menggunakan npm YAML dengan Python dan PyYAML sebagai cadangan. Review Fase 4 menggunakan launcher lokal Node, dengan Chrome desktop dan Chrome Android untuk skenario review lintas perangkat yang dijelaskan di dokumentasi.

```powershell
node scripts/preview/build.cjs
node scripts/preview/qa.cjs > docs/screenshots/preview-qa.jsonl
node scripts/review-fase-4.mjs
python scripts/verify/msp/07_teorema-limit-pusat.py
```

Referensi internal termasuk `docs/PREVIEW_QA.md`, `docs/REVIEW_FASE_4.md`, dan `docs/PROGRESS.md` untuk membuktikan alat yang benar-benar dipakai. Kajian pustaka bisa memakai sumber publik yang diizinkan pengguna. GitHub pull request dan CI memerlukan remote yang terhubung dan akses yang sesuai. Supabase memerlukan akses ke lingkungan terkait. Docker, R, dan bahasa alternatif yang tercakup katalog adalah kemampuan opsional yang perlu dibuktikan sebelum dicatat sebagai dependensi operasional.


## Titik lanjut per 3 Desember 2026

Pembaruan terpasang mencakup **rombak UI "Editorial Akademik Hangat"** (mode terang `#f8f5ee` dan mode gelap Midnight Study Lamp, label sidebar bersih `Daftar Bab & Subbab` dan `Bab N · Judul [UAS]`, serta tata letak `<Rumus>` rata kiri tanpa luapan horizontal), **arsitektur Fokus UAS** (laman `/uas`, lencana `ujian: pra-uts | uas`, filter `?fokus=uas` di `/latihan`, serta inventaris arsip UAS dosen dengan `1 PERLU_CEK` pada `D:\belajar\Statistika\MSP\UAS MSP 2025.xlsx` Sheet `Soal 3`), dan **subbab percontohan UAS MSP 9.1 (`Konsep dan prosedur pengujian hipotesis`)** dengan komponen `<BahasaGampang>`, `<KapanDipakai>`, `<KamusSimbol>`, `<FokusUAS>`, dan `<CekPaham>` beserta `3` contoh, `2` grafik berbayar di `content/statistika/aset-berbayar/msp/`, dan `5` latihan termasuk arsip UAS MSP 2025 Soal 1a/1b.

**Mulai sesi berikutnya setelah review pemilik proyek atas MSP 9.1**: lanjutkan jalur prioritas **Fokus UAS** terlebih dahulu (**MSP 9.2 Uji rataan satu sampel** pada `Chapter 9.pdf` hlm. 15–32 -> tuntaskan Bab 9–11 & 13 MSP, Bab 2–7 Aljabar Linier mulai Ruang Vektor, dan Bab 6–8 Kalkulus I) sebelum kembali menuntaskan bab Pra-UTS (termasuk **MSP 2.2 Data numerik dan distribusi frekuensi** di `Chapter 2 (1).pdf` hlm. 8–13). Pastikan selalu menjaga aset berbayar di `content/<site>/aset-berbayar/`, membaca halaman PNG sumber sebelum menulis, serta mencatat status di `coverage.md`. Validasi bank soal seluruh proyek masih melaporkan `< 15 soal` pada 5 bab yang sedang diproduksi (`aljabar-linier/03`, `kalkulus/07`, `msp/02`, `msp/07`, `msp/09`).

Hasil uji terakhir setelah suntingan final: verifikator Python 2.1 (7/7 ID) dan 9.1 (6/6 ID), `lint:materi` (9 materi), `validate:soal --pilot` (15 soal), 8/8 uji unit/integrasi, serta `lint` dan `build` untuk `SITE=umum` dan `SITE=statistika` lulus. Uji QA v2 Chrome headless (`qa-v2.mjs`) pada 1280×900 dan 360×800 memastikan pengalihan tamu (`/uas` 200 tanpa kebocoran aset berbayar; materi berbayar 307; aset berbayar 401), `/uas` & `?fokus=uas`, label sidebar bersih, 2 gambar berbayar termuat penuh, 399 elemen KaTeX tanpa luapan horizontal desktop maupun mobile, seluruh langkah contoh dan 5 pembahasan latihan terbuka, serta nol galat konsol/HTTP.
