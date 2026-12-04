# 03 — Pembayaran & Admin

## 1. Alur pengguna
```mermaid
sequenceDiagram
  participant U as Pembeli
  participant W as Website
  participant DB as Supabase
  participant T as Telegram (HP pemilik)
  participant A as Admin (HP pemilik)
  participant E as Email
  U->>W: Buka /beli, isi nama, email, WA (opsional)
  W->>U: Tampilkan QRIS + nominal Rp2.000
  U->>U: Scan dan bayar di e-wallet / m-banking
  U->>W: Upload screenshot bukti bayar
  W->>DB: Simpan bukti (Storage privat) + order status pending
  W->>T: Notifikasi pesanan baru + link admin
  W->>U: Halaman sukses - nomor pesanan, kode dikirim maks 1x24 jam, cek Spam
  A->>W: Buka /admin, lihat foto, tekan Setujui
  W->>DB: order approved, buat lisensi + kode unik
  W->>E: Kirim email berisi kode ke pembeli
  U->>W: Buka /masuk, masukkan email + kode
  W->>DB: Validasi kode, daftarkan perangkat
  W->>U: Set cookie akses, materi terbuka
```

## 2. Halaman `/beli`
- Langkah 1 (form): Nama lengkap (wajib), Email (wajib; tampilkan konfirmasi "Pastikan email benar: x@y.com"), Nomor WhatsApp (opsional, cadangan bila email gagal), centang "Saya setuju dengan Ketentuan".
- Langkah 2 (bayar): gambar QRIS besar (bisa diperbesar/disimpan), nominal **Rp2.000** ditulis besar, nama penerima, instruksi 1-2-3, tombol "Saya sudah bayar".
- Langkah 3 (upload): input file gambar (jpg/png/webp/heic; maksimal 5 MB). Di browser, gambar dikompres ke maksimal 1600px berformat WebP sebelum di-upload. Tampilkan pratinjau, lalu tombol Kirim.
- Sukses: tampilkan `ORD-XXXXXX`, email tujuan, perkiraan waktu, tautan ke `/status`, dan saran mengecek folder Spam/Promosi.
- Anti-spam ringan: field honeypot tersembunyi, rate limit 5 pesanan/IP/jam, dan kalau email yang sama sudah punya pesanan `pending` kurang dari 10 menit lalu, tampilkan pesan umum. Tampilkan nomor pesanan lama hanya untuk pengulangan dengan kunci idempotensi yang sama.
- Catatan untuk pemilik: QRIS yang dipakai harus QRIS resmi (berlogo QRIS, bisa di-scan semua e-wallet & m-banking), misalnya QRIS merchant dari e-wallet atau bank. QRIS statis tidak bisa mengunci nominal, jadi instruksi untuk mengetik nominal harus jelas.

## 3. Halaman `/status`
Input email + nomor pesanan, lalu tampilkan statusnya:
- Menunggu verifikasi.
- Disetujui: bila email_sent_at terisi, tampilkan waktu pengiriman. Jika kosong, tampilkan bahwa pengiriman belum berhasil, plus tombol "Kirim ulang kode" (maksimal 3x/hari).
- Ditolak: alasan + tombol beli lagi.

## 4. Halaman `/masuk`
- Input email + kode. Normalisasi kode: jadikan huruf besar, hapus spasi & tanda hubung (alfabet kode tidak memuat 0/O/1/I, jadi tidak ada huruf yang tertukar).
- Server: cek rate limit (10 percobaan/IP/15 menit), cari lisensi dengan kode & email yang cocok (email dibandingkan dalam huruf kecil), status `active`, belum kedaluwarsa, dan produknya sesuai situs.
- Perangkat: klien mengirim `deviceId` (UUID yang disimpan di localStorage + cookie `did`). Kalau perangkat belum terdaftar dan jumlah perangkat sudah mencapai `max_devices`, tolak dengan pesan "Kode ini sudah dipakai di perangkat lain. Hubungi admin untuk mengganti perangkat." Kalau lolos: upsert `license_devices`, terbitkan cookie `akses`, redirect ke `next` atau `/belajar`.
- Tombol "Keluar" di menu menghapus cookie.

