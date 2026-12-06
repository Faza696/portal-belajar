'use client';

import Link from 'next/link';
import { useState, type FormEvent } from 'react';
import { api, displayTime, message, statusLabel, type OrderState } from './api';
import styles from './commerce.module.css';

type Query = { email: string; publicId: string };
type Result = { publicId: string; status: OrderState; rejectReason: string | null; emailSentAt: string | null };

export function OrderStatus({ initialOrder }: { initialOrder: string }) {
  const [query, setQuery] = useState<Query>({ email: '', publicId: initialOrder });
  const [match, setMatch] = useState<{ query: Query; result: Result }>();
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [feedback, setFeedback] = useState('');

  async function lookup(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError('');
    setFeedback('');
    setMatch(undefined);
    setBusy(true);
    const key = { email: query.email.trim(), publicId: query.publicId.trim().toUpperCase() };
    try { setMatch({ query: key, result: await api<Result>('/api/orders/status', key) }); }
    catch (error) { setError(message(error)); }
    finally { setBusy(false); }
  }

  async function resend() {
    if (!match || busy) return;
    setError('');
    setFeedback('');
    setBusy(true);
    try {
      await api('/api/orders/resend', match.query);
      setFeedback('Permintaan kirim ulang diproses. Periksa kotak masuk, Spam, dan Promosi.');
      setMatch({ ...match, result: await api<Result>('/api/orders/status', match.query) });
    } catch (error) { setError(message(error)); }
    finally { setBusy(false); }
  }

  return <div className={styles.stack}>
    <form className={`${styles.panel} ${styles.stack}`} onSubmit={lookup}>
      <label>Email<input autoComplete="email" type="email" maxLength={254} value={query.email} onChange={(event) => setQuery({ ...query, email: event.target.value })} disabled={busy} required /></label>
      <label>Nomor pesanan<input placeholder="ORD-ABC234" autoComplete="off" maxLength={30} value={query.publicId} onChange={(event) => setQuery({ ...query, publicId: event.target.value })} disabled={busy} required /></label>
      <button className="action primary" disabled={busy} aria-busy={busy || undefined}>{busy ? 'Memeriksa…' : 'Cek status'}</button>
    </form>
    {error && <p className={styles.error} role="alert">{error}</p>}
    {feedback && <p className={styles.notice} role="status">{feedback}</p>}
    {match && <section className={styles.panel} aria-live="polite">
      <p className={styles.code}>{match.result.publicId}</p>
      <h2>{statusLabel[match.result.status]}</h2>
      {match.result.status === 'pending' && <p>Admin akan memeriksa bukti pembayaran. Proses ini dapat memakan waktu hingga 1×24 jam.</p>}
      {match.result.status === 'approved' && (match.result.emailSentAt ?
        <><p>Email kode akses dikirim pada {displayTime(match.result.emailSentAt)}. Periksa juga folder Spam atau Promosi.</p><Link className="action primary" href="/masuk">Masuk dengan kode</Link></> :
        <><p>Pengiriman email kode akses belum berhasil. Kamu bisa meminta pengiriman ulang hingga tiga kali dalam 24 jam.</p><button className="action primary" disabled={busy} aria-busy={busy || undefined} onClick={() => void resend()}>{busy ? 'Mengirim…' : 'Kirim ulang kode'}</button></>)}
      {match.result.status === 'rejected' && <><p>{match.result.rejectReason}</p><Link className="action" href="/beli">Beli lagi</Link></>}
    </section>}
  </div>;
}
