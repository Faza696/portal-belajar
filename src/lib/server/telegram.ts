import 'server-only';
import { formatRupiah } from '@/config/sites';

export async function notifyOrder(publicId: string, amount: number) {
  const token = process.env.TELEGRAM_BOT_TOKEN;
  const chatId = process.env.TELEGRAM_CHAT_ID;
  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL;
  if (!token || !chatId || !siteUrl) return;
  try {
    const response = await fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, signal: AbortSignal.timeout(5000),
      body: JSON.stringify({
        chat_id: chatId, text: ['Pesanan baru ' + publicId, formatRupiah(amount), 'Buka: ' + new URL('/admin', siteUrl)].join('\n'),
      }),
    });
    if (!response.ok) throw new Error('Telegram gagal');
  } catch {
    console.error('Notifikasi Telegram pesanan gagal.');
  }
}

