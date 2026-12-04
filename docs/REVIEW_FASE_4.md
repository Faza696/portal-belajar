# Review Fase 4

Jalankan di PowerShell pada PC Windows. Gunakan dependensi proyek yang sudah terpasang.

```powershell
Set-Location D:\belajar\portal-belajar
node scripts/review-fase-4.mjs
```

Tunggu tulisan `Ready` di terminal. Terminal juga menampilkan sandi admin sementara dan lokasi gambar `bukti-simulasi.png`. Gunakan data contoh sepanjang pengujian. Pesanan, unggahan dan lisensi simulasi dihapus saat launcher berhenti.

1. Buka [Beli akses](http://127.0.0.1:3414/beli). Pastikan tulisan **Mode uji** terlihat. Isi nama `Pembeli Simulasi` dan email `pembeli@example.test`, lalu centang persetujuan dan lanjutkan. Pilih **Lanjut ke unggah** dan unggah `bukti-simulasi.png`. Salin nomor pesanan lengkap yang berawalan `ORD-`.
2. Buka [Status pesanan](http://127.0.0.1:3414/status) dengan email dan nomor itu. Status awalnya **Menunggu verifikasi**.
3. Buka [Admin](http://127.0.0.1:3414/admin) di tab lain. Gunakan sandi dari terminal, lalu buka pesanan yang tadi dibuat dan periksa gambar yang diunggah. Pilih **Setujui** dengan referensi contoh `SIMULASI-001`. Jika mencoba pesanan lain, pakai referensi berbeda.
4. Salin kode akses dari konfirmasi admin atau dari log email di terminal. Cek kembali status pesanan, lalu buka [Masuk dengan kode](http://127.0.0.1:3414/masuk) dan gunakan email pembeli beserta kode itu. Coba buka salah satu materi yang terkunci sebelum masuk.

5. Masuk lagi dari profil browser yang sama. Akses tetap terbuka. Di profil browser kedua, coba kode dan email yang sama. Permintaan harus ditolak. Untuk mencoba pindah, pilih **Reset perangkat** pada lisensi di admin, lalu masuk dari profil kedua.

## Review di HP Android lewat USB

1. Biarkan launcher berjalan di PC. Di Android, cari **Nomor bentukan** di Pengaturan dan ketuk tujuh kali untuk mengaktifkan **Opsi developer**. Buka **Opsi developer** dan aktifkan **Debugging USB**.
2. Sambungkan HP yang sudah dibuka kuncinya ke PC dengan kabel USB yang mendukung transfer data. Buka Chrome di kedua perangkat. Di Chrome PC, buka `chrome://inspect/#devices` dan centang **Discover USB devices**. Jika HP meminta izin debugging, izinkan untuk PC ini. Tunggu HP muncul di daftar.
3. Di Chrome PC, klik **Port forwarding**. Isi port perangkat `3414` dan alamat PC `127.0.0.1:3414`. Centang **Enable port forwarding**, klik **Done**, lalu tunggu indikator hijau. Jika launcher menampilkan port lain, gunakan port tersebut di kedua kolom dan di URL review. [Panduan Chrome DevTools](https://developer.chrome.com/docs/devtools/remote-debugging/local-server).
4. Di Chrome Android, buka `http://127.0.0.1:3414/beli` dan pastikan **Mode uji** terlihat. Ambil tangkapan layar halaman sebelum mengisi formulir, lalu pilih tangkapan layar itu dari galeri sebagai bukti simulasi. Jalankan langkah pembeli di HP, termasuk memeriksa status dan masuk dengan kode. Gunakan tab admin di PC untuk menyetujui pesanan dan mengambil kode.
5. Untuk memeriksa batas perangkat, coba masuk dari Chrome PC setelah kode aktif di HP. Setelah admin memilih **Reset perangkat**, masuk dari PC dan cek bahwa HP kehilangan akses saat memuat ulang halaman premium.

Launcher tetap mendengarkan di `127.0.0.1`. Koneksi HP melewati kabel USB tanpa membuka port ke LAN. Jika HP belum terdeteksi, cek izin debugging dan coba kabel atau port USB lain. Mode perangkat seluler DevTools pada lebar 360 px bisa dipakai untuk memeriksa tampilan dari PC sambil menunggu uji HP fisik.

Setelah selesai, matikan **Enable port forwarding** dan **Debugging USB**, cabut kabel, lalu tekan `Ctrl+C` di PowerShell. Jalankan ulang untuk memulai dengan data kosong dan sandi baru.
