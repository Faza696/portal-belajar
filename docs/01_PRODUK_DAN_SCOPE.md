# 01 — Produk & Scope

## 1. Ringkasan
- Pemilik: mahasiswa S-1 Statistika Unpad.
- Produk: website rangkuman LENGKAP mata kuliah + latihan soal, berbayar murah (Rp2.000 per paket) sebagai bentuk apresiasi usaha, bukan untuk mencari untung besar. Target awal ±20–100 pembeli (teman seangkatan).
- Dua situs dari satu codebase:

| Situs | `SITE` | Pengguna | Mata kuliah |
|---|---|---|---|
| Situs 1 (dibangun sekarang) | `statistika` | Mahasiswa Statistika | Kalkulus I, Aljabar Linier, Metode Statistika Parametrik (MSP) |
| Situs 2 (nanti, Fase 7) | `umum` | Mahasiswa lintas jurusan | Agama, PPKn, Pancasila, Bahasa Indonesia |

- Kedua situs memakai database, sistem pembayaran, dan halaman admin yang sama, tetapi kode aksesnya berbeda per paket (kode situs statistika tidak membuka situs umum, dan sebaliknya).
- "Dua aplikasi" yang dibayangkan pemilik (web belajar + web verifikasi) diwujudkan sebagai SATU aplikasi Next.js dengan area `/admin` terlindungi password, yang bisa dipasang di layar utama HP (PWA). Jadi pemilik cukup mengurus satu proyek.

## 2. Masalah versi lama (yang harus diperbaiki)
1. Materi terlalu ringkas: banyak topik, langkah pengerjaan, dan contoh yang dilompati.
2. Tampilan jelek dan berantakan. Semuanya ada di satu file HTML raksasa (MSP 25,5 MB karena berisi 492 gambar base64), jadi lambat.
3. Progres hanya tersimpan di localStorage, dan belum ada sistem akses/pembayaran.

## 3. Fitur WAJIB (MVP)
Publik (tanpa kode):
- Landing page: penjelasan singkat, daftar isi lengkap tiap matkul (judul bab/subbab terlihat), harga, cara beli, FAQ, contoh halaman gratis.
- Pratinjau gratis: subbab yang ditandai `gratis: true` (default: subbab pertama tiap matkul + 3 soal contoh per matkul).
- Halaman Beli (`/beli`), Status Pesanan (`/status`), Masuk dengan kode (`/masuk`), Ketentuan & Privasi (`/ketentuan`).

Berbayar (dengan kode):
- Materi per matkul → bab → subbab, dengan rumus (KaTeX), tabel, gambar/grafik, dan contoh soal bertahap.
- Latihan soal per subbab & per bab, dengan pembahasan langkah lengkap yang bisa dibuka/tutup.
- Bank soal per matkul dengan filter (bab, tingkat, sumber: kuis/UTS/PR/buatan).
- Penanda progres (subbab sudah dibaca, soal sudah dijawab benar) yang disimpan di perangkat (localStorage).
- Pencarian judul/heading materi.
- Mode gelap dan tampilan responsif di HP.
- Lembar rumus per matkul. Lembar ini dibuat SETELAH materi lengkap ada, dan bukan pengganti materi.

Admin (pemilik):
- Daftar pesanan masuk + foto bukti, tombol Setujui / Tolak, pengiriman kode otomatis via email, pengelolaan lisensi (cari, cabut, reset perangkat, kirim ulang, buat kode manual), statistik sederhana. Harus nyaman dipakai di HP.

## 4. Fitur OPSIONAL (hanya setelah MVP & disetujui pemilik)
- Mode ujian (soal acak + timer), sinkronisasi progres ke cloud, kalkulator (matriks, distribusi), grafik interaktif, cetak PDF, pembayaran otomatis (lihat docs/03 bagian 9), AI tutor.

## 5. Di luar scope
- Akun dengan password/sign-up, forum/komentar, aplikasi mobile native, DRM berat. Pemilik sadar kode bisa saja dibagikan; pencegahannya cukup yang ringan: kode terikat email + maksimal satu perangkat + bisa dicabut admin.

## 6. Harga & lisensi (default, bisa diubah di tabel `products`)
- Paket Statistika (3 matkul): Rp2.000.
- Paket Umum (4 matkul): Rp2.000 (nanti).
- Masa berlaku: default tanpa kedaluwarsa (`expires_at = null`); bisa diisi tanggal akhir semester bila pemilik mau.

## 7. Keputusan pelaksanaan
| Keputusan | Pilihan proyek |
|---|---|
| K1 | Ruang Statistika / Ruang Umum |
| K2 | Preview lokal. Uji hosting dan syarat penggunaan berbayar sebelum Fase 4, konfirmasi produksi di Fase 6. |
| K3 | Gmail SMTP khusus proyek |
| K4 | Telegram teks saja |
| K5 | Tanpa kedaluwarsa |
| K6 | Satu perangkat per lisensi. Admin dapat mereset perangkat untuk pindah. |
| K7 | Subbab pertama dan 3 soal per matkul |
| K8 | Gunakan QRIS pemilik saat tersedia. Gunakan data uji selama pengembangan. |
| K9 | Inventaris Fase 1, cocokkan dengan RPS dan konfirmasi celah di Checkpoint 1. |
| K10 | Subdomain hosting |
| K11 | MSP, Aljabar Linier, Kalkulus I |
