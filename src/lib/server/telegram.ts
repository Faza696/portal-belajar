import 'server-only';
import { formatRupiah } from '@/config/sites';

export async function notifyOrder(publicId: string, amount: number, orderId?: string, fullName?: string) {
  const token = process.env.TELEGRAM_BOT_TOKEN;
  const chatId = process.env.TELEGRAM_CHAT_ID;
  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL;
  if (!token || !chatId || !siteUrl) return;
  try {
    const lines = [
      'Pesanan baru ' + publicId,
      ...(fullName ? ['Nama: ' + fullName] : []),
      'Nominal: ' + formatRupiah(amount),
      'Admin: ' + new URL('/admin', siteUrl).href,
    ];
    const body: Record<string, unknown> = {
      chat_id: chatId,
      text: lines.join('\n'),
    };
    if (orderId) {
      body.reply_markup = {
        inline_keyboard: [[
          { text: 'Setujui', callback_data: 'approve:' + orderId },
          { text: 'Tolak', callback_data: 'reject:' + orderId },
        ]],
      };
    }
    const response = await fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      signal: AbortSignal.timeout(5000),
      body: JSON.stringify(body),
    });
    if (!response.ok) throw new Error('Telegram gagal');
  } catch {
    console.error('Notifikasi Telegram pesanan gagal.');
  }
}
