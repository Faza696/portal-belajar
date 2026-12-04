# 02 — Arsitektur Teknis

## 1. Stack
| Lapisan | Pilihan | Alasan |
|---|---|---|
| Framework | Next.js versi stabil terbaru, App Router, TypeScript strict, folder `src/` | Standar industri, bisa di-deploy di mana saja |
| UI materi | **Fumadocs** (`fumadocs-ui`, `fumadocs-core`, `fumadocs-mdx`) | Sidebar, daftar isi kanan, breadcrumb, pencarian, dark mode, dan MDX sudah tersedia, jadi tampilan rapi tanpa membangun dari nol |
| Styling | Tailwind CSS (versi yang dipakai Fumadocs) + komponen shadcn/ui untuk halaman non-materi | Konsisten & modern |
| Ikon | lucide-react | |
| Matematika | `remark-math` + `rehype-katex` (+ CSS KaTeX) | Rumus cepat & tajam |
| Konten | MDX di `content/` (materi) dan YAML di `content/.../soal/` (soal), divalidasi dengan `zod` | Konten terpisah dari kode, mudah ditambah |
| Database & file | Supabase (Postgres + Storage), diakses HANYA dari server dengan service role key | Gratis, cukup untuk skala ini |
| Token akses | `jose` (JWT HS256) di cookie httpOnly | Ringan, bisa diverifikasi di middleware |
| Email | `nodemailer` (Gmail SMTP + App Password), dibungkus di `src/server/email.ts` supaya bisa diganti ke Resend | |
| Notifikasi | Telegram Bot API via `fetch` | Gratis, langsung masuk ke HP |
| Grafik statis | Python matplotlib → SVG di `public/figures (khusus grafik gratis)/...` (dibuat lewat skrip, bukan manual) | Akurat & ringan |
| Verifikasi hitungan | Python: sympy, numpy, scipy | |
| Tes | Vitest (unit: generator kode, validasi) dan Playwright (alur beli → admin → masuk) | |

Ikuti dokumentasi resmi versi yang terpasang (cek `package.json`), karena API Fumadocs/Next.js bisa berubah antar versi. Kalau dokumen ini bertentangan dengan dokumentasi resmi, ikuti dokumentasi resmi lalu catat di PROGRESS.md.

Catatan Next.js 16+: `middleware.ts` berganti nama menjadi `proxy.ts`. Pakai nama yang sesuai dengan versi terpasang.

## 2. Struktur folder
```
portal-belajar/
├─ AGENTS.md
├─ PROMPT_UNTUK_AGENT.md
├─ docs/                      # spesifikasi + PROGRESS.md + screenshots/
├─ content/
│  ├─ statistika/
│  │  ├─ kalkulus/
│  │  │  ├─ meta.json         # urutan bab
│  │  │  ├─ 01-fungsi/
│  │  │  │  ├─ meta.json
│  │  │  │  ├─ 01-pengertian-fungsi.mdx
│  │  │  │  └─ ...
│  │  │  └─ soal/01-fungsi.yaml
│  │  ├─ aljabar-linier/
│  │  └─ msp/
│  └─ umum/                   # Fase 7
├─ content-audit/<site>/<matkul>/coverage.md
├─ research/                  # hasil ekstraksi sumber (teks .md, outline), boleh masuk git (repo private)
├─ sources/                   # salinan/rendering PDF & PPT (MASUK .gitignore)
├─ public/
│  ├─ figures/<matkul>/...    # SVG/WebP khusus publik. Grafik berbayar di luar public, dilayani melalui route server yang memeriksa lisensi
│  ├─ qris/qris-statistika.png
│  └─ icons/                  # ikon PWA admin
├─ scripts/
│  ├─ extract/                # PDF/PPT → teks & gambar
│  ├─ verify/<matkul>/        # verifikasi angka per subbab
│  ├─ figures/<matkul>/       # matplotlib → SVG
│  ├─ lint-materi.mjs         # cek frasa terlarang, placeholder, struktur
│  └─ validate-soal.ts        # validasi YAML soal pakai zod
├─ supabase/migrations/0001_init.sql
└─ src/
   ├─ app/
   │  ├─ (marketing)/page.tsx            # landing
   │  ├─ (marketing)/beli/page.tsx
   │  ├─ (marketing)/status/page.tsx
   │  ├─ (marketing)/masuk/page.tsx
   │  ├─ (marketing)/ketentuan/page.tsx
   │  ├─ belajar/[[...slug]]/page.tsx    # materi (Fumadocs)
   │  ├─ latihan/[matkul]/[[...bab]]/page.tsx
   │  ├─ admin/...                       # login, pesanan, riwayat, lisensi, buat-kode, statistik
   │  └─ api/
   │     ├─ orders/route.ts              # POST buat pesanan + upload bukti
   │     ├─ orders/status/route.ts       # POST cek status (email + nomor pesanan)
   │     ├─ redeem/route.ts              # POST tukar kode → cookie
   │     ├─ session/route.ts              # DELETE keluar
   │     ├─ health/route.ts              # 1 query ringan (anti-pause Supabase)
   │     └─ search/route.ts              # dilindungi middleware
   ├─ components/ (materi/, latihan/, ui/, admin/)
   ├─ config/sites.ts                    # konfigurasi per SITE
   ├─ generated/free-routes.json         # dibuat saat build dari frontmatter
   ├─ lib/ (codes.ts, jwt.ts, device.ts, validators.ts)
   ├─ server/ (supabase.ts, email.ts, telegram.ts, licenses.ts, orders.ts, rate-limit.ts)  # semuanya `import "server-only"`
   └─ middleware.ts / proxy.ts
```

