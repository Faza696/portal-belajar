# Panduan MSP Chapter 7–8 · Edisi 10

Buka `MSP_Chapter_7_8_Panduan_Belajar_v10.html` di Chrome atau Edge. File ini mandiri: materi, kalkulator, simulasi, dan latihan tidak membutuhkan internet. File v9 serta PDF sumber dipertahankan.

## Yang diperbarui

- Tampilan hijau dengan hierarki bacaan lebih jelas, navigasi ponsel yang dapat ditutup, mode fokus, dan ukuran teks lebih besar.
- Dashboard jalur belajar, tombol lanjut ke pelajaran yang belum dipahami, serta perkiraan waktu membaca.
- 18 pelajaran dan 73 soal tetap tersedia; ditambah 8 pertanyaan diagnostik dengan pemeriksaan jawaban otomatis dan rekomendasi pelajaran ulang.
- Klarifikasi asumsi CLT, generalisasi sampel nonprobabilitas, perbedaan proporsi dan persentase, interpretasi interval, serta keterbatasan interval proporsi pada hitungan kecil.
- Pemisahan tegas antara materi sumber dan tambahan belajar. Angka audit dicocokkan dengan slide sumber; referensi tambahan NIST disertakan di bagian referensi.
- Kalkulator t menggunakan perhitungan kuantil yang lebih stabil. Nilai Z dapat mengikuti tabel PPT atau kuantil Normal presisi, dengan basis perhitungan ditampilkan.
- Validasi input, tombol kembali ke contoh awal, dan pemberitahuan ketika hasil perlu dihitung ulang setelah input berubah.
- Simulasi tidak lagi membesar setiap kali dijalankan pada layar HiDPI. Grafik memiliki legenda, angka sumbu, dan ringkasan teks.
- Pencarian seluruh materi, kondisi tanpa hasil, dan pemulihan bagian tersembunyi ketika tautan navigasi dipilih.
- Mode ujian membersihkan filter yang berbenturan dan mengunci pembahasan serta penilaian mandiri sampai selesai.
- Catatan per pelajaran, penyimpanan progres, serta unduhan arsip JSON.
- Tampilan cetak membuka pembahasan dan memulihkan keadaan semula setelah pencetakan.

## Hasil pemeriksaan

55 dari 55 pemeriksaan otomatis lulus di Chromium, tanpa kesalahan skrip browser yang tercatat. Pemeriksaan meliputi hasil 10 kalkulator, kuantil t, input tidak valid, pergantian basis Z, kuis, ujian, pencarian, penyimpanan, simulasi berulang, akses offline, dan kontrol cetak. Tidak ditemukan ID ganda atau tautan bagian yang rusak. Tidak ada luapan horizontal halaman pada lebar 360, 390, 768, dan 1440 piksel; tabel lebar tetap dapat digeser di dalam wadahnya.

Tampilan awal, pelajaran dengan rumus, simulasi ponsel, dan gaya cetak diperiksa secara visual. Pemeriksaan gaya cetak bukan pemeriksaan seluruh pagination PDF pada setiap browser atau printer.

## Penggunaan

1. Pilih **Mulai belajar**, lalu jalur yang sesuai.
2. Tandai pelajaran yang sudah dipahami; tombol lanjut mengikuti progres itu.
3. Gunakan kuis diagnostik untuk menguji konsep. Untuk 73 soal bank latihan, kerjakan dahulu dan nilai sendiri setelah membaca pembahasan.
4. Input kalkulator menggunakan angka tanpa pemisah ribuan; gunakan titik untuk desimal, misalnya `0.03`. Hasil memakai format Indonesia.
5. Catatan dan progres bergantung pada browser serta lokasi file. Unduh arsip sebelum berpindah perangkat atau membersihkan penyimpanan browser. Arsip JSON dapat dibaca, tetapi belum memiliki fitur impor otomatis.
6. Tombol **Cetak / Simpan sebagai PDF** membuka dialog cetak browser. Materi panjang; gunakan pratinjau untuk memilih halaman yang dibutuhkan.

Kode penyempurnaan dan pemeriksaan tersedia di folder `src`; hasil pemeriksaan terperinci ada di `tmp/verification.json`.
