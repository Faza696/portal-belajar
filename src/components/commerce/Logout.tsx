'use client';

import { useState } from 'react';
import { api, message } from './api';
import styles from './commerce.module.css';

export function Logout({ admin = false }: { admin?: boolean }) {
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  async function logout() {
    setBusy(true);
    setError('');
    try {
      await api(admin ? '/api/admin/logout' : '/api/logout', {});
      location.assign(admin ? '/admin/login' : '/');
    } catch (error) {
      setError(message(error));
      setBusy(false);
    }
  }

  return <div className={styles.stack}>
    <button type="button" className="action" onClick={() => void logout()} disabled={busy} aria-busy={busy || undefined}>{busy ? 'Keluar…' : 'Keluar'}</button>
    {error && <span className={styles.error} role="alert">{error}</span>}
  </div>;
}
