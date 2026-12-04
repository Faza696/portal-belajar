# Katalog skill Portal Belajar

Portal Belajar memiliki 57 skill yang tersimpan di `.agents/skills/<nama>/SKILL.md`. Katalog di bawah mencatat kegunaan, sumber, lisensi, dan kebutuhan alat tiap kelompok.

| Katalog | Jumlah | Cakupan |
| --- | ---: | --- |
| [Pengembangan portal](skill-provenance.md) | 12 | React, UI, aksesibilitas, debugging, verifikasi, GitHub, dan browser |
| [Data, statistik, dan riset](skills-data.md) | 13 | Eksplorasi data, statistik, komputasi, visualisasi, dan kajian pustaka |
| [Bahasa dan backend](skills-languages.md) | 16 | TypeScript, Python, Rust, Go, SQL, C++, Java, C#, Kotlin, Swift, PHP, dan desain API |
| [Desain, materi, dan perencanaan](skills-creative.md) | 8 | Tema visual, PDF, penulisan, desain modul, pemodelan domain, dan tes regresi |
| [Platform](skills-platform.md) | 8 | Supabase, PostgreSQL, Docker, bundel Next.js, Git, dan GitHub Actions |

Ke-13 skill pada katalog data adalah adaptasi lokal dari panduan K-Dense AI pada commit yang dicatat di katalog. Adaptasi tersebut menyediakan alur kerja yang memakai data lokal dan dependensi yang tersedia. Kajian pustaka juga dapat memakai sumber publik yang pengguna izinkan.

## Cara memakai skill di Codex

1. Buka folder proyek `D:\belajar\portal-belajar` dan mulai sesi Codex baru agar daftar skill proyek terbaca.
2. Pilih nama dari katalog dan sebutkan secara eksplisit di permintaan, misalnya `$typescript-pro`. Jika pilihan skill belum muncul di antarmuka, sertakan jalur `.agents/skills/typescript-pro/SKILL.md` dalam permintaan.
3. Beri konteks berupa berkas, data, atau halaman yang akan dikerjakan serta hasil yang diinginkan. Ikuti ketentuan proyek di [AGENTS.md](../AGENTS.md).

## Contoh permintaan

| Tugas | Permintaan yang bisa disalin |
| --- | --- |
| Data | `Pakai $exploratory-data-analysis untuk merangkum tipe kolom, nilai kosong, dan sebaran data pada CSV yang saya lampirkan.` |
| Kode | `Pakai $typescript-pro untuk menelusuri galat tipe di komponen yang saya sebutkan dan usulkan perbaikan yang sesuai dengan mode strict.` |
| Materi | `Pakai $pdf untuk menyalin definisi dan contoh dari halaman PDF dosen yang saya tunjuk, lalu catat cakupannya di content-audit.` |
| Desain | `Pakai $theme-factory untuk mengusulkan palet warna dan pasangan font bagi halaman contoh, dengan mengacu pada standar desain portal.` |
| Pengujian | `Pakai $playwright untuk menguji apakah navigasi halaman latihan bisa dipakai pada viewport 360 px dan 1280 px.` |
| Basis data | `Pakai $supabase-postgres-best-practices untuk meninjau migrasi SQL yang saya tunjuk dan jelaskan dampak indeks serta aturan aksesnya.` |

## Kebutuhan lingkungan

Panduan dan referensi Markdown dapat dibaca di proyek. Menjalankan contoh, skrip, atau pengujian memerlukan runtime dan paket yang sesuai, seperti Python atau R untuk analisis, browser untuk Playwright, dan Docker untuk build kontainer. Pemeriksaan pull request dan CI membutuhkan akses ke repositori GitHub proyek. Operasi Supabase membutuhkan akses ke lingkungan yang relevan. Ambil versi dari konfigurasi proyek dan katalog skill. Simpan instalasi, cache, direktori sementara, dan hasil kerja di drive `D:` sesuai aturan proyek.
