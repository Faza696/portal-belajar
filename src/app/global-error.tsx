'use client';

export default function GlobalError({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <html lang="id">
      <body>
        <main>
          <h1>Terjadi kesalahan</h1>
          <p>Aplikasi gagal dimuat. Coba muat ulang halaman ini.</p>
          <button type="button" onClick={reset}>Muat ulang</button>
        </main>
      </body>
    </html>
  );
}
