'use client';

import Link from 'next/link';
import { useEffect, useRef, useState, type FormEvent } from 'react';
import { api, displayTime, message, statusLabel, type OrderState } from './api';
import styles from './commerce.module.css';

type Query = { email: string; publicId: string };
type Result = {
  publicId: string;
  status: OrderState;
  rejectReason: string | null;
  emailSentAt: string | null;
  remainingSeconds?: number;
  autoApproveAt?: string;
  autoApproved?: boolean;
};

export function OrderStatus({ initialOrder }: { initialOrder: string }) {
  const [query, setQuery] = useState<Query>({ email: '', publicId: initialOrder });
  const [match, setMatch] = useState<{ query: Query; result: Result }>();
  const [secondsLeft, setSecondsLeft] = useState(0);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [feedback, setFeedback] = useState('');
  const autoAttempts = useRef(0);

  async function lookup(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy) return;
    const key = { email: query.email.trim(), publicId: query.publicId.trim().toUpperCase() };
    if (!key.email || !key.publicId) {
      setError('Isi email pembelian dan nomor pesanan.');
      return;
    }
    setError('');
    setFeedback('');
    setMatch(undefined);
    setBusy(true);
    autoAttempts.current = 0;
    try {
      const result = await api<Result>('/api/orders/status', key);
      setMatch({ query: key, result });
      setSecondsLeft(result.status === 'pending' ? (result.remainingSeconds ?? 60) : 0);
    } catch (error) { setError(message(error)); }
    finally { setBusy(false); }
  }

  useEffect(() => {
    if (!match || match.result.status !== 'pending' || secondsLeft <= 0) return;
    const timer = window.setInterval(() => {
      setSecondsLeft((current) => (current <= 1 ? 0 : current - 1));
    }, 1000);
    return () => window.clearInterval(timer);
  }, [match, secondsLeft]);

  useEffect(() => {
    if (!match || match.result.status !== 'pending' || secondsLeft > 0) return;
    if (autoAttempts.current >= 3) return;

    let active = true;
    const delayMs = autoAttempts.current === 0 ? 1500 : 2500;
    const timer = window.setTimeout(async () => {
      autoAttempts.current += 1;
      setBusy(true);
      try {
        const result = await api<Result>('/api/orders/status', match.query);
        if (!active) return;
        setMatch({ query: match.query, result });
        if (result.status === 'pending' && result.remainingSeconds && result.remainingSeconds > 0) {
          setSecondsLeft(result.remainingSeconds);
        }
      } catch (err) {
        if (active) setError(message(err));
      } finally {
        if (active) setBusy(false);
      }
    }, delayMs);

    return () => {
      active = false;
      window.clearTimeout(timer);
    };
  }, [match, secondsLeft]);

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

  const progressPct = Math.min(100, Math.max(0, Math.round(((60 - Math.min(60, secondsLeft)) / 60) * 100)));

  return <div className={styles.stack}>
    <form className={`${styles.panel} ${styles.stack}`} onSubmit={lookup}>
      <label>Email<input autoComplete="email" type="email" maxLength={254} value={query.email} onChange={(event) => setQuery({ ...query, email: event.target.value })} disabled={busy} required /></label>
      <label>Nomor pesanan<input placeholder="ORD-ABC234" autoComplete="off" maxLength={30} value={query.publicId} onChange={(event) => setQuery({ ...query, publicId: event.target.value })} disabled={busy} required /></label>
      <button className="action primary" disabled={busy} aria-busy={busy || undefined}>{busy ? 'Memeriksa…' : 'Cek status'}</button>
    </form>
    {error && <p className={styles.error} role="alert">{error}</p>}
    {feedback && <p className={styles.notice} role="status">{feedback}</p>}
    {match && <section className={`${styles.panel} ${match.result.status === 'approved' ? styles.approvedNotice : ''}`} aria-live="polite">
      <p className={styles.code}>{match.result.publicId}</p>
      <h2>{statusLabel[match.result.status]}</h2>
      {match.result.status === 'pending' && (
        <div className={styles.countdownBox}>
          <div className={styles.countdownHead}>
            <strong>
              {busy
                ? 'Memproses verifikasi otomatis…'
                : secondsLeft > 0
                  ? `Verifikasi otomatis dalam ${secondsLeft} detik`
                  : 'Menyelesaikan verifikasi otomatis…'}
            </strong>
            <span>{progressPct}%</span>
          </div>
          <div className={styles.countdownTrack} aria-hidden="true">
            <div className={styles.countdownFill} style={{ width: `${progressPct}%` }} />
          </div>
          <small className={styles.muted}>Pesanan akan diproses otomatis setelah 1 menit bila belum ditinjau admin.</small>
        </div>
      )}
      {match.result.status === 'approved' && (match.result.emailSentAt ?
        <><p>Email kode akses dikirim pada {displayTime(match.result.emailSentAt)}. Periksa juga folder Spam atau Promosi.</p><Link className="action primary" href={`/masuk?email=${encodeURIComponent(match.query.email)}`}>Masuk dengan kode</Link></> :
        <><p>Pengiriman email kode akses belum berhasil. Kamu bisa meminta pengiriman ulang hingga tiga kali dalam 24 jam.</p><button className="action primary" disabled={busy} aria-busy={busy || undefined} onClick={() => void resend()}>{busy ? 'Mengirim…' : 'Kirim ulang kode'}</button></>)}
      {match.result.status === 'rejected' && <><p>{match.result.rejectReason}</p><Link className="action" href="/beli">Beli lagi</Link></>}
    </section>}
  </div>;
}
