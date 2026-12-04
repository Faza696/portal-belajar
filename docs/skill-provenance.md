# Skill pengembangan Portal Belajar

Skill tersimpan di `.agents/skills`. Pilih skill yang sesuai dengan pekerjaan dan baca referensi yang diperlukan. Aturan proyek di `AGENTS.md` tetap berlaku, termasuk kelengkapan materi dosen, pembatasan akses konten berbayar, dan penyimpanan hasil instalasi di drive `D:`.

| Skill | Gunakan untuk | Sumber |
| --- | --- | --- |
| [vercel-react-best-practices](../.agents/skills/vercel-react-best-practices/SKILL.md) | Kinerja React dan Next.js, pemuatan data, dan ukuran bundle | [Vercel Labs](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices) |
| [vercel-composition-patterns](../.agents/skills/vercel-composition-patterns/SKILL.md) | Komposisi komponen, pengelolaan state, dan API React 19 | [Vercel Labs](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/composition-patterns) |
| [frontend-design](../.agents/skills/frontend-design/SKILL.md) | Desain antarmuka, tipografi, tata letak, dan salinan UI | [Anthropic](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/frontend-design) |
| [web-design-guidelines](../.agents/skills/web-design-guidelines/SKILL.md) | Audit aksesibilitas dan UX memakai aturan lokal | [Vercel Labs](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/web-design-guidelines) |
| [systematic-debugging](../.agents/skills/systematic-debugging/SKILL.md) | Penelusuran akar masalah dan pengujian yang gagal sesekali | [Superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging) |
| [verification-before-completion](../.agents/skills/verification-before-completion/SKILL.md) | Verifikasi hasil perubahan sebelum melaporkan keberhasilan | [Superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion) |
| [context-optimization](../.agents/skills/context-optimization/SKILL.md) | Efisiensi konteks agen dan pemilihan referensi | [Provenans dan lisensi](../.agents/skills/context-optimization/SOURCE.md) |
| [humanizer](../.agents/skills/humanizer/SKILL.md) | Menyunting prosa agar lebih lugas dan alami, dengan tetap mempertahankan semua isi materi | [Provenans dan lisensi](../.agents/skills/humanizer/SOURCE.md) |
| [gh-address-comments](../.agents/skills/gh-address-comments/SKILL.md) | Meninjau dan menindaklanjuti komentar pada pull request | [OpenAI](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-address-comments) |
| [gh-fix-ci](../.agents/skills/gh-fix-ci/SKILL.md) | Mendiagnosis pemeriksaan GitHub Actions yang gagal pada pull request | [OpenAI](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-fix-ci) |
| [playwright](../.agents/skills/playwright/SKILL.md) | Menguji navigasi dan interaksi portal di browser, termasuk lebar 360 px dan 1280 px | [OpenAI](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/playwright) |
| [screenshot](../.agents/skills/screenshot/SKILL.md) | Mengambil tangkapan layar desktop atau jendela saat diperlukan | [OpenAI](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/screenshot) |

Vercel menyatakan lisensi MIT di README repositori. Aturan audit UI menyertakan lisensi MIT di folder referensi. Paket Anthropic dan OpenAI menyertakan Apache 2.0. Paket Playwright juga menyertakan atribusi Microsoft di `NOTICE.txt`. Kedua paket Superpowers menyertakan lisensi MIT. [Lisensi Vercel](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/README.md#license) · [Sumber aturan audit UI](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md)

## Cara pakai

Sebutkan skill yang ingin dipakai dalam permintaan, misalnya “Pakai `playwright` untuk cek halaman latihan di lebar 360 px.” Baca `SKILL.md` yang dipilih dan buka referensinya sesuai kebutuhan. Penyimpanan skill di proyek menyediakan pilihan untuk tugas yang relevan, tanpa memuat isi seluruh paket secara otomatis.

Pemeriksaan pull request dan CI memerlukan repositori GitHub privat yang sudah terhubung beserta hak aksesnya. Sebelum memakai skrip opsional, periksa kompatibilitas dengan Windows dan versi paket proyek. Gunakan jalur di `D:` untuk instalasi, cache, direktori sementara, profil browser, dan hasil tangkapan atau pengujian. Periksa aturan jaringan proyek sebelum menjalankan perintah yang mengakses layanan luar.
