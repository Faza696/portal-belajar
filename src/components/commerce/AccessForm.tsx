'use client';

import Link from 'next/link';
import { useState, type FormEvent } from 'react';
import { api, message } from './api';
import styles from './commerce.module.css';

function deviceId() {
  const fromCookie = document.cookie.split('; ').find((pair) => pair.startsWith('did='))?.slice(4);
  const fromStorage = (() => {
    try { return localStorage.getItem('did'); } catch { return null; }
  })();
  const existing = [fromCookie, fromStorage].find((value) => value && /^[a-f0-9]{8}(-[a-f0-9]{4}){3}-[a-f0-9]{12}$/i.test(value));
  const id = existing ?? crypto.randomUUID();
  try { localStorage.setItem('did', id); } catch { /* the cookie is the fallback */ }
  document.cookie = `did=${id}; Path=/; Max-Age=31536000; SameSite=Lax${location.protocol === 'https:' ? '; Secure' : ''}`;
  return id;
}

export function AccessForm({ initialEmail, next, prefix, support }: {
  initialEmail: string; next?: string; prefix: string; support?: string;
}) {
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setBusy(true);
    setError('');
    try {
      const result = await api<{ next: string }>('/api/redeem', {
        email: String(form.get('email')).trim().toLowerCase(),
        code: String(form.get('code')).toUpperCase().replace(/[\s-]/g, ''),
        deviceId: deviceId(),
        next,
      });
      location.assign(result.next);
    } catch (error) { setError(message(error)); setBusy(false); }
  }

  return <div className={styles.stack}>
    <form className={`${styles.panel} ${styles.stack}`} onSubmit={submit}>
      <label>Email<input name="email" type="email" autoComplete="email" defaultValue={initialEmail} maxLength={254} required /></label>
      <label>Kode akses<input name="code" autoCapitalize="characters" autoCorrect="off" spellCheck={false} placeholder={`${prefix}-XXXX-XXXX`} maxLength={64} required /></label>
      {error && <p className={styles.error} role="alert">{error}</p>}
      <button className="action primary" disabled={busy}>{busy ? 'Memeriksa…' : 'Masuk'}</button>
    </form>
    <div className={styles.row}><Link href="/status">Cek status pesanan</Link><Link href="/beli">Beli akses</Link>{support && <a href={support} target="_blank" rel="noopener noreferrer">Hubungi admin</a>}</div>
  </div>;
}
