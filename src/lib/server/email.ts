import 'server-only';
import nodemailer from 'nodemailer';
import { SITE, SITES } from '@/config/sites';

type Site = keyof typeof SITES;
type Message = { subject: string; text: string; html: string };

function siteUrl(site: Site, path: string) {
  const configured = site === 'statistika' ? process.env.NEXT_PUBLIC_STATISTIKA_URL : process.env.NEXT_PUBLIC_UMUM_URL;
  const base = (site === SITE ? process.env.NEXT_PUBLIC_SITE_URL : undefined) || configured;
  if (!base) throw new Error('URL situs tujuan belum dikonfigurasi');
  const url = new URL(path, base);
  if (!['https:', 'http:'].includes(url.protocol)) throw new Error('URL situs tujuan tidak valid');
  return url;
}

function escapeHtml(value: string) {
  return value.replace(/[&<>"']/g, (character) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
  })[character] ?? character);
}

export async function deliverEmail(recipient: string, template: () => Message) {
  try {
    const message = template();
    if (process.env.EMAIL_MODE === 'log') {
      console.info('Email simulasi · ' + message.subject);
      return true;
    }
    const user = process.env.SMTP_USER?.trim();
    const pass = process.env.SMTP_PASS?.replace(/\s+/g, '');
    if (process.env.EMAIL_MODE !== 'smtp' || !user || !pass) throw new Error('SMTP belum dikonfigurasi');
    const port = Number(process.env.SMTP_PORT || '465');
    const transporter = nodemailer.createTransport({
      host: process.env.SMTP_HOST || 'smtp.gmail.com',
      port,
      secure: port === 465,
      requireTLS: port !== 465,
      auth: { user, pass },
      connectionTimeout: 5000,
      greetingTimeout: 5000,
      socketTimeout: 10000,
    });
    await transporter.sendMail({ from: { name: process.env.EMAIL_FROM_NAME || 'Belajar', address: user }, to: { name: '', address: recipient }, ...message });
    return true;
  } catch {
    console.error('Pengiriman email gagal.');
    return false;
  }
}

export function accessEmail(site: Site, license: {
  full_name?: string | null; email: string; code: string;
}): Message {
  const name = SITES[site].name;
  const greeting = license.full_name ? 'Halo ' + license.full_name + ',' : 'Halo,';
  const login = siteUrl(site, '/masuk');
  login.searchParams.set('email', license.email);
  const instructions = 'Buka halaman masuk, lalu masukkan email pembelian dan kode akses di atas.';
  const devices = 'Kode berlaku untuk satu perangkat. Hubungi admin jika kamu perlu pindah perangkat. Mohon jangan bagikan kode ini.';
  const whatsapp = process.env.OWNER_WHATSAPP?.trim();
  const contact = whatsapp && /^628[0-9]{7,13}$/.test(whatsapp)
    ? 'https://wa.me/' + whatsapp
    : process.env.SMTP_USER ? 'mailto:' + process.env.SMTP_USER.trim() : null;
  return {
    subject: 'Kode Akses ' + name + ' kamu: ' + license.code,
    text: [greeting, 'Kode akses kamu: ' + license.code, 'Masuk sekarang: ' + login.href, instructions, devices,
      ...(contact ? ['Hubungi admin: ' + contact] : [])].join('\n\n'),
    html: '<p>' + escapeHtml(greeting) + '</p><p>Kode akses kamu</p>' +
      '<p style="display:inline-block;background:#eef2ff;padding:14px 18px;border-radius:8px;font-size:24px"><strong>' +
      escapeHtml(license.code) + '</strong></p><p><a style="display:inline-block;background:#1e3a8a;color:#fff;padding:10px 16px;border-radius:6px" href="' +
      escapeHtml(login.href) + '">Masuk sekarang</a></p><p>' + instructions + '</p><p>' + devices + '</p>' +
      (contact ? '<p><a href="' + escapeHtml(contact) + '">Hubungi admin</a></p>' : ''),
  };
}

export function rejectionEmail(site: Site, order: { public_id: string; full_name: string }, reason: string): Message {
  const buy = siteUrl(site, '/beli');
  const greeting = 'Halo ' + order.full_name + ',';
  const status = 'Pesanan ' + order.public_id + ' ditolak karena alasan berikut.';
  return {
    subject: 'Pesanan ' + order.public_id + ' ditolak · ' + SITES[site].name,
    text: [greeting, status, reason, 'Beli lagi: ' + buy.href].join('\n\n'),
    html: '<p>' + escapeHtml(greeting) + '</p><p>' + escapeHtml(status) + '</p><p>' + escapeHtml(reason) +
      '</p><p><a href="' + escapeHtml(buy.href) + '">Beli lagi</a></p>',
  };
}
