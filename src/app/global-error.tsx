'use client';

export default function GlobalError({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <html lang="id">
      <body style={{ margin: 0, fontFamily: 'system-ui, -apple-system, "Segoe UI", sans-serif', background: '#f8fafc', color: '#0f172a' }}>
        <main style={{ maxWidth: '32rem', margin: '0 auto', padding: '4rem 1.25rem', display: 'grid', gap: '1rem', justifyItems: 'start' }}>
          <h1 style={{ margin: 0, fontSize: '1.75rem', lineHeight: 1.2 }}>Terjadi kesalahan</h1>
          <p style={{ margin: 0, lineHeight: 1.6, color: '#475569' }}>Aplikasi gagal dimuat. Coba muat ulang halaman ini.</p>
          <button
            type="button"
            onClick={reset}
            style={{ minHeight: '44px', padding: '.55rem 1.15rem', border: '1px solid transparent', borderRadius: '999px', background: 'linear-gradient(135deg, #0f766e 0%, #047857 100%)', color: '#ffffff', fontWeight: 700, fontSize: '.92rem', cursor: 'pointer' }}
          >Muat ulang</button>
        </main>
      </body>
    </html>
  );
}
