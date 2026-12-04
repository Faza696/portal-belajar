# 04 — Standar Materi (PALING PENTING)

> Pemilik menolak versi lama karena materinya terlalu ringkas dan banyak langkah yang dilompati. Dokumen ini adalah kontrak kualitas. Kalau ragu antara "ringkas" dan "lengkap", selalu pilih lengkap.

## 1. Prinsip
1. **Cakupan 100% dari sumber dosen.** Semua definisi, teorema/sifat, rumus, notasi, contoh soal, latihan/PR, soal kuis/UTS tahun lalu, dan catatan papan tulis yang ada di sumber harus ada di web.
2. **Lengkap > ringkas.** Tidak ada batas panjang. Subbab yang terlalu panjang dipecah menjadi beberapa halaman (mis. "Invers Matriks (1): Metode Adjoin" dan "Invers Matriks (2): Metode OBE").
3. **Tidak ada langkah yang dilompati.** Pembaca yang baru pertama kali belajar harus bisa mengikuti setiap baris tanpa perlu mencoret-coret sendiri untuk mengisi celah.
4. **Benar.** Semua angka diverifikasi dengan skrip. Notasi dan istilah mengikuti dosen.
5. **Konkret dulu, abstrak belakangan.** Mulai dari situasi nyata yang memunculkan pertanyaan di kepala pembaca → intuisi akal sehat → definisi formal → rumus (dibedah maknanya dengan bahasa lisan) → prosedur → contoh mudah → sedang → setara ujian → kesalahan umum → latihan.
6. **Ditulis dengan suara tutor sebaya, bukan diktat atau salinan PPT.** Sumber dosen adalah jangkar isi, notasi, dan angka — BUKAN gaya bahasa. Bangun ulang penjelasan dari nol untuk mahasiswa semester 1 dengan sapaan "kamu"/"kita", kalimat aktif, transisi natural, dan penjelasan arti simbol saat pertama muncul. Istilah Inggris ditulis dalam kurung saat pertama kali disebut.

## 2. Struktur wajib setiap subbab (file MDX)
Frontmatter:
```yaml
---
title: "Invers Matriks dengan Operasi Baris Elementer"
description: "Cara mencari invers matriks n×n dengan mereduksi [A | I] menjadi [I | A⁻¹]."   # 1 kalimat; dipakai di daftar isi & pencarian
matkul: aljabar-linier
bab: 3
urutan: 2
ujian: uas                      # opsional: pra-uts | uas (untuk pemetaan Fokus UAS)
gratis: false
sumber:
  - "14102026.pdf hlm. 5–12"
  - "Kuis 2 2025 no. 3"
prasyarat: ["operasi-baris-elementer", "matriks-identitas"]
estimasi_menit: 25
---
```
Urutan bagian di badan halaman (pakai komponen dari docs/06 dan `src/components/materi/README.md`):
1. **Tujuan belajar**: 2–5 poin "Setelah halaman ini kamu bisa ...".
2. **Prasyarat**: tautan ke subbab yang harus dipahami lebih dulu, plus pengingat 1–3 kalimat tentang inti pentingnya.
3. **Gambaran/intuisi**: kenapa konsep ini ada, dengan analogi atau gambar, tanpa rumus berat. Gunakan `<BahasaGampang>` dan `<CekPaham>` agar pembaca langsung menangkap logikanya tanpa harus bertanya ulang ke AI.
4. **Definisi formal**: di dalam `<Definisi>`; semua simbol dijelaskan dengan `<KamusSimbol>` bila simbol baru banyak muncul.
5. **Teorema/sifat/rumus**: di dalam `<Teorema>`/`<Rumus>`; sebutkan syarat berlakunya, cara membaca rumus dengan kata-kata, serta `<KapanDipakai>` untuk sinyal kata kunci soal. Sertakan bukti/penurunan bila ada di sumber atau bila membantu pemahaman (boleh di dalam blok `<Bukti>` yang bisa dibuka).
6. **Prosedur langkah demi langkah**: daftar bernomor "Langkah 1, 2, 3 ..." yang bisa diikuti untuk SEMUA soal tipe ini, termasuk cara mengecek jawaban.
7. **Contoh soal**: semua contoh dari sumber dan minimal tiga contoh berbeda yang mewakili mudah, sedang, dan setara ujian. Untuk materi `ujian: uas`, tambahkan `<FokusUAS>` yang membedah pola soal UAS tahun lalu. Setiap contoh memakai `<Contoh>` dengan `<Langkah>` dan pembahasan lengkap (lihat bagian 3).
8. **Kesalahan umum**: `<KesalahanUmum>` berisi 3–6 pasangan `<Salah>` dan `<Benar>`.
9. **Ringkasan**: `<Ringkasan>` berisi poin-poin inti + rumus kunci. Ringkasan HANYA ada di akhir sebagai pengulangan, bukan pengganti isi.
10. **Latihan**: `<Latihan bab="..." subbab="..." />` yang menampilkan minimal 5 soal dari YAML (docs/05).