## 5. Format kode akses
- Format: `ST-XXXX-XXXX` (prefix diambil dari produk). Alfabet: `23456789ABCDEFGHJKLMNPQRSTUVWXYZ` (tanpa 0, 1, I, O). Dibuat dengan `crypto.randomInt`/`crypto.getRandomValues`. Harus unik: cek bentrok di DB dan ulangi kalau bentrok.
- Nomor pesanan: `ORD-` + 6 karakter dari alfabet yang sama.
- Kode disimpan plaintext di tabel `licenses`. Tabel ini tidak bisa diakses publik (RLS + service role only). Alasannya: pemilik perlu bisa melihat/menyalin kode untuk dikirim manual lewat WA. Risikonya rendah untuk produk Rp2.000.

## 6. Skema database (`supabase/migrations/0001_init.sql`)
```sql
create extension if not exists pgcrypto;

create table public.products (
  id uuid primary key default gen_random_uuid(),
  slug text unique not null,
  site text not null check (site in ('statistika','umum')),
  name text not null,
  price_idr integer not null check (price_idr >= 0),
  code_prefix text not null,
  is_active boolean not null default true,
  created_at timestamptz not null default now()
);

create table public.orders (
  id uuid primary key default gen_random_uuid(),
  public_id text unique not null,
  product_id uuid not null references public.products(id),
  email text not null,
  full_name text not null,
  whatsapp text,
  amount_idr integer not null,
  proof_path text,
  status text not null default 'pending' check (status in ('pending','approved','rejected')),
  reject_reason text,
  payment_method text not null default 'manual_qris',
  ip text,
  user_agent text,
  created_at timestamptz not null default now(),
  reviewed_at timestamptz
);
create index orders_status_created_idx on public.orders (status, created_at desc);
create index orders_email_idx on public.orders (lower(email));

create table public.licenses (
  id uuid primary key default gen_random_uuid(),
  order_id uuid references public.orders(id) on delete set null,
  product_id uuid not null references public.products(id),
  email text not null,
  code text unique not null,
  status text not null default 'active' check (status in ('active','revoked')),
  max_devices integer not null default 1 check (max_devices = 1),
  expires_at timestamptz,
  note text,
  email_sent_at timestamptz,
  resend_count integer not null default 0,
  created_at timestamptz not null default now()
);
create index licenses_email_idx on public.licenses (lower(email));

create table public.license_devices (
  id uuid primary key default gen_random_uuid(),
  license_id uuid not null references public.licenses(id) on delete cascade,
  device_id text not null,
  user_agent text,
  first_seen timestamptz not null default now(),
  last_seen timestamptz not null default now(),
  unique (license_id, device_id),
  unique (license_id)
);

create table public.rate_events (
  id bigserial primary key,
  kind text not null,          -- 'order' | 'redeem' | 'admin_login' | 'resend'
  key text not null,           -- ip atau email
  created_at timestamptz not null default now()
);
create index rate_events_idx on public.rate_events (kind, key, created_at desc);

alter table public.products enable row level security;
alter table public.orders enable row level security;
alter table public.licenses enable row level security;
alter table public.license_devices enable row level security;
alter table public.rate_events enable row level security;
-- Sengaja TANPA policy: anon/authenticated tidak bisa membaca apa pun.
-- Semua akses lewat server dengan service role key.

insert into public.products (slug, site, name, price_idr, code_prefix) values
  ('paket-statistika', 'statistika', 'Paket Statistika (Kalkulus I, Aljabar Linier, MSP)', 2000, 'ST'),
  ('paket-umum', 'umum', 'Paket Mata Kuliah Umum', 2000, 'UM');
```
- Storage: bucket `payment-proofs`, **private**. Path: `<site>/<YYYY-MM>/<public_id>.webp`. Admin melihat foto lewat signed URL berumur 10 menit.
- Persetujuan harus atomik: buat fungsi Postgres `approve_order(p_order_id uuid, p_code text)` (security definer) yang mengubah status order (hanya kalau masih `pending`) DAN meng-insert lisensi dalam satu transaksi, lalu mengembalikan baris lisensinya. Kalau order sudah diproses, fungsi melempar error. Ini mencegah kode ganda kalau tombol Setujui tertekan dua kali.

