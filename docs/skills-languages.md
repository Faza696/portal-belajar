# Skill bahasa dan backend

Enam belas skill berikut tersedia di `.agents/skills/<nama>/SKILL.md`. Buka proyek `D:\belajar\portal-belajar` di Codex. Dalam permintaan, sebut nama skill, misalnya `$typescript-pro`, dan jelaskan kode atau masalah yang sedang dikerjakan.

| Skill | Kegunaan | Alat jika menjalankan contoh |
| --- | --- | --- |
| `api-designer` | Desain kontrak REST/OpenAPI, versi, paginasi, dan format kesalahan | Validator OpenAPI bila diperlukan |
| `cli-developer` | Flag, subperintah, bantuan, dan antarmuka CLI | Node.js, Python, atau Go, sesuai contoh |
| `cpp-pro` | C++ modern, template, konkurensi, dan performa | Kompiler C++20/23 dan CMake sesuai proyek |
| `csharp-developer` | C# modern, ASP.NET Core, EF Core, dan Blazor | .NET SDK sesuai proyek, contoh memakai .NET 10+ |
| `fastapi-expert` | Endpoint asinkron, model Pydantic, SQLAlchemy, dan tes | Python, FastAPI, dan Pydantic 2 |
| `golang-pro` | Goroutine, channel, interface, generik, dan pengujian | Go 1.26 untuk contoh terbaru |
| `graphql-architect` | Skema, resolver, DataLoader, federation, dan subscriptions | Runtime GraphQL sesuai proyek, Apollo untuk contoh federation |
| `java-architect` | Spring Boot, WebFlux, JPA, dan pengujian Java | JDK yang cocok dengan proyek, Spring Boot 3, dan Maven Wrapper bila tersedia |
| `kotlin-specialist` | Coroutines, Flow, Multiplatform, Compose, dan Ktor | Kotlin 1.9+, JDK, serta Gradle atau Android SDK sesuai target |
| `nestjs-expert` | Modul, controller, dependency injection, DTO, dan pengujian | Node.js dan NestJS sesuai proyek |
| `php-pro` | PHP dengan tipe ketat, pola Laravel dan Symfony, serta pengujian | PHP 8.3+ dan Composer, contoh framework memakai Laravel 12 atau Symfony 7.4 |
| `python-pro` | Type hints, async, pustaka standar, tes, dan pengemasan | Python 3.11+, alat seperti pytest, mypy, Ruff, atau Poetry sesuai proyek |
| `rust-engineer` | Ownership, lifetime, trait, error, async, dan pengujian | Rust dan Cargo, contoh menggunakan edisi 2021 |
| `sql-pro` | Query, window function, desain skema, dan analisis rencana eksekusi | PostgreSQL, MySQL, atau SQL Server sesuai dialek |
| `swift-expert` | SwiftUI, protocol, async, dan pengelolaan memori | Swift 5.9+, dan Xcode di macOS untuk target Apple |
| `typescript-pro` | Generik, type guard, tipe utilitas, dan konfigurasi strict | TypeScript 5.0+ dan toolchain yang tercatat di proyek |

Skill ini berupa Markdown dan dapat dibaca tanpa memasang alat di tabel. Saat menjalankan contoh, ikuti versi yang dipakai proyek dan aturan instalasi di `AGENTS.md`. Contoh penerbitan paket, penerapan, instalasi, atau perubahan basis data mengikuti otorisasi tugas. Jalankan `EXPLAIN ANALYZE` pada kueri yang sesuai di basis data pengujian karena perintah ini menjalankan kuerinya.

Semua folder disalin lengkap dari direktori `plugin/skills/` pada commit `111c923e6f2dd4ce293265af55662f1c36deb823`. Isi `SKILL.md` dan referensi diperiksa terhadap hash blob Git, dan setiap folder menyertakan salinan lisensi MIT. [Pohon sumber](https://github.com/Jeffallan/claude-skills/tree/111c923e6f2dd4ce293265af55662f1c36deb823/plugin/skills) · [Lisensi MIT](https://github.com/Jeffallan/claude-skills/blob/111c923e6f2dd4ce293265af55662f1c36deb823/LICENSE)
