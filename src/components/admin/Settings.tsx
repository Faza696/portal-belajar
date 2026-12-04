'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { api, message } from '@/components/commerce/api';
import type { SITES } from '@/config/sites';
import styles from './admin.module.css';

export function Settings({ site }: { site: keyof typeof SITES }) {
  const router = useRouter();
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState('');
  const [error, setError] = useState('');
  async function clean() {
    if (!window.confirm('Hapus foto bukti yang pesanan terkaitnya sudah diproses lebih dari 30 hari?')) return;
    setBusy(true);
    setNotice('');
    setError('');
    try {
      const { removed } = await api<{ removed: number }>('/api/admin/proof-retention', { site });
      setNotice(removed > 0 ? removed + ' foto bukti dihapus.' : 'Tidak ada foto bukti yang perlu dihapus.');
      router.refresh();
    } catch (problem) {
      setError(message(problem));
    } finally {
      setBusy(false);
    }
  }
  return <section className={styles.card}>
    <h2>Retensi bukti pembayaran</h2>
    <p>Hapus foto dari pesanan yang sudah diproses lebih dari 30 hari.</p>
    <button type="button" className={styles.reject} disabled={busy} onClick={clean}>{busy ? 'Membersihkan…' : 'Hapus foto bukti lama'}</button>
    {notice && <p role="status">{notice}</p>}
    {error && <p role="alert">{error}</p>}
  </section>;
}