## 7. Halaman admin (`/admin`)
- Login: password tunggal (`ADMIN_PASSWORD`, dibandingkan dengan `timingSafeEqual`), rate limit 5 percobaan/IP/15 menit, cookie `admin` berisi JWT (`ADMIN_JWT_SECRET`) berlaku 30 hari. Semua rute `/admin/**` (kecuali login) dan semua aksi admin memeriksa cookie ini di server.
- Desain mobile-first (pemilik memakai HP). PWA: `manifest.webmanifest` dengan `start_url: "/admin"`, ikon, `display: standalone`, supaya bisa "Tambahkan ke layar utama".
- Halaman:
  1. **Pesanan Masuk** (default): kartu untuk setiap pesanan `pending` (yang terlama di atas) berisi foto bukti (ketuk untuk layar penuh/zoom), nama, email, WA, nominal, waktu relatif, dan produk. Tombol besar **Setujui** (hijau) dan **Tolak** (merah; wajib memilih/mengisi alasan: "Bukti tidak jelas", "Nominal tidak sesuai", "Bukti duplikat", lainnya). Ada badge jumlah pending.
  2. **Riwayat**: semua pesanan dengan filter status & pencarian email/nomor pesanan.
  3. **Lisensi**: cari berdasarkan email/kode → lihat daftar perangkat. Aksi: Kirim ulang email, Salin kode, Kirim via WhatsApp (`https://wa.me/<nomor>?text=<pesan berisi kode>`), Reset perangkat, Cabut/Aktifkan, ubah tanggal kedaluwarsa.
  4. **Buat Kode Manual**: untuk teman yang bayar tunai. Input email, nama, catatan → buat lisensi tanpa order → opsi kirim email.
  5. **Statistik**: jumlah pesanan per status, total pendapatan (jumlah approved × nominal), pembeli 7 hari terakhir.
  6. **Pengaturan ringan**: tombol "Hapus foto bukti yang sudah diproses lebih dari 30 hari" (privasi).
- Setelah Setujui: buat kode → panggil `approve_order` → kirim email → simpan `email_sent_at`. Kalau email gagal, tampilkan kode dengan tombol Salin + WhatsApp, dan tandai "Email gagal" supaya bisa dicoba lagi.

## 8. Email & notifikasi
- Email persetujuan. Subjek: `Kode Akses <Nama Situs> kamu: ST-XXXX-XXXX`. Isi (HTML sederhana + versi teks): sapaan dengan nama, kode di kotak besar, tombol "Masuk sekarang" → `/masuk?email=<email>`, langkah memakai kode, catatan "Kode berlaku untuk satu perangkat, mohon tidak dibagikan", dan kontak pemilik.
- Email penolakan: alasan + tautan untuk beli lagi.
- Gmail SMTP: pemilik membuat akun Gmail khusus, mengaktifkan 2-Step Verification, membuat App Password, lalu mengisi `SMTP_USER`/`SMTP_PASS`. Batas kirim harian Gmail cukup untuk skala ini (cek batas terbarunya). Rute yang mengirim email wajib `export const runtime = "nodejs"`. Saat tes, pakai `EMAIL_MODE=log`.
- Telegram: pemilik membuat bot lewat @BotFather, mendapatkan token, mengirim pesan ke bot, lalu mengambil `chat_id`. Saat ada pesanan baru, panggil `sendMessage` tanpa foto atau data pembeli dengan teks `Pesanan baru ORD-XXXXXX\nRp2.000\nBuka: <url>/admin`. Kegagalan Telegram tidak boleh menggagalkan pesanan (try/catch + log).

## 9. Opsi otomatisasi pembayaran (BUKAN untuk MVP — catatan untuk pemilik)
Pembayaran bisa dibuat otomatis memakai payment gateway yang menyediakan QRIS dinamis + webhook (contoh: Midtrans, Xendit, Tripay, Duitku). Alurnya: sistem membuat tagihan QRIS dengan nominal tertentu → pembeli membayar → gateway memanggil webhook → sistem otomatis membuat & mengirim kode. Konsekuensinya:
- perlu mendaftar akun (KTP, kadang data usaha/rekening) dan menunggu verifikasi beberapa hari;
- ada biaya per transaksi. QRIS umumnya berbentuk persentase kecil, tetapi sebagian gateway punya biaya minimum/biaya tetap yang bisa terasa besar untuk transaksi Rp2.000.

