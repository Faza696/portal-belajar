# Panduan belajar MSP — Edisi FINAL

**Berkas utama: `MSP_Chapter_7_8_FINAL.html`**

Buka berkas tersebut di browser. Tidak perlu instalasi atau koneksi internet untuk materi dan fungsi belajar. Tautan referensi NIST memerlukan internet bila ingin dibuka.

## Isi

- 18 pelajaran Chapter 7–8 dengan rumus, contoh, asumsi, dan pembahasan.
- 73 soal dengan penilaian mandiri dan mode ujian.
- 8 soal diagnostik yang diperiksa otomatis.
- 10 kalkulator, pilihan basis Z, dan perhitungan t otomatis.
- Simulasi distribusi rata-rata dan cakupan interval kepercayaan.
- Contoh terpadu, kamus simbol, ringkasan rumus, tabel referensi, dan peta cakupan slide.
- Pencarian, mode fokus, pembesaran teks, catatan, serta cadangan yang dapat dipulihkan.

## Penyempurnaan akhir

Kamus simbol dan materi pembuka diperjelas: proporsi dibedakan dari persentase, simpangan baku disebut secara tepat, dan parameter tidak selalu dianggap tidak diketahui. Interval proporsi pada jumlah keberhasilan 0 atau n diberi penjelasan eksplisit mengenai keterbatasan pendekatannya.

Tombol kembali ke contoh awal kini juga membersihkan kesalahan validasi browser. Contoh terpadu dapat langsung mengisi dan menjalankan kalkulator t. Pencarian soal menerima nomor tepat, seperti `29` atau `#37`.

Di dashboard, buka **Atur isi cetak / PDF** untuk memilih panduan lengkap, ringkasan rumus, 73 soal tanpa pembahasan, atau 73 soal dengan pembahasan. Pilihan juga berlaku saat menggunakan tombol cetak di bagian atas. Pratinjau browser menentukan pembagian halaman akhir.

## Catatan dan progres

Gunakan **Unduh catatan & progres** sebelum membersihkan penyimpanan browser atau berpindah perangkat. **Pulihkan cadangan** menerima JSON dari versi 10, 11, dan Final. Data dibaca dan diperiksa dahulu; penerapan hanya dilakukan setelah tombol Terapkan ditekan. Data dengan nomor yang sama diganti, sedangkan nomor lain dipertahankan.

Penyimpanan browser dapat berbeda antar-lokasi berkas. Bila progres versi lama tidak terlihat, unduh cadangannya dari versi lama lalu pulihkan di edisi Final.

## Pemeriksaan

95 dari 95 pemeriksaan otomatis lulus di Chromium, tanpa kesalahan skrip yang tercatat. Pemeriksaan mencakup hasil kalkulator, validasi dan reset input, Z dan t, pencarian, soal, kuis, ujian, simulasi HiDPI, penyimpanan, impor-ekspor, kondisi offline, serta pilihan cetak. Tampilan juga diperiksa pada ukuran desktop dan ponsel; pengujian lebar mencakup 360, 390, 768, dan 1440 piksel.

Tampilan cetak terpilih diperiksa melalui mode cetak browser. Pembagian semua halaman PDF pada setiap browser/printer tidak diuji. Berkas HTML tidak memerlukan skrip, font, atau stylesheet dari internet.

Hasil pemeriksaan: `tmp/verification-final.json`. Sumber edisi final: `src/build_final.py`, `src/final.js`, dan `src/final.css`. Versi sebelumnya dan PDF sumber tetap tersedia sebagai arsip.
