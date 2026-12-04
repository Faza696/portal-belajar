# QA preview offline Fase 2

Buka [index.html](preview/index.html) dari folder preview. Jika menggunakan ZIP, ekstrak terlebih dahulu dan buka `index.html` di Chrome. Semua aset preview berada di dalam folder dan halaman terbuka dengan alamat `file://`.

| Halaman | 360 px | 768 px | 1280 px |
| --- | --- | --- | --- |
| Beranda | Terang dan gelap | Terang dan gelap | Terang dan gelap |
| Dashboard belajar | Terang dan gelap | Terang dan gelap | Terang dan gelap |
| Bank soal | Terang dan gelap | Terang dan gelap | Terang dan gelap |
| Teorema Limit Pusat | Terang dan gelap | Terang dan gelap | Terang dan gelap |
| Latihan Teorema Limit Pusat | Terang dan gelap | Terang dan gelap | Terang dan gelap |

Pada 30 kombinasi, Chrome memeriksa judul halaman, tema, tautan internal, gambar, teks alternatif, fokus Tab, lebar gulir, dan galat JavaScript. Screenshot serta log JSONL ada di `docs/screenshots`.

Alur interaktif yang lolos:

- Beranda → materi → dashboard → bank soal → latihan → dashboard.
- Ubah tema terang ke gelap dan pertahankan tema lewat navigasi.
- Buka contoh dengan rumus MathML dan tandai materi selesai. Dashboard menampilkan tautan lanjut baca dan progres 1 dari 1.
- Kirim jawaban pilihan ganda yang salah, ulangi soal yang salah, lalu pilih jawaban yang benar.
- Cek angka di luar toleransi dan angka benar dengan pemisah desimal koma.
- Buka petunjuk, baca langkah pembahasan berikutnya, lalu tampilkan semua langkah.
- Bandingkan jawaban uraian, lakukan penilaian mandiri, dan gunakan filter tipe. Penghitung menampilkan 3 dari 3 soal benar.

Preview menyalin materi dan soal gratis dari MDX/YAML proyek. Tema dan progres baca dibawa lewat URL navigasi internal. Status jawaban latihan berlaku untuk halaman latihan yang sedang dibuka. Pengujian ini menggunakan Chrome desktop dalam mode headless.

Jalankan ulang dari root proyek:

```powershell
node scripts/preview/build.cjs
node scripts/preview/qa.cjs > docs/screenshots/preview-qa.jsonl
```

Generator menggunakan dependensi npm `yaml`, dengan Python dan PyYAML sebagai cadangan. QA mendukung variabel lingkungan `CHROME_PATH` untuk lokasi Chrome yang berbeda.
