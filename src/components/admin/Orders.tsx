'use client';

import { useRef, useState, type FormEvent } from 'react';
import { formatRupiah } from '@/config/sites';
import { api, displayTime, message, statusLabel } from '@/components/commerce/api';
import type { Order } from '@/lib/server/db';
import styles from './admin.module.css';

type ApprovalResult = { license: { code: string }; emailSent: boolean };
const reasons = ['Bukti tidak jelas', 'Nominal tidak sesuai', 'Bukti duplikat', 'Lainnya'];

function relativeTime(date: string) {
  const minutes = Math.round((new Date(date).getTime() - Date.now()) / 60_000);
  const format = new Intl.RelativeTimeFormat('id', { numeric: 'auto' });
  if (Math.abs(minutes) < 60) return format.format(minutes, 'minute');
  if (Math.abs(minutes) < 1440) return format.format(Math.round(minutes / 60), 'hour');
  return format.format(Math.round(minutes / 1440), 'day');
}

export function CodeActions({ code, whatsapp, siteName, loginUrl }: {
  code: string; whatsapp?: string | null; siteName?: string; loginUrl?: string;
}) {
  const [notice, setNotice] = useState('');
  async function copy() {
    try {
      await navigator.clipboard.writeText(code);
      setNotice('Kode disalin.');
    } catch {
      setNotice('Salin kode secara manual.');
    }
  }
  const isWhatsApp = whatsapp && /^628[0-9]{7,13}$/.test(whatsapp);
  function sendWhatsApp() {
    if (!isWhatsApp) return;
    const text = encodeURIComponent('Kode akses ' + (siteName ?? 'kamu') + ' ' + code + '.' + (loginUrl ? ' Masuk di ' + loginUrl : ''));
    window.open('https://wa.me/' + whatsapp + '?text=' + text, '_blank', 'noopener,noreferrer');
  }
  return <div>
    <code>{code}</code>
    <div className={styles.actions}>
      <button type="button" onClick={copy}>Salin kode</button>
      {isWhatsApp && <button type="button" onClick={sendWhatsApp}>Kirim via WhatsApp</button>}
    </div>
    <p role="status">{notice}</p>
  </div>;
}

function Proof({ src, reload }: { src: string; reload: () => void }) {
  const dialog = useRef<HTMLDialogElement>(null);
  const [zoom, setZoom] = useState(false);
  const [failed, setFailed] = useState(false);
  if (failed) return <div>
    <p className={styles.muted}>Bukti pembayaran gagal dimuat.</p>
    <button type="button" onClick={reload}>Muat ulang bukti</button>
  </div>;
  return <>
    <button type="button" className={styles.proofTrigger} aria-haspopup="dialog" onClick={() => dialog.current?.showModal()}>
      <img src={src} alt="Bukti pembayaran" className={styles.proofPreview} loading="lazy" onError={() => setFailed(true)} />
      Perbesar bukti
    </button>
    <dialog className={styles.dialog} ref={dialog} aria-label="Bukti pembayaran" onClose={() => setZoom(false)}>
      <div className={styles.actions}>
        <button type="button" onClick={() => dialog.current?.close()}>Tutup</button>
        <button type="button" aria-pressed={zoom} onClick={() => setZoom(!zoom)}>{zoom ? 'Perkecil' : 'Zoom'}</button>
      </div>
      <div className={styles.proofFrame}><img src={src} alt="Bukti pembayaran" className={styles.proofFull} loading="lazy" style={zoom ? { width: 'min(160vw, 100rem)' } : undefined} /></div>
    </dialog>
  </>;
}

