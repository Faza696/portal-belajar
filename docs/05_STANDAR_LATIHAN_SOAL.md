# 05 — Standar Latihan Soal

## 1. Format file
`content/<site>/<matkul>/soal/<NN-slug-bab>.yaml`:
```yaml
- id: al-03-02-001            # <matkul>-<bab>-<subbab>-<nomor>, unik di seluruh situs
  subbab: invers-obe          # slug subbab
  tipe: uraian                # pg | isian | uraian | benar-salah
  tingkat: 2                  # 1 mudah, 2 sedang, 3 setara ujian
  sumber: "Kuis 2 2025 no. 3" # atau "PR P8 no. 2", "Buatan", "Buku <judul> hlm. x"
  gratis: false
  soal: |
    Tentukan invers dari $A=\begin{bmatrix}3&1\\5&2\end{bmatrix}$ menggunakan OBE.
  pilihan: []                 # khusus pg: 4–5 opsi (teks/markdown)
  jawaban: |                  # pg: huruf (mis. "C"); isian: nilai/ekspresi; uraian: jawaban akhir singkat
    $A^{-1}=\begin{bmatrix}2&-1\\-5&3\end{bmatrix}$
  toleransi: null             # khusus isian numerik, mis. 0.01
  pembahasan: |               # markdown + KaTeX, langkah LENGKAP sesuai docs/04 bagian 3
    (tulis seluruh langkah di sini)
  petunjuk: |                 # opsional, ditampilkan sebelum pembahasan
    Mulai dari matriks diperbesar [A | I].
  tag: [invers, obe]
```
Validasi dengan zod di `scripts/validate-soal.ts` (`npm.cmd run validate:soal`): id unik, field wajib terisi, soal `pg` punya jawaban yang ada di pilihan, dan `pembahasan` tidak kosong serta lolos cek frasa terlarang.

## 2. Jumlah & komposisi
- Per subbab: minimal 5 soal (minimal 1 tingkat 1, 2 tingkat 2, dan 1 tingkat 3).
- Semua soal latihan/PR/kuis/UTS dari sumber dosen wajib masuk (dengan `sumber` diisi).
- Per bab: total minimal 15 soal. Untuk pilihan ganda, pengecohnya harus masuk akal (diambil dari kesalahan umum), dan pembahasannya menjelaskan kenapa opsi lain salah.
- Angka di soal buatan sendiri juga diverifikasi dengan skrip, sama seperti contoh soal.

## 3. Tampilan & interaksi (komponen `<Latihan>` dan halaman `/latihan`)
- Kartu soal: nomor, badge tingkat & sumber, lalu soalnya.
- PG: pilih opsi → "Periksa" → hijau/merah.
- Isian: input → periksa (numerik dengan toleransi; ekspresi dibandingkan sebagai teks yang sudah dinormalisasi).
- Uraian: tombol "Saya sudah mengerjakan" → bandingkan dengan pembahasan → user menandai sendiri "Benar/Salah".
- Tombol "Petunjuk" dan "Lihat pembahasan". Pembahasan bisa dibuka per langkah ("Tampilkan langkah berikutnya") atau sekaligus ("Tampilkan semua").
- Progres disimpan di localStorage dengan kunci `progres:<site>:<licenseId>`, dan ditampilkan di halaman bab & dashboard (persentase subbab dibaca, soal benar).
- Halaman `/latihan/<matkul>`: filter bab, tingkat, sumber, dan status (belum/salah/benar), plus tombol "Kerjakan ulang yang salah".
- Opsional (fase lanjut): mode ujian dengan soal acak + timer.