## 3. Standar pembahasan (berlaku untuk contoh & latihan)
Umum:
- Tulis "Diketahui", "Ditanya", "Jawab" (atau "Langkah 1 ...") secara eksplisit.
- Satu baris = satu operasi. Sebutkan alasan/aturan di setiap baris, mis. "(sifat distributif)", "(aturan rantai)", "(R₂ → R₂ − 3R₁)".
- Pakai `\begin{aligned}` untuk rantai persamaan. Jangan menumpuk beberapa operasi dalam satu tanda "=".
- Akhiri dengan jawaban akhir yang ditandai jelas (`\boxed{}`) dan, kalau memungkinkan, **pengecekan** (substitusi balik, A·A⁻¹ = I, menurunkan hasil integral, dsb.).
- Pembulatan: simpan pecahan atau presisi penuh selama perhitungan, bulatkan hasil akhir sesuai aturan dosen, dan aturan pembulatan disebutkan.

Khusus **Kalkulus I**:
- Limit: tunjukkan bentuk tak tentu yang muncul, teknik yang dipakai (faktorisasi, kali sekawan, L'Hôpital bila diizinkan dosen), dan setiap penyederhanaan.
- Turunan: sebutkan aturan yang dipakai di setiap baris (pangkat, perkalian, pembagian, rantai, implisit). Untuk fungsi komposisi, tulis u dan du/dx secara terpisah.
- Integral: tulis substitusinya (u = ..., du = ...), ubah batas untuk integral tentu, dan untuk integral parsial pakai tabel u, dv, du, v.
- Sertakan grafik bila konsepnya visual (limit sepihak, kekontinuan, garis singgung, luas daerah).

Khusus **Aljabar Linier**:
- Setiap OBE ditulis operasinya DAN matriks lengkap hasilnya. Tampilkan satu OBE per langkah dengan matriks hasilnya. Ikuti urutan baris target dan bentuk operasi pada catatan dosen. Cocokkan contoh mini bagian 7 dengan CATATAN PR sebelum dipakai dalam materi.
- Determinan: tulis ekspansi kofaktor/minor secara lengkap, atau langkah reduksi ke bentuk segitiga beserta perubahan tanda/faktornya.
- SPL: matriks diperbesar → bentuk eselon → kesimpulan jenis solusi (tunggal/banyak/tidak ada) beserta alasannya → solusi parametrik kalau solusinya banyak.
- Ruang vektor/basis/transformasi linear: periksa setiap syarat (aksioma) satu per satu.
- Verifikasi semua hasil dengan sympy (`Matrix.rref()`, `det()`, `inv()`, `eigenvects()`).

Khusus **MSP**:
- Uji hipotesis selalu memakai 7 langkah: (1) H₀ dan H₁; (2) taraf nyata α; (3) statistik uji yang dipakai & alasan memilihnya (σ diketahui/tidak, n besar/kecil, sampel berpasangan/bebas, ragam sama/tidak); (4) daerah kritis (gambar kurva + nilai tabel; sebutkan tabel & derajat bebasnya); (5) hitung statistik uji dengan substitusi angka lengkap & nilai antaranya; (6) keputusan (tolak/gagal tolak H₀) + p-value bila relevan; (7) kesimpulan dalam kalimat sesuai konteks soal.
- Selang kepercayaan: rumus → substitusi → batas bawah & batas atas → interpretasi yang benar.
- Distribusi peluang: tulis fungsi peluang/kepadatan, parameternya, langkah standardisasi (Z = (X − μ)/σ), dan nilai tabel yang dibaca.
- ANOVA/regresi: tabel ANOVA lengkap (JK, db, KT, F) dan cara menghitung setiap selnya.
- Nilai tabel dihitung dengan scipy lalu dicocokkan dengan tabel dosen. Kalau berbeda karena pembulatan tabel, pakai nilai tabel dosen dan beri catatan.
- Sertakan juga cara di Excel bila sumber (praktikum) memakai Excel (mis. `=NORM.S.INV()`, `=T.TEST()`).

## 4. Proses kerja per subbab (wajib diikuti agent)
1. Buka `research/<matkul>/outline.md`, lalu ambil subbab berikutnya beserta daftar sumbernya.
2. Baca sumber aslinya. Untuk halaman yang berisi rumus, coretan, atau tabel, render halamannya ke PNG (`scripts/extract/render_pdf.py`, PyMuPDF, 150–200 dpi) dan BACA GAMBARNYA. Jangan hanya mengandalkan teks hasil ekstraksi, karena ekstraksi teks sering merusak rumus.
3. Tulis checklist isi subbab di coverage.md (semua butir dari sumber).
4. Tulis MDX sesuai struktur di bagian 2.
5. Tulis/ubah `scripts/verify/<matkul>/<bab>_<subbab>.py` yang menghitung ulang SEMUA angka di contoh & soal. Jalankan, lalu perbaiki kalau ada yang berbeda.
6. Jalankan `npm.cmd run lint:materi` dan `npm.cmd run validate:soal`.
7. Buka halamannya di browser (dev server) pada lebar 360px & 1280px: rumus tidak terpotong, tabel bisa digeser, gambar tampil.
8. Tandai butir coverage `SELESAI` beserta lokasinya (path file + heading).
9. Baru lanjut ke subbab berikutnya.

## 5. Aturan anti-ringkas untuk agent (baca ulang tiap sesi)
- Jangan pernah menulis lebih dari satu subbab dalam satu respons.
- Jangan "merangkum" sumber dan jangan pula sekadar menyalin/menerjemahkan kaku kalimat slide PPT; tugasmu membangun ulang penjelasan secara utuh dari nol dengan bahasa tutor sebaya sambil menjaga seluruh isi, notasi, dan angka sumber dosen.
- Bedah "kenapa", bukan cuma "berapa": setiap rumus wajib diterjemahkan ke bahasa lisan sebelum dipakai menghitung, dan setiap langkah contoh wajib menyertakan alasan singkat mengapa langkah itu diambil.
- Kalau respons terasa akan terlalu panjang, BERHENTI di batas bagian (mis. setelah Contoh 2) dan lanjutkan di langkah berikutnya. Jangan memangkas isi.
- Dilarang memakai frasa terlarang (lihat AGENTS.md A.4). Kalau `lint:materi` gagal, wajib diperbaiki.
- Dilarang menghapus contoh dari sumber dengan alasan "mirip" dengan contoh lain.
- Kalau sumber hanya memberi jawaban akhir, agent WAJIB menuliskan langkah lengkapnya sendiri dan memverifikasinya.

## 6. Yang harus dicek oleh `scripts/lint-materi.mjs`
- Frasa terlarang (tidak peka huruf besar/kecil, di luar blok kode): daftar di AGENTS.md A.4.
- Placeholder: `TODO`, `TBD`, `lorem`, `isi nanti`, `xxx`.
- Frontmatter wajib lengkap (title, description, matkul, bab, urutan, gratis, minimal 1 sumber).
- Validasi kesepuluh bagian pada bagian 2 beserta urutannya, tiga tingkat contoh dan referensi soal yang benar. Setiap contoh dan soal hitungan memiliki ID dan hasil yang dapat dibaca skrip dari MDX/YAML. Bandingkan dengan hasil hitung independen dan gagalkan pemeriksaan bila berbeda. Reviewer mencocokkan langkah, notasi dan cakupan dengan sumber asli.
- Tidak ada gambar base64 dan tidak ada tautan gambar yang filenya tidak ada.
- Skrip keluar dengan kode ≠ 0 kalau ada pelanggaran, dan menampilkan file:baris.

## 7. Contoh mini (gaya yang DIINGINKAN vs DITOLAK)
DITOLAK:
> Dengan OBE diperoleh A⁻¹ = [[2, −1], [−5, 3]].

DIINGINKAN:
> Tentukan invers dari $A=\begin{bmatrix}3&1\\5&2\end{bmatrix}$.
>
> Bentuk matriks diperbesar [A | I]:
> $$\left[\begin{array}{cc|cc} 3 & 1 & 1 & 0 \\ 5 & 2 & 0 & 1 \end{array}\right]$$
> **Langkah 1**: jadikan entri (1,1) bernilai 1 dengan R₁ → ⅓R₁
> $$\left[\begin{array}{cc|cc} 1 & \tfrac13 & \tfrac13 & 0 \\ 5 & 2 & 0 & 1 \end{array}\right]$$
> **Langkah 2**: nolkan entri (2,1) dengan R₂ → R₂ − 5R₁
> $$\left[\begin{array}{cc|cc} 1 & \tfrac13 & \tfrac13 & 0 \\ 0 & \tfrac13 & -\tfrac53 & 1 \end{array}\right]$$
> **Langkah 3**: jadikan entri (2,2) bernilai 1 dengan R₂ → 3R₂
> $$\left[\begin{array}{cc|cc} 1 & \tfrac13 & \tfrac13 & 0 \\ 0 & 1 & -5 & 3 \end{array}\right]$$
> **Langkah 4**: nolkan entri (1,2) dengan R₁ → R₁ − ⅓R₂
> $$\left[\begin{array}{cc|cc} 1 & 0 & 2 & -1 \\ 0 & 1 & -5 & 3 \end{array}\right]$$
> Jadi $A^{-1} = \begin{bmatrix} 2 & -1 \\ -5 & 3 \end{bmatrix}$.
>
> **Cek:** $AA^{-1} = \begin{bmatrix} 3\cdot2 + 1\cdot(-5) & 3\cdot(-1) + 1\cdot3 \\ 5\cdot2 + 2\cdot(-5) & 5\cdot(-1)+2\cdot3 \end{bmatrix} = \begin{bmatrix}1&0\\0&1\end{bmatrix}$ ✓

## 8. Situs umum (Fase 7): penyesuaian
Untuk Agama, PPKn, Pancasila, dan Bahasa Indonesia tidak ada verifikasi hitungan, tetapi wajib ada: kutipan dasar hukum/ayat/pasal yang persis beserta sumbernya, peta konsep per bab, contoh kasus, serta soal pilihan ganda & esai dengan pembahasan yang menjelaskan mengapa jawaban lain salah. Standar cakupan 100% dan anti-ringkas tetap berlaku.

Untuk soal normal standar, gunakan tabel dosen yang memuat luas dari 0 sampai z. Tunjukkan daerah arsiran, nilai tabel, serta cara memperoleh peluang yang diminta.
