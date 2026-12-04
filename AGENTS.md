# Aturan Wajib Proyek (baca di setiap sesi)

Baca [SERAH_TERIMA.md](SERAH_TERIMA.md) untuk status terbaru, keputusan pemilik, dan langkah melanjutkan proyek.

## A. Materi (prioritas tertinggi)
1. LENGKAP > RINGKAS. Tidak ada batas panjang halaman. Kalau materinya panjang, pecah menjadi lebih banyak subbab/halaman. JANGAN dipadatkan atau dilompati.
2. Semua isi sumber dosen (definisi, teorema, sifat, rumus, contoh, latihan, catatan papan tulis) WAJIB muncul di web. Catat di `content-audit/<site>/<matkul>/coverage.md`.
3. Setiap pembahasan menulis SEMUA langkah. Satu transformasi = satu baris. Tidak boleh lompat dari soal langsung ke jawaban.
4. Lint menandai frasa yang menggantikan penjelasan, misalnya "sisanya sama", "langsung diperoleh", atau "dibiarkan sebagai latihan". Izinkan kata dalam konteks biasa serta elipsis dalam notasi matematika. Periksa kelengkapan langkah saat review.
5. Setiap angka di contoh & pembahasan diverifikasi dengan skrip Python (`scripts/verify/...`). Tidak boleh ada angka "kira-kira" yang tidak diverifikasi.
6. Kerjakan SATU subbab per langkah kerja. Dilarang menulis satu bab penuh dalam satu respons atau file sekaligus. Dilarang meninggalkan placeholder ("TODO", "isi nanti", "lorem") di subbab yang dilaporkan selesai.
7. Sumber utama = materi dosen (PDF/PPT/foto). HTML lama hanya sumber sekunder: boleh diambil soal & verifikasinya, tapi JANGAN tiru gaya ringkasnya.
8. Kalau sumber tidak terbaca atau ambigu, tandai di coverage.md dengan status `PERLU_CEK` dan tanyakan ke pemilik. Jangan mengarang.

## Standar Gaya Penulisan Pedagogis (Wajib)
Sumber dosen adalah jangkar isi, notasi, dan angka — BUKAN gaya bahasa. Dilarang keras menyalin struktur kalimat slide PPT lalu hanya mengganti beberapa kata.
1. Konkret Dulu, Abstrak Belakangan: Dilarang membuka subbab dengan definisi buku teks. Mulai dari situasi/masalah nyata yang memunculkan pertanyaan di kepala pembaca, baru perkenalkan nama konsep dan definisi formalnya.
   - *Salah:* "Uji Z satu rataan adalah uji hipotesis parametrik untuk menguji rataan populasi ketika simpangan baku populasi diketahui."
   - *Benar:* "Bayangkan pabrik cokelat mengklaim berat tiap batang 50 gram. Kamu timbang 36 batang, rata-ratanya ternyata 48,5 gram. Selisih 1,5 gram ini cukup buat menuduh pabriknya curang, atau masih wajar karena kebetulan dapat sampel ringan? Nah, masalah seperti inilah yang dijawab oleh Uji Z satu rataan."
2. Bedah Makna Rumus Sebelum Menghitung: Setiap rumus wajib diterjemahkan ke bahasa lisan agar pembaca tahu *kenapa* bentuk rumusnya begitu (misal pembilang = seberapa jauh meleset dari klaim, penyebut = 'penggaris' variasi acak yang masih wajar).
3. Suara Tutor Sebaya, Bukan Diktat: Gunakan sapaan kamu dan kita, kalimat aktif, dan transisi logis yang natural. Hindari kalimat pasif berantai khas terjemahan buku teks.
4. Jelaskan "Kenapa", Bukan Cuma "Berapa" di Contoh Soal: Di setiap langkah perhitungan, beri 1 kalimat singkat alasan mengambil langkah itu.
5. Tunjuk Jebakan Mahasiswa Semester 1: Setiap subbab wajib menyertakan minimal 1–2 kesalahan paling sering terjadi (misal tertukar $\sigma$ dan $s$, lupa membagi $\alpha$ dengan 2 pada uji dua sisi, atau menyebut $H_0$ "diterima").

