'use client';

import Link, { useLinkStatus } from 'next/link';
import { useEffect, useRef, useState, useTransition, type FormEvent } from 'react';
import { z } from 'zod';
import { buyerDetails, readBuyerDetails, type BuyerField } from '@/lib/buyer-details';
import { ApiError, api, message } from './api';
import styles from './commerce.module.css';

type Receipt = { publicId: string; email: string };
const maxBytes = 5 * 1024 * 1024;

function Spinner() {
  return (
    <svg className={styles.spinner} viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false">
      <circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" strokeWidth="3" opacity="0.25" />
      <path d="M21 12a9 9 0 0 0-9-9" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" />
    </svg>
  );
}

function PendingLinkLabel({ children, pendingLabel }: { children: string; pendingLabel: string }) {
  const { pending } = useLinkStatus();
  return pending ? <><Spinner /> {pendingLabel}</> : <>{children}</>;
}

async function compress(file: File): Promise<Blob> {
  if (file.size === 0 || file.size > maxBytes) throw new Error('Pilih gambar berukuran maksimal 5 MB.');
  if (!/\.(jpe?g|png|webp|heic)$/i.test(file.name)) throw new Error('Pilih gambar JPG, PNG, WebP, atau HEIC.');
  const image = await createImageBitmap(file).catch(() => {
    throw new Error('Gambar tidak bisa dibuka di browser ini. Pilih JPG atau PNG dan coba lagi.');
  });
  try {
    const scale = Math.min(1, 1600 / Math.max(image.width, image.height));
    const canvas = document.createElement('canvas');
    canvas.width = Math.max(1, Math.round(image.width * scale));
    canvas.height = Math.max(1, Math.round(image.height * scale));
    const context = canvas.getContext('2d');
    if (!context) throw new Error('Browser tidak dapat memproses gambar.');
    context.drawImage(image, 0, 0, canvas.width, canvas.height);
    const result = await new Promise<Blob | null>((resolve) => canvas.toBlob(resolve, 'image/webp', .85));
    if (!result || result.type !== 'image/webp' || result.size > maxBytes) {
      throw new Error('Gambar tidak bisa dikompres ke WebP. Coba browser lain atau pilih gambar yang lebih kecil.');
    }
    return result;
  } finally {
    image.close();
  }
}