## 3. Konfigurasi multi-situs
`src/config/sites.ts`:
```ts
export const SITES = {
  statistika: {
    name: "Ruang Statistika",          // ganti sesuai K1
    productSlug: "paket-statistika",
    codePrefix: "ST",
    courses: [
      { slug: "kalkulus", title: "Kalkulus I", color: "blue" },
      { slug: "aljabar-linier", title: "Aljabar Linier", color: "violet" },
      { slug: "msp", title: "Metode Statistika Parametrik", color: "teal" },
    ],
    qrisImage: "/qris/qris-statistika.png",
  },
  umum: {
    name: "Ruang Umum",
    productSlug: "paket-umum",
    codePrefix: "UM",
    courses: [
      { slug: "agama", title: "Pendidikan Agama", color: "emerald" },
      { slug: "ppkn", title: "Pendidikan Kewarganegaraan", color: "red" },
      { slug: "pancasila", title: "Pancasila", color: "amber" },
      { slug: "bahasa-indonesia", title: "Bahasa Indonesia", color: "sky" },
    ],
    qrisImage: "/qris/qris-umum.png",
  },
} as const;

export const SITE = (process.env.SITE ?? "statistika") as keyof typeof SITES;
```
Loader konten hanya membaca `content/${SITE}/`. Satu repo dipakai oleh dua proyek hosting, masing-masing dengan env `SITE` yang berbeda. Halaman admin aktif di keduanya (datanya sama), tapi pemilik cukup memakai salah satunya.

## 4. Pembatasan akses (gating)
- Rute publik: `/`, `/beli`, `/status`, `/masuk`, `/ketentuan`, `/admin/login`, `/api/orders*`, `/api/redeem`, `/api/health`, aset statis, dan halaman materi/soal dengan `gratis: true`.
- Daftar rute gratis dibuat saat build (skrip membaca frontmatter → `src/generated/free-routes.json`), supaya middleware tidak perlu membaca file konten.
- Middleware untuk `/belajar/**`, `/latihan/**`, dan `/api/search`:
  1. Baca cookie `akses` lalu verifikasi JWT (`ACCESS_JWT_SECRET`). Payload: `{ lid, prod, did, bid?, iat, exp }`. Pastikan `prod` sama dengan produk situs ini.
  2. Tidak valid → redirect ke `/masuk?next=<path>` (untuk API: balas 401).
  3. Setiap akses terlindungi memeriksa status lisensi, masa berlaku, produk, perangkat terdaftar, dan kecocokan versi ikatan perangkat (`bid`) ke database. Reset mengubah versi ikatan dan membatalkan sesi sebelumnya. Token valid diperbarui setelah berumur 24 jam.
  4. Umur cookie 180 hari, `httpOnly`, `secure`, `sameSite=lax`, `path=/`.
- Pencarian: indeks hanya berisi judul + heading + deskripsi singkat. Endpoint pencarian dilindungi middleware. Pengunjung tanpa kode hanya bisa melihat daftar isi di landing.
- Jangan masukkan konten berbayar ke `sitemap.xml`, RSS, atau JSON publik. Pasang `noindex` di halaman berbayar.

## 5. Variabel lingkungan (wajib buat `.env.example` tanpa nilai rahasia)
```
SITE=statistika
NEXT_PUBLIC_SITE_URL=http://localhost:3000
SUPABASE_URL=
SUPABASE_SERVICE_ROLE_KEY=
ACCESS_JWT_SECRET=          # string acak minimal 32 karakter
ADMIN_PASSWORD=             # password admin pemilik
ADMIN_JWT_SECRET=           # string acak minimal 32 karakter
SMTP_HOST=smtp.gmail.com
SMTP_PORT=465
SMTP_USER=
SMTP_PASS=                  # Gmail App Password (16 karakter), BUKAN password Gmail
EMAIL_FROM_NAME=Ruang Statistika
EMAIL_MODE=smtp             # smtp | log (log = tidak kirim, hanya dicetak; dipakai saat tes)
TELEGRAM_BOT_TOKEN=
TELEGRAM_CHAT_ID=
OWNER_WHATSAPP=             # opsional, format 62xxxxxxxxxx
```

## 6. Hosting
- Kode harus jalan di Vercel maupun Netlify tanpa perubahan: rute API yang mengirim email pakai runtime Node.js, dan middleware hanya memakai `jose` + `fetch`.
- PENTING: paket gratis Vercel (Hobby) dibatasi untuk penggunaan pribadi non-komersial. Menjual akses, walaupun cuma Rp2.000, secara teknis termasuk komersial. Sebelum produksi (Fase 6), baca ToS terbaru Vercel, Netlify, dan Cloudflare, jelaskan ke pemilik, lalu pilih layanan sesuai K2 berdasarkan hasil uji sebelum Fase 4 dan konfirmasi saat peluncuran.
- Supabase Free: proyek di-pause kalau tidak ada aktivitas sekitar 7 hari. Buat GitHub Actions cron mingguan yang memanggil `/api/health` (melakukan 1 query) supaya tidak ter-pause. Cek ketentuan terbarunya.
- Repo GitHub private, dihubungkan ke hosting. Setiap push ke `main` → deploy otomatis; branch lain → preview.

## 7. Performa & kualitas
- Gambar: WebP/SVG, `next/image`, lazy-load. Tidak boleh ada gambar base64 di konten.
- Target Lighthouse (HP) minimal 90 untuk Performance, Accessibility, dan Best Practices di landing dan satu halaman materi.
- Halaman publik boleh statis. Untuk materi berbayar, validasi sesi dan produk di loader server sebelum membaca konten. Middleware membantu navigasi. Respons privat tidak boleh masuk cache bersama. Terapkan pemeriksaan yang sama pada pencarian, latihan, data navigasi, dan aset berbayar. Filter soal gratis di server sebelum serialisasi. Bundle publik hanya boleh memuat konten publik.
