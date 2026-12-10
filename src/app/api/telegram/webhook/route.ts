import { timingSafeEqual } from 'node:crypto';
import { NextResponse } from 'next/server';
import { query, type Order } from '@/lib/server/db';
import { approveOrder, fulfillmentProduct, rejectOrder, reviewOrder, revokeLicense, sendLicense } from '@/lib/server/fulfillment';
import { HttpError } from '@/lib/server/http';
import { orderLicense } from '@/lib/server/orders';
import { buildApprovedButtons } from '@/lib/server/telegram';

export const runtime = 'nodejs';

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

async function tg(token: string, method: string, payload: Record<string, unknown>) {
  await fetch(`https://api.telegram.org/bot${token}/${method}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    signal: AbortSignal.timeout(5000),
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

async function syncProcessedOrderMessage(
  token: string,
  chatId: string,
  messageId: number,
  isPhoto: boolean,
  cbId: string,
  orderId: string,
  action: 'approve' | 'reject',
  siteUrl?: string,
) {
  const [order] = await query<Order[]>('orders', { id: 'eq.' + orderId, limit: '1' });
  if (!order) {
    await tg(token, 'answerCallbackQuery', { callback_query_id: cbId, text: 'Pesanan tidak ditemukan.', show_alert: true });
    return;
  }

  if (order.status === 'approved') {
    const license = await orderLicense(order);
    const isAuto = Boolean(order.transaction_reference?.startsWith('AUTO-'));
    const alertText = action === 'reject'
      ? (isAuto ? 'Pesanan sudah di-AUTO-ACC. Gunakan tombol Cabut Lisensi.' : 'Pesanan sudah disetujui. Gunakan tombol Cabut Lisensi.')
      : (isAuto ? 'Pesanan sudah di-AUTO-ACC sebelumnya.' : 'Pesanan sudah disetujui sebelumnya.');
    await tg(token, 'answerCallbackQuery', {
      callback_query_id: cbId,
      text: alertText,
      ...(action === 'reject' ? { show_alert: true } : {}),
    });

    const lines = [
      `${isAuto ? '[AUTO-ACC 1 MENIT]' : 'DISETUJUI'} - ${order.public_id}`,
      `Nama: ${order.full_name}`,
      ...(license ? [`Kode Akses: ${license.code}`] : []),
      ...(license?.status === 'revoked' ? ['', '[STATUS: LISENSI DICABUT]'] : []),
    ];
    const replyMarkup = license && license.status === 'active'
      ? { inline_keyboard: buildApprovedButtons(order, license, siteUrl) }
      : { inline_keyboard: [] };
    await updateMessage(token, chatId, messageId, isPhoto, lines.join('\n'), replyMarkup);
    return;
  }

  if (order.status === 'rejected') {
    await tg(token, 'answerCallbackQuery', { callback_query_id: cbId, text: 'Pesanan sudah ditolak sebelumnya.' });
    await updateMessage(
      token,
      chatId,
      messageId,
      isPhoto,
      `DITOLAK - ${order.public_id}\nNama: ${order.full_name}`,
      { inline_keyboard: [] },
    );
  }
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

  if (!targetId || !UUID_RE.test(targetId)) {
    await tg(token, 'answerCallbackQuery', { callback_query_id: cb.id, text: 'ID pesanan/lisensi tidak valid.', show_alert: true });
    return NextResponse.json({ ok: true });
  }

  try {
    if (action === 'approve') {
      let order: Order;
      try {
        order = await reviewOrder(targetId);
      } catch (err) {
        if (err instanceof HttpError && err.status === 409) {
          await syncProcessedOrderMessage(token, chatId, messageId, isPhoto, cb.id, targetId, 'approve', siteUrl);
          return NextResponse.json({ ok: true });
        }
        throw err;
      }

      const product = await fulfillmentProduct(order.product_id);
      let license;
      try {
        license = await approveOrder(order, product, 'TG-' + order.public_id);
      } catch (err) {
        if (err instanceof HttpError && err.status === 409) {
          await syncProcessedOrderMessage(token, chatId, messageId, isPhoto, cb.id, targetId, 'approve', siteUrl);
          return NextResponse.json({ ok: true });
        }
        throw err;
      }

      const emailSent = await sendLicense(license, product.site);
      const buttons = buildApprovedButtons(order, license, siteUrl);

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
    } else if (action === 'reject') {
      let order: Order;
      try {
        order = await reviewOrder(targetId);
      } catch (err) {
        if (err instanceof HttpError && err.status === 409) {
          await syncProcessedOrderMessage(token, chatId, messageId, isPhoto, cb.id, targetId, 'reject', siteUrl);
          return NextResponse.json({ ok: true });
        }
        throw err;
      }

      const product = await fulfillmentProduct(order.product_id);
      try {
        await rejectOrder(order, product.site, 'Pembayaran belum dapat diverifikasi.');
      } catch (err) {
        if (err instanceof HttpError && err.status === 409) {
          await syncProcessedOrderMessage(token, chatId, messageId, isPhoto, cb.id, targetId, 'reject', siteUrl);
          return NextResponse.json({ ok: true });
        }
        throw err;
      }

      await tg(token, 'answerCallbackQuery', { callback_query_id: cb.id, text: 'Pesanan ditolak.' });
      await updateMessage(
        token,
        chatId,
        messageId,
        isPhoto,
        `DITOLAK - ${order.public_id}\nNama: ${order.full_name}`,
        { inline_keyboard: [] },
      );
    } else if (action === 'revoke') {
      await revokeLicense(targetId);

      await tg(token, 'answerCallbackQuery', { callback_query_id: cb.id, text: 'Lisensi dicabut!' });
      const nextText = currentText.includes('[STATUS: LISENSI DICABUT]')
        ? currentText
        : `${currentText}\n\n[STATUS: LISENSI DICABUT]`;
      await updateMessage(
        token,
        chatId,
        messageId,
        isPhoto,
        nextText,
        { inline_keyboard: [] },
      );
    }
  } catch (err) {
    const detail = err instanceof Error ? `${err.name}: ${err.message}` : String(err);
    console.error('Webhook Telegram gagal memproses.', detail);
    const msg = err instanceof Error ? err.message : 'Gagal memproses.';
    await tg(token, 'answerCallbackQuery', { callback_query_id: cb.id, text: msg, show_alert: true });
  }

  return NextResponse.json({ ok: true });
}