## B. Produk
9. Fungsi inti: materi + latihan soal. Fitur lain (kalkulator, lab, simulasi, AI) hanya dikerjakan setelah inti selesai DAN disetujui pemilik.
10. Pembayaran tetap manual (QRIS statis + upload bukti + verifikasi admin + kode via email), kecuali pemilik meminta otomatisasi.
11. Satu codebase untuk dua situs (`SITE=statistika` dan `SITE=umum`). Jangan hard-code nama matkul/situs di komponen; ambil dari `src/config/sites.ts`.

## C. Kode & keamanan
12. TypeScript strict. Jangan pakai `any` tanpa alasan.
13. `SUPABASE_SERVICE_ROLE_KEY` dan semua secret HANYA ada di server (file dengan `import "server-only"`). Tidak boleh ada secret di kode klien maupun di git. `.env.local` wajib masuk `.gitignore`.
14. Repo GitHub WAJIB private, karena isi materi adalah produk berbayar.
15. Konten berbayar tidak boleh bisa diakses tanpa cookie akses yang valid, termasuk lewat endpoint pencarian, file JSON, atau sitemap.
16. Jangan pakai fitur yang mengunci ke satu hosting (mis. Vercel Blob/KV, Netlify Blobs). Penyimpanan file & database = Supabase.
17. Jangan mengubah file di folder sumber lama `yang dipetakan di docs/07`.

## D. Proses
18. Berhenti di setiap CHECKPOINT PEMILIK (docs/08).
19. Perbarui `docs/PROGRESS.md` di akhir setiap sesi.
20. Sebelum menyatakan tugas selesai: build lolos (`npm.cmd run build`), lint lolos, skrip verifikasi lolos, dan tampilan sudah dicek di lebar 360px dan 1280px.
21. Wajib membuat `git commit` tersendiri setiap selesai 1 subbab atau fitur yang lolos seluruh verifikasi, lalu WAJIB langsung `git push` ke remote `origin` (`git@github.com:Faza696/portal-belajar.git`) sebagai backup otomatis.
22. Windows/PowerShell: pakai `npm.cmd`/`npx.cmd`.

## E. Instalasi dan pembagian kerja agen
23. Semua instalasi baru untuk proyek wajib berada di drive `D:`. Sebelum menjalankan installer atau manajer paket, periksa tujuan instalasi, cache, direktori sementara, profil alat yang dibuat khusus untuk proyek, dan lokasi hasil ekstraksi. Arahkan semuanya ke `D:` dengan pengaturan per proses atau per proyek. Untuk Windows, atur `TEMP` dan `TMP` untuk proses instalasi serta gunakan opsi cache dan target yang disediakan alat, misalnya `npm_config_cache` dan `PIP_CACHE_DIR`. Untuk paket global, atur juga prefix instalasi ke `D:`. Periksa lokasi hasilnya setelah instalasi.
24. Runtime dan alat yang sudah terpasang di `C:` boleh dijalankan bila tersedia. Arahkan setiap cache dan hasil baru yang dibuat untuk proyek ke `D:`. Jika alat tidak mendukung tujuan tersebut, laporkan batasannya dan cari cara lain yang tetap menggunakan `D:`.
25. Saat pembagian kerja model tersedia, gunakan GPT-6.2-Sol untuk eksekusi, seperti instalasi, penulisan kode, dan penerapan perubahan. Gunakan GPT-6.2-Astra untuk merencanakan pekerjaan, mengaudit perubahan, dan memverifikasi hasil. Jika pemilihan model tidak tersedia, jelaskan keterbatasannya tanpa mengklaim proses dijalankan oleh model yang tidak digunakan.

<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

<!-- BEGIN:nextjs-agent-upgrade -->

## Next.js upgrade reminders

Upgrade reminders emitted by this project's installed Next.js CLI during `next dev` or `next build` are part of the `experimental.agentUpgrade` workflow. Follow these reminders' instructions while respecting user instructions declining upgrades.

<!-- END:nextjs-agent-upgrade -->
