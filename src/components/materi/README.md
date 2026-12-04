# Komponen MDX materi

Rute materi mendaftarkan komponen dari `index.tsx` dan menghubungkan `Latihan` ke soal pada situs yang aktif. Tulis konten Markdown di antara tag pembuka dan tag penutup dengan satu baris kosong di tiap sisinya.

| Komponen | Penggunaan |
|---|---|
| `TujuanBelajar` | Membungkus daftar hasil belajar yang bisa diperiksa. |
| `BahasaGampang judul` | Menjelaskan konsep dengan bahasa sehari-hari dan analogi sebelum definisi formal. |
| `KapanDipakai judul` | Menjelaskan sinyal kata kunci di soal untuk memilih metode/rumus yang tepat. |
| `KamusSimbol judul` | Membungkus tabel kamus simbol, arti, dan contoh angka nyata. |
| `FokusUAS judul` | Menyoroti pola soal, jebakan, dan catatan penting dari arsip UAS tahun lalu. |
| `CekPaham pertanyaan jawaban judul` | Kartu pertanyaan cepat untuk menguji pemahaman intuisi sebelum lanjut ke rumus. |
| `Definisi judul` | Menjelaskan istilah dan notasi secara formal. |
| `Teorema judul` | Menyatakan asumsi dan kesimpulan teorema atau sifat. |
| `Rumus judul latex` | Menampilkan rumus terpusat dengan keterangan rata kiri dan tombol salin LaTeX. |
| `Bukti judul` | Menyimpan penurunan di bagian yang dapat dibuka. |
| `Contoh judul tingkat id hasil` | Menampilkan contoh dengan tingkat `mudah`, `sedang`, atau `ujian`. Gunakan `hitungan="false"` untuk contoh konseptual. |
| `Langkah judul` | Menjadi anak langsung `Contoh`. Langkah pertama memuat soal dan langkah berikutnya bisa dibuka satu per satu atau sekaligus. |
| `Catatan judul`, `Tips judul`, `Peringatan judul` | Menandai catatan, petunjuk penyelesaian, dan peringatan. |
| `KesalahanUmum`, `Salah`, `Benar` | Membandingkan kekeliruan dengan perbaikannya dalam grid dua kolom. |
| `Ringkasan` | Merangkum hasil belajar di akhir materi. |
| `Latihan bab subbab jumlah` | Memuat soal dari bab dan subbab yang dituju. |
| `Gambar src alt caption width height` | Menampilkan gambar dengan `next/image` (`unoptimized` otomatis untuk `/materi-berbayar/...`) dan tautan ukuran penuh. |
| `TabelGeser judul` | Membungkus tabel yang memerlukan gulir horizontal. |
