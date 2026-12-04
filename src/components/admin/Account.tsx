'use client';

import { useState, type FormEvent } from 'react';
import { api, message } from '@/components/commerce/api';
import styles from './admin.module.css';

export function Login() {
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy(true);
    setError('');
    try {
      const password = new FormData(event.currentTarget).get('password');
      await api('/api/admin/login', { password });
      window.location.replace('/admin');
    } catch (problem) {
      setError(message(problem));
      setBusy(false);
    }
  }
  return <form className={styles.form} method="post" onSubmit={submit}>
    <label>Kata sandi<input name="password" type="password" autoComplete="current-password" maxLength={512} required /></label>
    <button className={styles.primary} disabled={busy}>{busy ? 'Memeriksa…' : 'Masuk'}</button>
    {error && <p role="alert">{error}</p>}
  </form>;
}

export function Logout() {
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);
  async function logout() {
    setBusy(true);
    setError('');
    try {
      await api('/api/admin/logout', {});
      window.location.replace('/admin/login');
    } catch (problem) {
      setError(message(problem));
      setBusy(false);
    }
  }
  return <div>
    <button type="button" onClick={logout} disabled={busy}>Keluar</button>
    {error && <p role="alert">{error}</p>}
  </div>;
}
