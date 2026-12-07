'use client';

import Link from 'next/link';
import { useEffect, useId, useRef, useState, type FormEvent } from 'react';
import { api, message } from './api';
import styles from './commerce.module.css';

const SAVED_LOGIN = 'portal_belajar_saved_login_v1';

function forgetLogin() {
  try { localStorage.removeItem(SAVED_LOGIN); } catch { /* Storage may be disabled. */ }
}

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
  const emailInput = useRef<HTMLInputElement>(null);
  const codeInput = useRef<HTMLInputElement>(null);
  const rememberHint = useId();

  useEffect(() => {
    try {
      const item = localStorage.getItem(SAVED_LOGIN);
      if (!item) return;
      const saved: unknown = JSON.parse(item);
      if (!saved || typeof saved !== 'object' || !('email' in saved) || !('code' in saved)
        || typeof saved.email !== 'string' || typeof saved.code !== 'string') return;
      const email = saved.email.trim();
      const code = saved.code.trim();
      if (!email || email.length > 254 || !code || code.length > 64) return;
      const emailField = emailInput.current;
      const codeField = codeInput.current;
      if (!emailField || !codeField) return;
      if (!initialEmail && !emailField.value) emailField.value = email;
      if (!codeField.value && emailField.value.trim().toLowerCase() === email.toLowerCase()) {
        codeField.value = code;
      }
    } catch { /* A missing or invalid saved login leaves the form ready for manual entry. */ }
  }, [initialEmail]);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy) return;
    const form = new FormData(event.currentTarget);
    const email = String(form.get('email')).trim();
    const code = String(form.get('code')).trim();
    if (!email || !code) {
      setError('Isi email pembelian dan kode akses.');
      return;
    }
    const rememberMe = form.has('rememberMe');
    setBusy(true);
    setError('');
    try {
      const result = await api<{ next: string }>('/api/redeem', {
        email: email.toLowerCase(),
        code: code.toUpperCase().replace(/[\s-]/g, ''),
        deviceId: deviceId(),
        next,
        rememberMe,
      });
      if (rememberMe) {
        try { localStorage.setItem(SAVED_LOGIN, JSON.stringify({ email, code })); }
        catch { /* Login still succeeds when storage is unavailable. */ }
      } else {
        forgetLogin();
      }
      location.assign(result.next);
    } catch (error) { setError(message(error)); setBusy(false); }
  }

  return <div className={styles.stack}>
    <form className={`${styles.panel} ${styles.stack}`} onSubmit={submit}>
      <label>Email<input ref={emailInput} name="email" type="email" autoComplete="email" defaultValue={initialEmail} maxLength={254} required /></label>
      <label>Kode akses<input ref={codeInput} name="code" autoCapitalize="characters" autoCorrect="off" spellCheck={false} placeholder={`${prefix}-XXXX-XXXX`} maxLength={64} required /></label>
      <div className={styles.rememberLogin}>
        <label className={styles.check}>
          <input
            name="rememberMe"
            type="checkbox"
            defaultChecked
            disabled={busy}
            aria-describedby={rememberHint}
            onChange={(event) => {
              if (event.currentTarget.checked) return;
              forgetLogin();
            }}
          />
          Ingat email &amp; kode di perangkat ini
        </label>
        <small id={rememberHint}>Jangan centang di perangkat bersama.</small>
      </div>
      {error && <p className={styles.error} role="alert">{error}</p>}
      <button className="action primary" disabled={busy}>{busy ? 'Memeriksa…' : 'Masuk'}</button>
    </form>
    <div className={styles.row}><Link className="action" href="/status">Cek status pesanan</Link><Link className="action" href="/beli">Beli akses</Link>{support && <a className="action" href={support} target="_blank" rel="noopener noreferrer">Hubungi admin</a>}</div>
  </div>;
}