export function OrderCard({ order, product, proofSrc, review = false, reload, onReviewed, siteName, loginUrl }: {
  order: Omit<Order, 'proof_path' | 'product_id'>; product: string; proofSrc?: string; review?: boolean; reload: () => void;
  onReviewed: () => void; siteName: string; loginUrl?: string;
}) {
  const [action, setAction] = useState<'approve' | 'reject'>();
  const [reason, setReason] = useState(reasons[0]);
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState<{ status: 'approved' | 'rejected'; notice: string; code?: string; licenseId?: string }>();
  const [error, setError] = useState('');
  async function approveDirectly() {
    if (busy) return;
    setAction(undefined);
    setBusy(true);
    setError('');
    try {
      const { license, emailSent } = await api<{ license: { id?: string; code: string }; emailSent: boolean }>('/api/admin/orders/' + order.id + '/approve', { reference: '' });
      setResult({ status: 'approved', notice: emailSent ? 'Pesanan disetujui. Email dikirim.' : 'Pesanan disetujui. Pengiriman email gagal.', code: license.code, licenseId: license.id });
      onReviewed();
    } catch (problem) {
      setError(message(problem));
    } finally {
      setBusy(false);
    }
  }
  async function resendEmail(licenseId: string) {
    if (busy) return;
    setBusy(true);
    setError('');
    try {
      const { emailSent } = await api<{ emailSent: boolean }>('/api/admin/licenses/' + licenseId + '/resend', {});
      setResult((prev) => prev ? { ...prev, notice: emailSent ? 'Email kode akses berhasil dikirim ulang.' : 'Pengiriman ulang email gagal.' } : prev);
    } catch (problem) {
      setError(message(problem));
    } finally {
      setBusy(false);
    }
  }
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!action || busy) return;
    setBusy(true);
    setError('');
    const form = new FormData(event.currentTarget);
    const url = '/api/admin/orders/' + order.id + '/' + action;
    try {
      if (action === 'approve') {
        const { license, emailSent } = await api<ApprovalResult>(url, { reference: form.get('reference') });
        setResult({ status: 'approved', notice: emailSent ? 'Pesanan disetujui. Email dikirim.' : 'Pesanan disetujui. Pengiriman email gagal.', code: license.code });
      } else {
        const { emailSent } = await api<{ emailSent: boolean }>(url, { reason: reason === 'Lainnya' ? form.get('reason') : reason });
        setResult({ status: 'rejected', notice: emailSent ? 'Pesanan ditolak. Email dikirim.' : 'Pesanan ditolak. Pengiriman email gagal.' });
      }
      onReviewed();
    } catch (problem) {
      setError(message(problem));
    } finally {
      setBusy(false);
    }
  }
  const showActions = review && order.status === 'pending';
  return <article className={styles.card}>
    <div className={styles.heading}>
      <h2>{order.public_id} Â· {order.full_name}</h2>
      <span className={styles.muted}>{statusLabel[result?.status ?? order.status]}</span>
    </div>
    <dl className={styles.facts}>
      <dt>Email</dt><dd>{order.email}</dd>
      <dt>WhatsApp</dt><dd>{order.whatsapp ?? 'â€”'}</dd>
      <dt>Nominal</dt><dd>{formatRupiah(order.amount_idr)}</dd>
      <dt>Produk</dt><dd>{product}</dd>
      <dt>Diterima</dt><dd><time dateTime={order.created_at}>{displayTime(order.created_at)}</time> <span suppressHydrationWarning>({relativeTime(order.created_at)})</span></dd>
      {order.reviewed_at && <><dt>Diproses</dt><dd>{displayTime(order.reviewed_at)}</dd></>}
      {order.reject_reason && <><dt>Alasan</dt><dd>{order.reject_reason}</dd></>}
      {order.transaction_reference && <><dt>Referensi</dt><dd>{order.transaction_reference}</dd></>}
    </dl>
    {proofSrc ? <Proof key={proofSrc} src={proofSrc} reload={reload} /> : <p className={styles.muted}>Bukti pembayaran tidak tersedia.</p>}
    {showActions && !result && <div className={styles.review}>
      <div className={styles.actions}>
        <button type="button" className={styles.approve} disabled={busy} aria-pressed={action === 'approve'} onClick={approveDirectly}>{busy && !action ? 'Memproses...' : 'Setujui'}</button>
        <button type="button" className={styles.reject} disabled={busy} aria-pressed={action === 'reject'} onClick={() => setAction('reject')}>Tolak</button>
      </div>
      {action && <form className={styles.form} method="post" onSubmit={submit} key={action}>
        {action === 'approve' ? <>
          <p>Cocokkan nominal, waktu, dan referensi dengan riwayat transaksi merchant.</p>
          <label>Referensi transaksi<input name="reference" maxLength={100} required /></label>
          <label className={styles.check}><input type="checkbox" required /> Transaksi sudah dicocokkan</label>
        </> : <>
          <label>Alasan penolakan<select value={reason} onChange={(event) => setReason(event.target.value)}>{reasons.map((option) => <option key={option}>{option}</option>)}</select></label>
          {reason === 'Lainnya' && <label>Jelaskan alasan<textarea name="reason" required maxLength={500} /></label>}
        </>}
        <button disabled={busy} className={action === 'approve' ? styles.approve : styles.reject}>{busy ? 'Memprosesâ€¦' : action === 'approve' ? 'Konfirmasi persetujuan' : 'Konfirmasi penolakan'}</button>
      </form>}
    </div>}
    {error && <p role="alert">{error}</p>}
    {result && <>
      <p role="status">{result.notice}</p>
      {result.code && <CodeActions code={result.code} whatsapp={order.whatsapp} siteName={siteName} loginUrl={loginUrl} />}
        {result.licenseId && <button type="button" disabled={busy} onClick={() => resendEmail(result.licenseId!)}>{busy ? 'Mengirim...' : 'Kirim ulang email'}</button>}
      <button type="button" onClick={reload}>Muat ulang pesanan</button>
    </>}
  </article>;
}

