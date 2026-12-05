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
      console.info('Email simulasi - ' + message.subject);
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
    await transporter.sendMail({
      from: { name: process.env.EMAIL_FROM_NAME || 'Belajar', address: user },
      to: { name: '', address: recipient },
      ...message,
    });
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
  const logo = siteUrl(site, '/admin-assets/icon-192.png');
  login.searchParams.set('email', license.email);
  const instructions = 'Buka halaman masuk, lalu masukkan email pembelian dan kode akses di atas.';
  const devices = 'Kode berlaku untuk satu perangkat. Hubungi admin jika kamu perlu pindah perangkat. Mohon jangan bagikan kode ini.';
  const whatsapp = process.env.OWNER_WHATSAPP?.trim();
  const contact = whatsapp && /^628[0-9]{7,13}$/.test(whatsapp)
    ? 'https://wa.me/' + whatsapp
    : process.env.SMTP_USER ? 'mailto:' + process.env.SMTP_USER.trim() : null;

  const html = `<!DOCTYPE html>
<html lang="id">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"></head>
<body style="margin:0;padding:0;background-color:#f1f5f9;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:#0f172a;">
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background-color:#f1f5f9;padding:32px 16px;">
    <tr>
      <td align="center">
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="max-width:560px;background-color:#ffffff;border-radius:16px;overflow:hidden;border:1px solid #e2e8f0;box-shadow:0 4px 12px rgba(15,23,42,0.05);">
          <!-- Header -->
          <tr>
            <td style="background:linear-gradient(135deg,#059669,#047857);padding:28px 32px;text-align:left;">
              <table role="presentation" cellspacing="0" cellpadding="0">
                <tr>
                  <td style="padding-right:14px;vertical-align:middle;">
                    <img src="${escapeHtml(logo.href)}" alt="${escapeHtml(name)}" width="48" height="48" style="display:block;border-radius:12px;background-color:#ffffff;padding:4px;" />
                  </td>
                  <td style="vertical-align:middle;">
                    <div style="display:inline-block;background-color:rgba(255,255,255,0.2);color:#ffffff;font-size:11px;font-weight:700;letter-spacing:0.8px;padding:3px 9px;border-radius:999px;text-transform:uppercase;margin-bottom:6px;">
                      Akses Aktif
                    </div>
                    <h1 style="margin:0;color:#ffffff;font-size:22px;font-weight:700;line-height:1.2;">
                      ${escapeHtml(name)}
                    </h1>
                  </td>
                </tr>
              </table>
              <p style="margin:6px 0 0;color:#d1fae5;font-size:14px;">
                Pembayaran kamu sudah terverifikasi. Selamat belajar!
              </p>
            </td>
          </tr>

          <!-- Body -->
          <tr>
            <td style="padding:32px;">
              <p style="margin:0 0 12px;font-size:16px;font-weight:600;color:#0f172a;">
                ${escapeHtml(greeting)}
              </p>
              <p style="margin:0 0 24px;font-size:14px;line-height:1.6;color:#475569;">
                Terima kasih sudah bergabung di <strong>${escapeHtml(name)}</strong>. Gunakan kode akses pribadi di bawah ini untuk membuka seluruh rangkuman materi dan bank soal latihan.
              </p>

              <!-- Kode Akses Box -->
              <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="margin-bottom:24px;">
                <tr>
                  <td align="center" style="background-color:#f8fafc;border:2px dashed #10b981;border-radius:12px;padding:20px 16px;">
                    <div style="font-size:11px;font-weight:700;letter-spacing:1px;color:#059669;text-transform:uppercase;margin-bottom:8px;">
                      Kode Akses Kamu
                    </div>
                    <div style="font-family:'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace;font-size:28px;font-weight:800;letter-spacing:3px;color:#0f172a;">
                      ${escapeHtml(license.code)}
                    </div>
                  </td>
                </tr>
              </table>

              <!-- CTA Button -->
              <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="margin-bottom:28px;">
                <tr>
                  <td align="center">
                    <a href="${escapeHtml(login.href)}" style="display:inline-block;background-color:#059669;color:#ffffff;font-size:15px;font-weight:600;text-decoration:none;padding:14px 32px;border-radius:10px;">
                      Masuk ke Portal Belajar &rarr;
                    </a>
                  </td>
                </tr>
              </table>

              <!-- Panduan Singkat -->
              <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background-color:#f8fafc;border-radius:10px;border:1px solid #e2e8f0;margin-bottom:20px;">
                <tr>
                  <td style="padding:16px 20px;">
                    <div style="font-size:13px;font-weight:700;color:#0f172a;margin-bottom:8px;">
                      Cara Menggunakan Kode Akses:
                    </div>
                    <ol style="margin:0;padding-left:18px;font-size:13px;line-height:1.65;color:#475569;">
                      <li>Klik tombol <strong>Masuk ke Portal Belajar</strong> di atas.</li>
                      <li>Pastikan email yang terisi adalah <strong>${escapeHtml(license.email)}</strong>.</li>
                      <li>Salin dan tempel kode akses di atas, lalu mulai belajar.</li>
                    </ol>
                  </td>
                </tr>
              </table>

              <!-- Catatan Perangkat -->
              <p style="margin:0;font-size:12px;line-height:1.6;color:#64748b;">
                <strong>Catatan Keamanan:</strong> ${escapeHtml(devices)}
              </p>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="background-color:#f8fafc;border-top:1px solid #e2e8f0;padding:20px 32px;text-align:center;">
              ${contact ? `<p style="margin:0 0 8px;font-size:13px;color:#475569;">Butuh bantuan atau mau pindah perangkat? <a href="${escapeHtml(contact)}" style="color:#059669;font-weight:600;text-decoration:none;">Hubungi Admin</a></p>` : ''}
              <p style="margin:0;font-size:11px;color:#94a3b8;">
                Email ini dikirim otomatis oleh sistem ${escapeHtml(name)}.
              </p>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>`;

  return {
    subject: 'Kode Akses ' + name + ' kamu: ' + license.code,
    text: [greeting, 'Kode akses kamu: ' + license.code, 'Masuk sekarang: ' + login.href, instructions, devices,
      ...(contact ? ['Hubungi admin: ' + contact] : [])].join('\n\n'),
    html,
  };
}

