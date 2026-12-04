import { z } from 'zod';

export const email = z.string({ error: 'Masukkan alamat email yang valid.' }).trim()
  .max(254, 'Email maksimal 254 karakter.')
  .pipe(z.email({ error: 'Masukkan alamat email yang valid.' }))
  .transform((value) => value.toLowerCase());

export const fullName = z.string({ error: 'Isi nama lengkap.' }).trim()
  .min(1, 'Isi nama lengkap.')
  .max(100, 'Nama lengkap maksimal 100 karakter.');

const whatsappError = 'Masukkan nomor WhatsApp yang diawali 08, +628, atau 628.';
export const whatsapp = z.preprocess((value) => {
  if (typeof value !== 'string') return value ?? undefined;
  const compact = value.replace(/\s/g, '');
  if (!compact) return undefined;
  return compact.replace(/^0(?=8)/, '62').replace(/^\+(?=628)/, '');
}, z.string({ error: whatsappError }).regex(/^628[0-9]{7,13}$/, whatsappError).optional());

export const buyerDetails = z.object({
  fullName,
  email,
  whatsapp,
  terms: z.literal('true', { error: 'Setujui Ketentuan untuk melanjutkan.' }),
});

export const orderDetails = buyerDetails.extend({
  idempotencyKey: z.uuid({ error: 'Sesi pengajuan tidak valid. Muat ulang halaman dan coba lagi.' }),
  website: z.literal('', { error: 'Pengajuan belum bisa diproses. Muat ulang halaman dan coba lagi.' }).optional(),
});

export function readBuyerDetails(form: FormData) {
  return {
    fullName: form.get('fullName'),
    email: form.get('email'),
    whatsapp: form.get('whatsapp'),
    terms: form.get('terms'),
  };
}

export function parseOrderDetails(form: FormData) {
  return orderDetails.safeParse({
    ...readBuyerDetails(form),
    idempotencyKey: form.get('idempotencyKey'),
    website: form.get('website') ?? undefined,
  });
}

export type BuyerField = keyof typeof buyerDetails.shape;