export function BuyForm({ price, qris, testMode }: {
  price: string; qris?: { recipient: string; image: string }; testMode: boolean;
}) {
  const [step, setStep] = useState(0);
  const [details, setDetails] = useState({ fullName: '', email: '', whatsapp: '', website: '', terms: false });
  const [proof, setProof] = useState<Blob>();
  const [preview, setPreview] = useState('');
  const [processing, setProcessing] = useState(false);
  const [sending, setSending] = useState(false);
  const [receipt, setReceipt] = useState<Receipt>();
  const [error, setError] = useState('');
  const [fieldErrors, setFieldErrors] = useState<Partial<Record<BuyerField, string[]>>>({});
  const key = useRef<string | undefined>(undefined);
  const selection = useRef(0);
  const heading = useRef<HTMLHeadingElement>(null);
  const [isAdvancing, startAdvance] = useTransition();
  const [pendingStep, setPendingStep] = useState<number | null>(null);

  useEffect(() => {
    if (!proof) { setPreview(''); return; }
    const url = URL.createObjectURL(proof);
    setPreview(url);
    return () => URL.revokeObjectURL(url);
  }, [proof]);

  useEffect(() => { if (step > 0 || receipt) heading.current?.focus(); }, [step, receipt]);

  function advance(next: number) {
    setPendingStep(next);
    startAdvance(() => {
      setError('');
      setStep(next);
      setPendingStep(null);
    });
  }

  function stepButton(next: number, label: string, primary = false) {
    const pending = isAdvancing && pendingStep === next;
    return (
      <button
        type="button"
        className={primary ? 'action primary' : 'action'}
        disabled={isAdvancing}
        aria-busy={pending || undefined}
        onClick={() => advance(next)}
      >
        {pending ? <><Spinner /> Membuka…</> : label}
      </button>
    );
  }

  function continueToPayment(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const values = readBuyerDetails(form);
    const website = String(form.get('website') ?? '');
    const parsed = buyerDetails.safeParse(values);
    if (!parsed.success) {
      setDetails({
        fullName: String(values.fullName ?? ''), email: String(values.email ?? ''),
        whatsapp: String(values.whatsapp ?? ''), terms: values.terms === 'true', website,
      });
      setFieldErrors(z.flattenError(parsed.error).fieldErrors);
      return;
    }
    setDetails({ ...parsed.data, whatsapp: parsed.data.whatsapp ?? '', terms: true, website });
    setFieldErrors({});
    advance(proof ? 2 : 1);
  }

  function updateField<Field extends BuyerField>(field: Field, value: typeof details[Field]) {
    setDetails((current) => ({ ...current, [field]: value }));
    setFieldErrors((current) => ({ ...current, [field]: undefined }));
  }

  function fieldMessage(field: BuyerField) {
    const issue = fieldErrors[field]?.[0];
    return issue && <small className={styles.error} id={`buyer-${field}-error`} role="alert">{issue}</small>;
  }

  function fieldAttributes(field: BuyerField) {
    const invalid = Boolean(fieldErrors[field]?.length);
    return {
      name: field,
      'aria-invalid': invalid || undefined,
      'aria-describedby': invalid ? `buyer-${field}-error` : undefined,
    };
  }

  async function select(file?: File) {
    const attempt = ++selection.current;
    setProof(undefined);
    setError('');
    setProcessing(Boolean(file));
    if (!file) return;
    try {
      const result = await compress(file);
      if (selection.current === attempt) setProof(result);
    } catch (error) {
      if (selection.current === attempt) setError(message(error));
    } finally {
      if (selection.current === attempt) setProcessing(false);
    }
  }

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!proof || sending || processing) return;
    setSending(true);
    setError('');
    try {
      key.current ??= crypto.randomUUID();
      const form = new FormData();
      form.append('fullName', details.fullName);
      form.append('email', details.email);
      form.append('terms', String(details.terms));
      if (details.whatsapp) form.append('whatsapp', details.whatsapp);
      if (details.website) form.append('website', details.website);
      form.append('idempotencyKey', key.current);
      form.append('proof', proof, 'bukti.webp');
      setReceipt(await api<Receipt>('/api/orders', form));
      setProof(undefined);
    } catch (error) {
      if (error instanceof ApiError && error.fields && Object.keys(buyerDetails.shape).some((field) => error.fields?.[field]?.length)) {
        setFieldErrors(error.fields);
        advance(0);
      } else {
        setError(message(error));
      }
    }
    finally { setSending(false); }
  }

  if (receipt) return <section className={styles.panel}>
    <h2 tabIndex={-1} ref={heading}>Pesanan diterima</h2>
    <p className={styles.code}>{receipt.publicId}</p>
    <p>Kode akses dikirim ke <strong>{receipt.email}</strong> maksimal 1×24 jam setelah pengajuan. Periksa folder Spam atau Promosi.</p>
    <Link className="action primary" href={`/status?order=${encodeURIComponent(receipt.publicId)}`}><PendingLinkLabel pendingLabel="Membuka status…">Cek status pesanan</PendingLinkLabel></Link>
  </section>;

  return <div className={styles.stack}>
    {testMode && <p className={styles.notice}>Mode uji. Gunakan gambar contoh pada langkah unggah dan lewati pembayaran.</p>}
    {!testMode && !qris && <p className={styles.notice}>Pembelian belum tersedia karena QRIS belum siap. Jika sudah mengirim pesanan, buka <Link href="/status">status pesanan</Link>.</p>}
    <ol className={styles.steps} aria-label="Langkah pembelian">
      {['Data pembeli', 'Pembayaran', 'Unggah bukti'].map((name, i) =>
        <li key={name} aria-current={i === step ? 'step' : undefined}>{i + 1}. {name}</li>)}
    </ol>
    {step === 0 && <form className={`${styles.panel} ${styles.stack}`} noValidate onSubmit={continueToPayment}>
      <h2>Data pembeli</h2>
      <label>Nama lengkap<input {...fieldAttributes('fullName')} autoComplete="name" maxLength={100} value={details.fullName} onChange={(event) => updateField('fullName', event.target.value)} required />{fieldMessage('fullName')}</label>
      <label>Email<input {...fieldAttributes('email')} type="email" autoComplete="email" maxLength={254} value={details.email} onChange={(event) => updateField('email', event.target.value)} required />{fieldMessage('email')}</label>
      {details.email && <p className={styles.notice}>Pastikan email benar <strong>{details.email}</strong></p>}
      <label>Nomor WhatsApp (opsional)<input {...fieldAttributes('whatsapp')} type="tel" autoComplete="tel" placeholder="081234567890" value={details.whatsapp} onChange={(event) => updateField('whatsapp', event.target.value)} /><small>Awali dengan 08, +628, atau 628. Digunakan bila pengiriman email gagal.</small>{fieldMessage('whatsapp')}</label>
      <input type="hidden" name="website" value={details.website} />
      <label className={styles.check}><input {...fieldAttributes('terms')} type="checkbox" value="true" required checked={details.terms} onChange={(event) => updateField('terms', event.target.checked)} /><span>Saya setuju dengan <Link href="/ketentuan" target="_blank">Ketentuan</Link>.</span></label>
      {fieldMessage('terms')}
      <button type="submit" className="action primary" disabled={(!qris && !testMode) || isAdvancing} aria-busy={isAdvancing || undefined}>{isAdvancing ? <><Spinner /> Memproses…</> : proof ? 'Lanjut ke unggah' : 'Lanjut ke pembayaran'}</button>
    </form>}
    {step === 1 && <section className={styles.panel}>
      <h2 tabIndex={-1} ref={heading}>Pembayaran QRIS</h2>
      <p className={styles.price}>{price}</p>
      {qris && !testMode && <>
        <p>Penerima <strong>{qris.recipient}</strong></p>
        <a href={qris.image} target="_blank" rel="noopener" aria-label="Perbesar gambar QRIS">
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img className={styles.qris} src={qris.image} alt={`QRIS untuk ${qris.recipient}`} />
        </a>
        <div className={styles.row}><a className="action" href={qris.image} target="_blank" rel="noopener">Perbesar QRIS</a><a className="action" href={qris.image} download>Simpan QRIS</a></div>
        <ol className={styles.numbered}>
          <li>Buka aplikasi e-wallet atau m-banking dan scan atau impor QRIS.</li>
          <li>Pastikan nama penerima cocok. Ketik nominal <strong>{price}</strong>, lalu bayar.</li>
          <li>Simpan tangkapan layar transaksi berhasil dengan nominal, waktu, dan referensi transaksi terlihat.</li>
        </ol>
      </>}
      <div className={styles.row}>{stepButton(0, 'Kembali')}{stepButton(2, testMode ? 'Lanjut ke unggah' : 'Saya sudah bayar', true)}</div>
    </section>}
    {step === 2 && <form className={`${styles.panel} ${styles.stack}`} onSubmit={submit}>
      <h2 tabIndex={-1} ref={heading}>Unggah bukti pembayaran</h2>
      <p>Kode akses akan dikirim ke <strong>{details.email}</strong> setelah pesanan disetujui.</p>
      <label>Gambar bukti pembayaran<input type="file" accept=".jpg,.jpeg,.png,.webp,.heic,image/jpeg,image/png,image/webp,image/heic" onChange={(event) => void select(event.target.files?.[0])} disabled={sending || processing} aria-busy={processing || undefined} /><small>JPG, PNG, WebP, atau HEIC. Maksimal 5 MB.</small></label>
      {processing && <p role="status"><Spinner /> Memproses gambar…</p>}
      {/* eslint-disable-next-line @next/next/no-img-element */}
      {proof && preview && <img className={styles.proof} src={preview} alt="Pratinjau bukti pembayaran" />}
      {error && <p className={styles.error} role="alert">{error}</p>}
      <div className={styles.row}><button type="button" className="action" disabled={sending || isAdvancing} aria-busy={(isAdvancing && pendingStep === 1) || undefined} onClick={() => advance(1)}>{isAdvancing && pendingStep === 1 ? <><Spinner /> Membuka…</> : 'Kembali'}</button><button className="action primary" disabled={!proof || sending || processing} aria-busy={sending || processing || undefined}>{sending ? <><Spinner /> Mengirim…</> : processing ? <><Spinner /> Memproses…</> : 'Kirim bukti pembayaran'}</button></div>
    </form>}
    <Link className="action" href="/status"><PendingLinkLabel pendingLabel="Membuka status…">Sudah mengirim bukti? Cek status pesanan</PendingLinkLabel></Link>
  </div>;
}