export function rejectionEmail(site: Site, order: { public_id: string; full_name: string }, reason: string): Message {
  const name = SITES[site].name;
  const buy = siteUrl(site, '/beli');
  const logo = siteUrl(site, '/admin-assets/icon-192.png');
  const greeting = 'Halo ' + order.full_name + ',';
  const status = 'Pesanan ' + order.public_id + ' belum dapat kami setujui karena alasan berikut:';

  const html = `<!DOCTYPE html>
<html lang="id">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"></head>
<body style="margin:0;padding:0;background-color:#f1f5f9;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:#0f172a;">
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background-color:#f1f5f9;padding:32px 16px;">
    <tr>
      <td align="center">
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="max-width:560px;background-color:#ffffff;border-radius:16px;overflow:hidden;border:1px solid #e2e8f0;">
          <tr>
            <td style="background-color:#be123c;padding:24px 32px;">
              <div style="display:inline-block;background-color:rgba(255,255,255,0.2);color:#ffffff;font-size:11px;font-weight:700;letter-spacing:0.8px;padding:4px 10px;border-radius:999px;text-transform:uppercase;margin-bottom:8px;">
                Perlu Tindak Lanjut
              </div>
              <h1 style="margin:0;color:#ffffff;font-size:20px;font-weight:700;">
                ${escapeHtml(name)}
              </h1>
            </td>
          </tr>
          <tr>
            <td style="padding:32px;">
              <p style="margin:0 0 12px;font-size:16px;font-weight:600;color:#0f172a;">${escapeHtml(greeting)}</p>
              <p style="margin:0 0 16px;font-size:14px;line-height:1.6;color:#475569;">${escapeHtml(status)}</p>
              <div style="background-color:#fff1f2;border-left:4px solid #e11d48;padding:14px 16px;border-radius:6px;margin-bottom:24px;font-size:14px;color:#881337;">
                ${escapeHtml(reason)}
              </div>
              <table role="presentation" width="100%" cellspacing="0" cellpadding="0">
                <tr>
                  <td align="center">
                    <a href="${escapeHtml(buy.href)}" style="display:inline-block;background-color:#0f172a;color:#ffffff;font-size:14px;font-weight:600;text-decoration:none;padding:12px 28px;border-radius:10px;">
                      Kirim Ulang Bukti Pembayaran
                    </a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
          <tr>
            <td style="background-color:#f8fafc;border-top:1px solid #e2e8f0;padding:16px 32px;text-align:center;">
              <p style="margin:0;font-size:11px;color:#94a3b8;">
                Email ini dikirim otomatis oleh sistem ${escapeHtml(name)}.
              </p>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>`;

  return {
    subject: 'Pesanan ' + order.public_id + ' ditolak - ' + name,
    text: [greeting, status, reason, 'Beli lagi: ' + buy.href].join('\n\n'),
    html,
  };
}

