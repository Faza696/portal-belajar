import { timingSafeEqual } from 'node:crypto';
import { NextResponse } from 'next/server';
import { approveOrder, fulfillmentProduct, rejectOrder, reviewOrder, revokeLicense, sendLicense } from '@/lib/server/fulfillment';

export const runtime = 'nodejs';

async function tg(token: string, method: string, payload: Record<string, unknown>) {
  await fetch(`https://api.telegram.org/bot${token}/${method}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
}

async function updateMessage(
  token: string,
  chatId: string,
  messageId: number,
  isPhoto: boolean,
  content: string,
  replyMarkup?: Record<string, unknown>,
) {
  const method = isPhoto ? 'editMessageCaption' : 'editMessageText';
  const payload: Record<string, unknown> = {
    chat_id: chatId,
    message_id: messageId,
    ...(isPhoto ? { caption: content } : { text: content }),
    ...(replyMarkup ? { reply_markup: replyMarkup } : {}),
  };
  await tg(token, method, payload);
}

export async function POST(request: Request) {
  const token = process.env.TELEGRAM_BOT_TOKEN;
  const adminChatId = process.env.TELEGRAM_CHAT_ID;
  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL;
  if (!token || !adminChatId) return NextResponse.json({ ok: true });

  // Bila webhook didaftarkan dengan secret_token, verifikasi header rahasia
  // Telegram secara timing-safe. Chat ID saja bukan rahasia yang kuat.
  const webhookSecret = process.env.TELEGRAM_WEBHOOK_SECRET;
  if (webhookSecret) {
    const provided = Buffer.from(request.headers.get('x-telegram-bot-api-secret-token') ?? '');
    const expected = Buffer.from(webhookSecret);
    if (provided.length !== expected.length || !timingSafeEqual(provided, expected)) {
      return NextResponse.json({ ok: true });
    }
  }

  const update = await request.json().catch(() => null);
  const cb = update?.callback_query;
  if (!cb?.data || !cb?.message) return NextResponse.json({ ok: true });

  const chatId = String(cb.message.chat?.id ?? '');
  const fromId = String(cb.from?.id ?? '');
  if (chatId !== String(adminChatId) || fromId !== String(adminChatId)) {
    return NextResponse.json({ ok: true });
  }

  const messageId = cb.message.message_id;
  const isPhoto = Boolean(cb.message.photo);
  const currentText = cb.message.caption ?? cb.message.text ?? '';
  const [action, targetId] = String(cb.data).split(':');

  try {
    if (action === 'approve' && targetId) {
      const order = await reviewOrder(targetId);
      const product = await fulfillmentProduct(order.product_id);
      const license = await approveOrder(order, product, 'TG-' + order.public_id);
      const emailSent = await sendLicense(license, product.site);

      const loginUrl = siteUrl ? new URL('/masuk', siteUrl).href : '';
      const isWa = order.whatsapp && /^628[0-9]{7,13}$/.test(order.whatsapp);
      const buttons: Array<Array<Record<string, string>>> = [];

      if (isWa) {
        const waText = encodeURIComponent(
          `Halo ${order.full_name}, pembayaran kamu sudah disetujui.\n\nKode akses: ${license.code}` +
          (loginUrl ? `\nMasuk di: ${loginUrl}` : '')
        );
        buttons.push([{ text: 'Kirim via WhatsApp', url: `https://wa.me/${order.whatsapp}?text=${waText}` }]);
      }
      buttons.push([{ text: 'Cabut Lisensi', callback_data: 'revoke:' + license.id }]);

      await tg(token, 'answerCallbackQuery', { callback_query_id: cb.id, text: 'Pesanan disetujui!' });
      await updateMessage(
        token,
        chatId,
        messageId,
        isPhoto,
        [
          `DISETUJUI - ${order.public_id}`,
          `Nama: ${order.full_name}`,
          `Kode Akses: ${license.code}`,
          `Email: ${emailSent ? 'Terkirim' : 'Gagal (kirim manual/ulang)'}`,
        ].join('\n'),
        { inline_keyboard: buttons },
      );
    } else if (action === 'reject' && targetId) {
      const order = await reviewOrder(targetId);
      const product = await fulfillmentProduct(order.product_id);
      await rejectOrder(order, product.site, 'Pembayaran belum dapat diverifikasi.');

      await tg(token, 'answerCallbackQuery', { callback_query_id: cb.id, text: 'Pesanan ditolak.' });
      await updateMessage(
        token,
        chatId,
        messageId,
        isPhoto,
        `DITOLAK - ${order.public_id}\nNama: ${order.full_name}`,
      );
    } else if (action === 'revoke' && targetId) {
      await revokeLicense(targetId);

      await tg(token, 'answerCallbackQuery', { callback_query_id: cb.id, text: 'Lisensi dicabut!' });
      await updateMessage(
        token,
        chatId,
        messageId,
        isPhoto,
        `${currentText}\n\n[STATUS: LISENSI DICABUT]`,
      );
    }
  } catch (err) {
    const msg = err instanceof Error ? err.message : 'Gagal memproses.';
    await tg(token, 'answerCallbackQuery', { callback_query_id: cb.id, text: msg, show_alert: true });
  }

  return NextResponse.json({ ok: true });
}
