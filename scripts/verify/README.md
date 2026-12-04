# Verifikasi hitungan materi dan latihan

Untuk setiap subbab hitungan, simpan skrip Python di `scripts/verify/<matkul>/<NN>_<slug-subbab>.py`. Contohnya `scripts/verify/msp/07_teorema-limit-pusat.py`.

- Beri setiap `<Contoh>` atribut `id`, `tingkat` (`mudah`, `sedang`, atau `ujian`), serta `hasil` bila ada hitungan. Untuk contoh konseptual, tandai `hitungan="false"`.
- Isi `hasil` pada soal hitungan di YAML. Gunakan `hitungan: false` untuk soal konseptual.
- Skrip menghitung hasil dari data soal dan mencetak satu objek JSON dari ID ke hasil. Gunakan angka atau string. Tulis pecahan, matriks, atau angka dengan presisi tertentu sebagai string yang sama di konten dan keluaran verifikasi.
- Cocokkan langkah antara, notasi, serta cakupan materi dan soal dengan sumber saat meninjau MDX dan YAML. Skrip memeriksa kecocokan hasil yang dicatat untuk setiap ID.

```powershell
npm.cmd run lint:materi
npm.cmd run validate:soal
```

- Gunakan `-- --preview` di akhir kedua perintah untuk memeriksa subbab Teorema Limit Pusat beserta tepat tiga soal gratisnya. Ketiganya harus mencakup tingkat 1, 2, dan 3.
- Gunakan `-- --pilot` untuk memeriksa Teorema Limit Pusat, Luas antara Dua Kurva, dan Kombinasi Linier sebelum Checkpoint 3. Tiap subbab memerlukan minimal lima soal unik, termasuk satu soal tingkat 1, dua soal tingkat 2, dan satu soal tingkat 3. Pemeriksaan struktur materi, ID, serta hasil Python tetap berjalan.
- Jalankan tanpa argumen untuk memeriksa seluruh konten produksi. Setiap subbab memerlukan minimal lima soal dengan distribusi tingkat yang sama seperti pilot. Setiap bab memerlukan minimal 15 soal.
