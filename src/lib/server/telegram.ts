import 'server-only';
import { formatRupiah } from '@/config/sites';

export function buildApprovedButtons(
  order: { full_name: string; whatsapp: string | null },
  license: { id: string; code: string },
  siteUrl?: string,
) {
  const loginUrl = siteUrl ? new URL('/masuk', siteUrl).href : '';
  const isWa = order.whatsapp && /^628[0-9]{7,13}$/.test(order.whatsapp);
  const buttons: Array<Array<Record<string, string>>> = [];

  if (isWa && order.whatsapp) {
    const waText = encodeURIComponent(
      `Halo ${order.full_name}, pembayaran kamu sudah disetujui.\n\nKode akses: ${license.code}` +
      (loginUrl ? `\nMasuk di: ${loginUrl}` : ''),
    );
    buttons.push([{ text: 'Kirim via WhatsApp', url: `https://wa.me/${order.whatsapp}?text=${waText}` }]);
  }
  buttons.push([{ text: 'Cabut Lisensi', callback_data: 'revoke:' + license.id }]);
  return buttons;
}

export async function notifyAutoApproved(
  order: {
    public_id: string;
    full_name: string;
    email: string;
    whatsapp: string | null;
    amount_idr: number;
  },
  license: { id: string; code: string },
  emailSent: boolean,
) {
  const token = process.env.TELEGRAM_BOT_TOKEN;
  const chatId = process.env.TELEGRAM_CHAT_ID;
  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL;
  if (!token || !chatId) return;

  const text = [
    `[AUTO-ACC 1 MENIT] - ${order.public_id}`,
    `Nama: ${order.full_name}`,
    `Email: ${order.email}`,
    `Nominal: ${formatRupiah(order.amount_idr)}`,
    `Kode Akses: ${license.code}`,
    `Email: ${emailSent ? 'Terkirim' : 'Gagal (kirim manual/ulang)'}`,
  ].join('\n');

  try {
    const response = await fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      signal: AbortSignal.timeout(5000),
      body: JSON.stringify({
        chat_id: chatId,
        text,
        reply_markup: { inline_keyboard: buildApprovedButtons(order, license, siteUrl) },
      }),
    });
    if (!response.ok) throw new Error('Telegram gagal');
  } catch {
    console.error('Notifikasi Telegram auto-ACC gagal.');
  }
}

export async function notifyOrder(
  publicId: string,
  amount: number,
  orderId?: string,
  fullName?: string,
  proof?: Buffer | Uint8Array,
) {
  const token = process.env.TELEGRAM_BOT_TOKEN;
  const chatId = process.env.TELEGRAM_CHAT_ID;
  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL;
  if (!token || !chatId || !siteUrl) return;

  const caption = [
    'Pesanan baru ' + publicId,
    ...(fullName ? ['Nama: ' + fullName] : []),
    'Nominal: ' + formatRupiah(amount),
    'Admin: ' + new URL('/admin', siteUrl).href,
  ].join('\n');

  const replyMarkup = orderId
    ? {
        inline_keyboard: [[
          { text: 'Setujui', callback_data: 'approve:' + orderId },
          { text: 'Tolak', callback_data: 'reject:' + orderId },
        ]],
      }
    : undefined;

  if (proof) {
    try {
      const form = new FormData();
      form.append('chat_id', chatId);
      form.append('caption', caption);
      if (replyMarkup) form.append('reply_markup', JSON.stringify(replyMarkup));
      form.append('photo', new Blob([new Uint8Array(proof)], { type: 'image/webp' }), publicId + '.webp');

      const photoRes = await fetch('https://api.telegram.org/bot' + token + '/sendPhoto', {
        method: 'POST',
        signal: AbortSignal.timeout(8000),
        body: form,
      });
      if (photoRes.ok) return;
    } catch {
      // Lanjut fallback ke sendMessage agar notifikasi tetap masuk
    }
  }

  try {
    const response = await fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      signal: AbortSignal.timeout(5000),
      body: JSON.stringify({
        chat_id: chatId,
        text: caption,
        ...(replyMarkup ? { reply_markup: replyMarkup } : {}),
      }),
    });
    if (!response.ok) throw new Error('Telegram gagal');
  } catch {
    console.error('Notifikasi Telegram pesanan gagal.');
  }
}
