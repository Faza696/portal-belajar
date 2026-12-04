# Persiapan layanan untuk pemilik

Pengembangan awal berjalan lokal. Siapkan akses layanan saat diperlukan untuk pengujian integrasi. Simpan kredensial di `.env.local` untuk pengujian atau di pengaturan rahasia hosting untuk produksi. Gunakan `.env.example` sebagai daftar variabel.

## GitHub

1. Masuk ke akun GitHub pemilik dan pilih **New repository**.
2. Isi nama `portal-belajar`, pilih **Private**, lalu buat repo kosong agar cocok dengan repo lokal yang sudah dibuat.
3. Salin URL repo. Hubungkan sebagai remote dan lakukan push pada sesi yang sudah diizinkan pemilik. [Panduan GitHub](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)

## Supabase

1. Masuk ke dashboard, pilih organisasi pemilik, lalu buat proyek `portal-belajar`.
2. Pilih **Southeast Asia (Singapore)** (`ap-southeast-1`) dan simpan password database di pengelola kata sandi. [Region Supabase](https://supabase.com/docs/guides/platform/regions)
3. Catat URL proyek untuk `SUPABASE_URL` dan kunci server yang sesuai dengan implementasi Fase 4 untuk `SUPABASE_SERVICE_ROLE_KEY`. Jalankan migrasi dan siapkan bucket privat pada Fase 4.

## Gmail SMTP

1. Siapkan akun Gmail khusus portal dan aktifkan **2-Step Verification**.
2. Buat App Password jika opsi tersedia. Masukkan alamat akun ke `SMTP_USER` dan App Password ke `SMTP_PASS`. Pakai `EMAIL_MODE=log` untuk pengujian lokal dan `EMAIL_MODE=smtp` saat menguji pengiriman sungguhan. [Panduan App Password](https://support.google.com/accounts/answer/185833)

## Telegram opsional

1. Buat bot melalui `@BotFather` dengan `/newbot` dan simpan token ke `TELEGRAM_BOT_TOKEN`.
2. Buka chat pribadi dengan bot dan kirim `/start`. Ambil `message.chat.id` dari pembaruan Bot API `getUpdates`, lalu isi `TELEGRAM_CHAT_ID`.
3. Uji notifikasi teks dengan data pesanan uji. [Panduan bot Telegram](https://core.telegram.org/bots/tutorial)

## QRIS

1. Halaman beli Statistika menggunakan `public/qris/qris-statistika.png`, salinan gambar dari pemilik. Nama penerima yang tercetak adalah **VANDY CREATIVE CREATOR**. Saat review di HP, pindai gambar dan cocokkan nama yang ditampilkan aplikasi pembayaran sebelum menutup layar pemindaian.
2. Launcher review memakai `QRIS_TEST_MODE=true` dan `EMAIL_MODE=log`. Dalam mode ini pembeli langsung mengunggah bukti simulasi. Situs Umum memakai konfigurasi QRIS terpisah.

## Hosting

Gunakan preview lokal sampai kerangka aplikasi tersedia. Sebelum Fase 4, uji build kandidat hosting, runtime Node.js, konektivitas Supabase, kemampuan mengirim melalui SMTP dan ketentuan penggunaan komersial. Pilihan produksi dikonfirmasi di Fase 6.

## Penerapan batas satu perangkat

Saat memperbarui instalasi lama, gunakan satu jendela pemeliharaan. Terapkan migrasi hingga `0003_single_device_licenses.sql` dan gunakan versi aplikasi yang mendukung ikatan perangkat sebelum membuka kembali akses. Untuk lisensi lama dengan beberapa perangkat, migrasi mempertahankan perangkat yang pertama terdaftar. Admin dapat mereset ikatan untuk memindahkan akses.