Agent wajib mengecek biaya & syarat terbaru sebelum merekomendasikan. Skema database di atas sudah siap (kolom `payment_method`); tambahkan kolom `gateway_ref` kalau fitur ini diaktifkan.

## 10. Checklist keamanan
- [ ] RLS aktif di semua tabel, tanpa policy publik; bucket privat.
- [ ] Service role key hanya ada di modul `server-only`.
- [ ] Semua input divalidasi dengan zod (email, nama maksimal 100 karakter, WA berformat 62…, MIME & ukuran file dicek di server, bukan hanya di klien).
- [ ] Rate limit untuk: order, redeem, admin login, resend.
- [ ] Cookie httpOnly + secure + sameSite.
- [ ] Tidak ada data pribadi (email, WA) di log publik atau di klien, selain data milik user itu sendiri.
- [ ] Halaman `/ketentuan` menjelaskan: data yang disimpan (nama, email, WA, foto bukti) dan tujuannya, foto dihapus paling lama 30 hari setelah diproses, kode bersifat pribadi, tidak ada refund kecuali karena kesalahan sistem.

## Ketentuan implementasi dan uji penerimaan
- Sebelum menyetujui, cocokkan nominal, waktu dan referensi transaksi dengan riwayat merchant. Simpan referensi unik untuk mencegah satu pembayaran dipakai dua kali. Server menentukan produk aktif dan nominal dari database.
- Batasi EXECUTE approve_order pada role server. Cabut hak PUBLIC, anon dan authenticated, gunakan search_path tetap yang aman dan nama objek berkualifikasi. Tambahkan batas unik licenses.order_id untuk pesanan yang terhubung. Uji bahwa klien publik tidak dapat menyetujui pesanan.
- Kunci baris lisensi saat memeriksa kuota dan mendaftarkan perangkat dalam satu transaksi. Uji dua pendaftaran bersamaan saat kuota tinggal satu.
- Gunakan kunci idempotensi unik per pengajuan. Pengulangan oleh pemilik pengajuan mengembalikan pesanan semula. Jangan menampilkan pesanan lama hanya berdasarkan kecocokan email. Pengiriman email ulang memakai lisensi lama dan dibatasi tiga kali per 24 jam berjalan. Status pesanan membedakan disetujui dari email berhasil dikirim.
- Uji validasi ukuran dan dekode gambar di server pada hosting target. Bila HEIC gagal dibaca, beri instruksi memilih JPG/PNG dan pertahankan isian form. Bersihkan unggahan jika pembuatan pesanan gagal.
- Jalankan tugas terjadwal yang menghapus bukti pada tenggat 30 hari sejak reviewed_at, dengan retry dan pemantauan kegagalan. Tombol admin menjadi cadangan.

## 11. Operasi retensi bukti bayar

1. Siapkan satu jadwal per situs aktif. Setel `PROOF_RETENTION_SECRET` yang sama di server situs dan di lingkungan scheduler. Gunakan token acak minimal 32 karakter dengan huruf, angka, `_` atau `-`.
2. Di scheduler, setel `PROOF_RETENTION_ORIGIN` ke origin HTTPS situs, misalnya `https://kelas.example`. Jalankan `node scripts/run-proof-retention.mjs` dari direktori portal setiap jam, misalnya `0 * * * *` pada cron. Gunakan Node.js 20.9 atau lebih baru dan setel kebijakan scheduler agar satu situs hanya punya satu eksekusi aktif.
3. Simpan log scheduler dan kirim pemberitahuan operasi saat proses berakhir dengan exit code `1` atau bila `proof_retention_succeeded` tidak muncul untuk situs dalam dua jam. Log `proof_retention_retry` menunjukkan percobaan ulang. Runner melakukan sampai tiga percobaan untuk kegagalan sementara, dengan jeda 5 detik lalu 30 detik.
4. Setelah migrasi database diterapkan, jalankan perintah sekali untuk memastikan jadwal bisa menjangkau situs dan mendapat `proof_retention_succeeded`. Saat ada peringatan, periksa konfigurasi token dan origin, lalu periksa status database dan bucket. Setelah layanan pulih, jalankan ulang perintah atau gunakan tombol pembersihan di admin.
