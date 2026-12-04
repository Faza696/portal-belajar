# Prompt Pembuka untuk Agent Portal Belajar

Baca [SERAH_TERIMA.md](SERAH_TERIMA.md) untuk status terbaru, keputusan pemilik, dan langkah melanjutkan proyek.

Salin seluruh blok di bawah ini ke agent baru saat memulai sesi proyek.

```
Gunakan GPT-6.2 Sol untuk implementasi rutin dan eksekusi. Gunakan GPT-6.2 Astra untuk perencanaan, audit, verifikasi independen, serta penyusunan dan peninjauan guideline. Kamu akan membangun website belajar berbayar (Rp2.000) untuk mahasiswa S-1 Statistika Unpad. Isinya materi LENGKAP + latihan soal untuk 3 mata kuliah: Kalkulus I, Aljabar Linier, dan Metode Statistika Parametrik (MSP). Nantinya codebase yang sama juga dipakai untuk situs kedua (mata kuliah umum: Agama, PPKn, Pancasila, Bahasa Indonesia).

Folder proyek: D:\belajar\portal-belajar
Semua spesifikasi ada di folder itu. SEBELUM melakukan apa pun, baca semuanya sampai habis dengan urutan:
1. AGENTS.md dan SERAH_TERIMA.md (aturan wajib, status terbaru dan catatan penerus)
2. docs/01_PRODUK_DAN_SCOPE.md
3. docs/02_ARSITEKTUR_TEKNIS.md
4. docs/03_PEMBAYARAN_DAN_ADMIN.md
5. docs/04_STANDAR_MATERI.md   (PALING PENTING)
6. docs/05_STANDAR_LATIHAN_SOAL.md
7. docs/06_DESAIN_UI.md
8. docs/07_INVENTARIS_SUMBER.md
9. docs/08_ROADMAP_DAN_DEFINITION_OF_DONE.md
10. docs/PROGRESS.md

Konteks paling penting dari pemilik:
- Versi HTML lama DITOLAK karena (1) materinya terlalu ringkas, banyak materi dan langkah pengerjaan yang dilompati, dan (2) tampilannya jelek. Pemilik sudah berkali-kali menegur agent sebelumnya soal kebiasaan meringkas. Jangan ulangi kesalahan ini. Lengkap dan runtut jauh lebih penting daripada singkat.
- Fungsi inti hanya dua: MENAMPILKAN MATERI dan LATIHAN SOAL. Kalkulator, lab, dan simulasi sifatnya opsional dan dikerjakan paling akhir.
- Pembayaran dibuat sederhana: tampilkan gambar QRIS → user isi email & upload bukti bayar → pemilik verifikasi manual dari HP lewat halaman admin → sistem mengirim kode akses ke email user → user memasukkan kode untuk membuka materi.

Cara kerja:
- Ikuti fase di docs/08 secara berurutan. Di setiap "CHECKPOINT PEMILIK", berhenti, laporkan hasil, dan tunggu persetujuan pemilik sebelum lanjut.
- Lanjutkan dari status di docs/PROGRESS.md. Pemilik telah mendelegasikan keputusan K1-K11. Terapkan pilihan di docs/01 bagian 7 dan gunakan checkpoint untuk persetujuan berikutnya.
- Pakai skill yang tersedia bila relevan (Vercel/Next.js, Supabase, chrome-devtools untuk cek tampilan). Baca SKILL.md-nya dulu sebelum dipakai.
- Lingkungan: Windows + PowerShell. `npm` diblokir oleh execution policy, jadi selalu pakai `npm.cmd` / `npx.cmd` (atau `cmd /c npm ...`). Node v26, Python 3.10, dan Git 2.43 sudah terpasang.
- Jangan mengubah atau menghapus file di folder sumber lama (kalkulus, aljabar linier, MSP, praktikum msp). Anggap read-only.
- Setiap akhir sesi kerja, perbarui docs/PROGRESS.md (fase, yang selesai, yang belum, masalah, pertanyaan untuk pemilik).
- Laporan ke pemilik ditulis dalam Bahasa Indonesia, singkat dan jelas.
```
