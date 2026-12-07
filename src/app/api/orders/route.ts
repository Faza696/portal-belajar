import { z } from 'zod';
import { site, SITE } from '@/config/sites';
import { parseOrderDetails } from '@/lib/buyer-details';
import { DbError, putProof, query, removeProofs, rpc, write, type Order } from '@/lib/server/db';
import { HttpError, json, rate, route, sameOrigin, userAgent, clientIp } from '@/lib/server/http';
import { orderNumber } from '@/lib/server/ids';
import { currentProduct, filterValue } from '@/lib/server/orders';
import { MAX_PROOF_BYTES, normalizeProof } from '@/lib/server/proof-image';
import { notifyOrder } from '@/lib/server/telegram';

export const runtime = 'nodejs';

export const POST = route(async (request) => {
  sameOrigin(request);
  const ip = clientIp(request);
  if (Number(request.headers.get('content-length')) > MAX_PROOF_BYTES + 64 * 1024) {
    throw new HttpError(413, 'Ukuran gambar maksimal 5 MB.');
  }
  let form: FormData;
  try {
    form = await request.formData();
  } catch {
    throw new HttpError(400, 'Bukti pembayaran belum terbaca.');
  }
  const parsed = parseOrderDetails(form);
  if (!parsed.success) {
    return json({
      error: parsed.error.issues[0].message,
      fields: z.flattenError(parsed.error).fieldErrors,
    }, 400);
  }
  const data = parsed.data;
  const product = await currentProduct();
  const [existing] = await query<Order[]>('orders', {
    product_id: 'eq.' + product.id, email: filterValue(data.email), idempotency_key: 'eq.' + data.idempotencyKey,
    select: 'public_id,email,created_at', limit: '1',
  });
  if (existing) return json({ publicId: existing.public_id, email: existing.email, createdAt: existing.created_at });
  await rate('order', ip, 30, 3600);
  const file = form.get('proof');
  if (!(file instanceof File)) throw new HttpError(400, 'Pilih gambar bukti pembayaran.');
  const proof = await normalizeProof(file);
  const month = new Date().toISOString().slice(0, 7);
  for (let attempt = 0; attempt < 5; attempt++) {
    const publicId = orderNumber();
    const path = SITE + '/' + month + '/' + publicId + '.webp';
    try {
      await putProof(path, proof);
    } catch (error) {
      if (error instanceof DbError && [400, 409].includes(error.status)) continue;
      throw error;
    }
    const discard = async () => {
      try {
        await removeProofs([path]);
      } catch {
        console.error('Pembersihan unggahan bukti gagal.');
      }
    };
    let order: Order;
    try {
      order = await rpc<Order>('create_order', {
        p_public_id: publicId, p_site: SITE, p_email: data.email, p_full_name: data.fullName,
        p_whatsapp: data.whatsapp ?? null, p_proof_path: path, p_ip: ip, p_user_agent: userAgent(request),
        p_idempotency_key: data.idempotencyKey,
      });
    } catch (error) {
      if (error instanceof DbError && error.status < 500) {
        await discard();
        if (error.code === '23505') continue;
        if (['recent_pending_order', 'idempotency_conflict'].includes(error.message)) {
          throw new HttpError(409, 'Pengajuan belum bisa diproses. Coba lagi nanti.');
        }
        if (error.message === 'product_unavailable') throw new HttpError(503, 'Paket sedang tidak tersedia.');
      } else {
        // A lost response may follow a committed insert. Keep this proof until ownership can be checked.
        const [record] = await query<Order[]>('orders', {
          product_id: 'eq.' + product.id, idempotency_key: 'eq.' + data.idempotencyKey, limit: '1',
        });
        if (record?.proof_path !== path) await discard();
        if (record?.email === data.email) return json({ publicId: record.public_id, email: record.email, createdAt: record.created_at });
      }
      throw error;
    }
    if (order.proof_path !== path) {
      await discard();
    } else {
      let amountIdr = order.amount_idr;
      if (amountIdr !== site.price) {
        try {
          await write<Pick<Order, 'id'>>('orders', 'PATCH', { id: 'eq.' + order.id, select: 'id' }, { amount_idr: site.price });
          amountIdr = site.price;
        } catch {
          console.error('Sinkronisasi nominal pesanan ke harga aktif gagal.');
        }
      }
      await notifyOrder(order.public_id, amountIdr, order.id, order.full_name, proof);
    }
    return json({ publicId: order.public_id, email: order.email, createdAt: order.created_at }, order.proof_path === path ? 201 : 200);
  }
  throw new HttpError(503, 'Nomor pesanan belum bisa dibuat. Coba lagi nanti.');
});



