# 06 — Desain UI

## 1. Arah desain
- Bersih, tenang, dan fokus untuk membaca. Referensi rasa: dokumentasi Stripe/Vercel, Khan Academy, Brilliant. Hindari gaya "template AI": gradien ramai, emoji berlebihan, kartu dengan bayangan tebal, teks warna-warni.
- Mobile-first, karena sebagian besar mahasiswa membuka lewat HP.
- Satu warna aksen per matkul untuk membantu orientasi.

## 2. Token desain
- Font: UI & judul **Plus Jakarta Sans**; teks materi **Inter** (tawarkan alternatif Source Serif 4 di Checkpoint 2); kode **JetBrains Mono**. Muat lewat `next/font`.
- Teks materi: 17px (HP 16px), line-height 1.75, lebar kolom maksimal ±72 karakter (≈720px).
- Skala judul: h1 32/40, h2 24/32, h3 20/28 (px). Jarak antarbagian lega (margin-top h2 48px).
- Warna netral: abu kebiruan (Tailwind `slate`/`zinc`). Latar terang `#FFFFFF`/`#FAFAFA`, latar gelap `#0B0F17`.
- Aksen: Kalkulus `blue-600`, Aljabar Linier `violet-600`, MSP `teal-600`. Situs umum: Agama `emerald-600`, PPKn `red-600`, Pancasila `amber-600`, B. Indonesia `sky-600`. Kontras teks minimal WCAG AA.
- Radius 12px untuk kartu, 8px untuk tombol. Bayangan halus saja.

## 3. Halaman
1. **Landing (`/`)**: hero (nama situs, 1 kalimat manfaat, tombol "Beli akses Rp2.000" & "Coba gratis"); kartu 3 matkul (warna aksen, jumlah bab/subbab/soal dihitung otomatis dari konten); "Isi lengkapnya" (accordion daftar bab & subbab, judul saja); contoh tampilan (screenshot asli halaman materi & latihan); cara beli dalam 3 langkah; FAQ; footer (kontak, ketentuan).
2. **Beli / Status / Masuk**: satu kolom sempit (maksimal 480px), langkah bernomor, pesan error yang jelas dalam Bahasa Indonesia.
3. **Dashboard belajar (`/belajar`)**: sapaan, kartu tiap matkul dengan progresnya, "Lanjutkan dari yang terakhir dibaca", pintasan ke lembar rumus & bank soal.
4. **Halaman materi (Fumadocs)**: sidebar kiri (matkul → bab → subbab, dengan tanda centang untuk subbab yang selesai), konten di tengah, "Di halaman ini" di kanan (desktop), breadcrumb, estimasi waktu baca, tombol "Tandai selesai", serta navigasi Sebelumnya/Berikutnya di bawah. Di HP, sidebar menjadi drawer dan TOC menjadi dropdown.
5. **Latihan / Bank soal**: lihat docs/05.
6. **Lembar rumus per matkul**: dikelompokkan per bab, setiap rumus menaut ke subbabnya.
7. **Admin**: lihat docs/03 bagian 7; tombol besar, tata letak satu kolom.
8. Halaman 404 dan halaman "Akses dibutuhkan" untuk konten terkunci (tampilkan judul + deskripsi + tombol beli/masuk).

## 4. Komponen MDX (wajib dibuat & didokumentasikan di `src/components/materi/README.md`)
| Komponen | Kegunaan | Tampilan |
|---|---|---|
| `<TujuanBelajar>` | daftar tujuan | kotak netral dengan ikon target |
| `<Definisi judul="">` | definisi formal | garis kiri berwarna aksen matkul, label "Definisi" |
| `<Teorema judul="">` | teorema/sifat | label "Teorema/Sifat", latar aksen yang sangat pudar |
| `<Rumus judul="">` | rumus penting | kotak rumus di tengah, tombol salin LaTeX |
| `<Bukti>` | bukti/penurunan | bisa dibuka-tutup, default tertutup |
| `<Contoh judul="" tingkat={1}>` + `<Langkah>` | contoh soal & langkah-langkahnya | kartu; tiap `<Langkah>` bisa dibuka satu per satu atau sekaligus |
| `<Catatan>`, `<Tips>`, `<Peringatan>` | callout | ikon + warna (biru/hijau/kuning) |
| `<KesalahanUmum>` | salah vs benar | dua kolom merah/hijau (bertumpuk di HP) |
| `<Ringkasan>` | ringkasan akhir | kotak netral |
| `<Latihan bab subbab jumlah?>` | soal dari YAML | lihat docs/05 |
| `<Gambar src alt caption>` | gambar/SVG | next/image, bisa diperbesar |
| `<TabelGeser>` | tabel lebar | scroll horizontal di HP |

Rumus panjang: blok KaTeX harus bisa digeser horizontal, tidak boleh terpotong. Untuk HP, pecah persamaan panjang menjadi beberapa baris `aligned`.

## 5. QA tampilan (wajib sebelum checkpoint)
- Cek di ukuran 360×800, 768×1024, dan 1280×800, dalam mode terang & gelap (pakai skill chrome-devtools atau screenshot Playwright). Simpan screenshot ke `docs/screenshots/`.
- Tidak ada overflow horizontal di halaman, kecuali di dalam blok rumus/tabel yang memang bisa digeser.
- Lighthouse HP minimal 90 (Performance, Accessibility, Best Practices).
- Navigasi keyboard berfungsi dan fokus terlihat; semua gambar punya alt.
