'use client';

import { useState, type FormEvent } from 'react';
import { api, displayTime, message } from '@/components/commerce/api';
import type { SITES } from '@/config/sites';
import type { Device, License } from '@/lib/server/db';
import { CodeActions } from './Orders';
import styles from './admin.module.css';

export type LicenseView = Omit<License, 'product_id' | 'order_id' | 'device_binding_id'> & { whatsapp?: string | null; devices: Device[] };

export function LicenseCard({ license, reload, siteName, loginUrl }: {
  license: LicenseView; reload: () => void; siteName: string; loginUrl?: string;
}) {
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState('');
  const [error, setError] = useState('');
  async function act(action: string, payload: object, success: string) {
    if (busy) return;
    setBusy(true);
    setNotice('');
    setError('');
    try {
      await api('/api/admin/licenses/' + license.id + '/' + action, payload);
      setNotice(success);
      reload();
    } catch (problem) {
      setError(message(problem));
    } finally {
      setBusy(false);
    }
  }
  function update(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const expiresAt = String(form.get('expiresAt') ?? '');
    void act('update', {
      expiresAt: expiresAt ? new Date(expiresAt + 'T23:59:59.999+07:00').toISOString() : null,
    }, 'Pengaturan lisensi disimpan.');
  }
  const active = license.status === 'active';
  const expired = license.expires_at !== null && Date.parse(license.expires_at) <= Date.now();
  const expiresAt = license.expires_at ? new Intl.DateTimeFormat('sv-SE', { timeZone: 'Asia/Jakarta', dateStyle: 'short' }).format(new Date(license.expires_at)) : '';
  return <article className={styles.card}>
    <div className={styles.heading}>
      <h2>{license.email}</h2>
      <span className={styles.muted}>{active ? expired ? 'Kedaluwarsa' : 'Aktif' : 'Dicabut'}</span>
    </div>
    <dl className={styles.facts}>
      <dt>Perangkat</dt><dd>{license.devices.length} / {license.max_devices}</dd>
      <dt>Email kode</dt><dd>{license.email_sent_at ? displayTime(license.email_sent_at) : 'Belum terkirim'}</dd>
      {license.expires_at && <><dt>Kedaluwarsa</dt><dd>{displayTime(license.expires_at)}</dd></>}
      {license.note && <><dt>Catatan</dt><dd>{license.note}</dd></>}
    </dl>
    <CodeActions code={license.code} whatsapp={license.whatsapp} siteName={siteName} loginUrl={loginUrl} />
    <div className={styles.actions}>
      <button type="button" disabled={busy || !active || expired} onClick={() => act('resend', {}, 'Email kode dikirim ulang.')}>Kirim ulang email</button>
      <button type="button" disabled={busy || !license.devices.length} onClick={() => {
        if (window.confirm('Putuskan akses perangkat terdaftar? Pemilik lisensi bisa masuk lagi untuk mendaftarkan dua perangkat.')) void act('reset-devices', {}, 'Perangkat direset.');
      }}>Reset perangkat</button>
      <button type="button" disabled={busy} onClick={() => {
        if (!active || window.confirm('Cabut akses untuk lisensi ini?')) void act('status', { status: active ? 'revoked' : 'active' }, active ? 'Lisensi dicabut.' : 'Lisensi diaktifkan.');
      }}>{active ? 'Cabut lisensi' : 'Aktifkan lisensi'}</button>
    </div>
    <details>
      <summary>Perangkat terdaftar ({license.devices.length})</summary>
      {license.devices.length ? <ul className={styles.list}>
        {license.devices.map((device) => <li key={device.device_id}>
          <code>{device.device_id}</code>
          <p className={styles.muted}>{device.user_agent ?? 'Informasi browser tidak tersedia'}</p>
          <p>Pertama terlihat {displayTime(device.first_seen)} · Terakhir terlihat {displayTime(device.last_seen)}</p>
        </li>)}
      </ul> : <p>Belum ada perangkat terdaftar.</p>}
    </details>
    <details>
      <summary>Ubah tanggal kedaluwarsa</summary>
      <form key={expiresAt} method="post" onSubmit={update} className={styles.form}>
        <label>Tanggal kedaluwarsa (WIB, kosongkan jika tanpa batas)<input name="expiresAt" type="date" defaultValue={expiresAt} /></label>
        <button type="submit" disabled={busy}>Simpan pengaturan</button>
      </form>
    </details>
    {notice && <p role="status">{notice}</p>}
    {error && <p role="alert">{error}</p>}
  </article>;
}

export function ManualLicense({ site }: { site: keyof typeof SITES }) {
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState<{ code: string; notice: string }>();
  const [error, setError] = useState('');
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy) return;
    const form = event.currentTarget;
    const values = new FormData(form);
    const sendEmail = values.get('sendEmail') === 'on';
    setBusy(true);
    setResult(undefined);
    setError('');
    try {
      const { license, emailSent } = await api<{ license: { code: string }; emailSent: boolean }>('/api/admin/licenses/manual', {
        site,
        name: values.get('name'),
        email: values.get('email'),
        note: values.get('note'),
        sendEmail,
      });
      setResult({
        code: license.code,
        notice: sendEmail ? emailSent ? 'Kode dibuat. Email dikirim.' : 'Kode dibuat. Pengiriman email gagal.' : 'Kode dibuat.',
      });
      form.reset();
    } catch (problem) {
      setError(message(problem));
    } finally {
      setBusy(false);
    }
  }
  return <section className={styles.card}>
    <form className={styles.form} method="post" onSubmit={submit}>
      <label>Nama<input name="name" type="text" maxLength={100} autoComplete="off" required /></label>
      <label>Email<input name="email" type="email" maxLength={254} autoComplete="off" required /></label>
      <label>Catatan<textarea name="note" maxLength={500} /></label>
      <label className={styles.check}><input name="sendEmail" type="checkbox" /> Kirim kode lewat email</label>
      <button className={styles.primary} disabled={busy}>{busy ? 'Membuat…' : 'Buat kode'}</button>
    </form>
    {result && <>
      <p role="status">{result.notice}</p>
      <CodeActions code={result.code} />
    </>}
    {error && <p role="alert">{error}</p>}
  </section>;
}
