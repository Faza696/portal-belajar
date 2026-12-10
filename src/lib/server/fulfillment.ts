import 'server-only';
import { z } from 'zod';
import { requireAdmin } from './admin-auth';
import { DbError, query, rpc, write, type License, type Order, type Product } from './db';
import { accessEmail, deliverEmail, rejectionEmail } from './email';
import { HttpError, rate, sameOrigin } from './http';
import { accessCode } from './ids';
import { orderLicense } from './orders';
import { notifyAutoApproved } from './telegram';

export const AUTO_APPROVE_DELAY_MS = 60_000;

type Site = 'statistika' | 'umum';
type RouteContext = { params: Promise<{ id: string }> };

export async function authorizeFulfillment(request: Request, context: RouteContext) {
  sameOrigin(request);
  await requireAdmin();
  return z.uuid().parse((await context.params).id);
}

export async function reviewOrder(id: string) {
  const [order] = await query<Order[]>('orders', { id: 'eq.' + id, limit: '1' });
  if (!order) throw new HttpError(404, 'Pesanan tidak ditemukan.');
  if (order.status !== 'pending') throw new HttpError(409, 'Pesanan sudah diproses.');
  return order;
}

export async function fulfillmentProduct(id: string) {
  const [product] = await query<Product[]>('products', { id: 'eq.' + id, limit: '1' });
  if (!product) throw new HttpError(503, 'Paket sedang tidak tersedia.');
  return product;
}

async function withUniqueCode(prefix: string, issue: (code: string) => Promise<License>) {
  for (let attempt = 0; attempt < 5; attempt++) {
    try {
      return await issue(accessCode(prefix));
    } catch (error) {
      if (!(error instanceof DbError) || error.code !== '23505' ||
          !/licenses_(?:normalized_code_idx|code_key)/.test(error.message)) throw error;
    }
  }
  throw new HttpError(503, 'Kode belum bisa dibuat. Coba lagi.');
}

export async function approveOrder(order: Order, product: Product, reference: string) {
  try {
    return await withUniqueCode(product.code_prefix, (code) => rpc<License>('approve_order', {
      p_order_id: order.id, p_code: code, p_transaction_reference: reference,
    }));
  } catch (error) {
    if (error instanceof DbError && error.message === 'order_not_pending') {
      throw new HttpError(409, 'Pesanan sudah diproses.');
    }
    if (error instanceof DbError && error.code === '23505' && error.message.includes('orders_transaction_reference_key')) {
      throw new HttpError(409, 'Referensi transaksi sudah digunakan.');
    }
    throw error;
  }
}

export async function rejectOrder(order: Order, site: Site, reason: string) {
  const [updated] = await write<Order>('orders', 'PATCH', { id: 'eq.' + order.id, status: 'eq.pending' }, {
    status: 'rejected', reject_reason: reason, reviewed_at: new Date().toISOString(),
  });
  if (!updated) throw new HttpError(409, 'Pesanan sudah diproses.');
  return deliverEmail(order.email, () => rejectionEmail(site, order, reason));
}

export async function issueManualLicense(product: Product, details: { name: string; email: string; note: string }) {
  return withUniqueCode(product.code_prefix, async (code) => {
    const [license] = await write<License>('licenses', 'POST', {}, {
      product_id: product.id, full_name: details.name, email: details.email, note: details.note || null, code,
    });
    return license;
  });
}

export async function sendLicense(license: License, site: Site) {
  const sent = await deliverEmail(license.email, () => accessEmail(site, license));
  if (!sent) return false;
  try {
    const [updated] = await write<{ email_sent_at: string }>('licenses', 'PATCH', {
      id: 'eq.' + license.id, select: 'email_sent_at',
    }, { email_sent_at: new Date().toISOString() });
    return Boolean(updated);
  } catch {
    console.error('Status pengiriman email tidak tersimpan.');
    return false;
  }
}

export async function resendLicense(license: License, site: Site) {
  if (license.status !== 'active' || (license.expires_at && Date.parse(license.expires_at) <= Date.now())) {
    throw new HttpError(409, 'Lisensi tidak aktif.');
  }
  await rate('resend', license.id, 3, 24 * 60 * 60);
  if (!await sendLicense(license, site)) {
    throw new HttpError(503, 'Status pengiriman belum berhasil. Coba lagi nanti.');
  }
  return true;
}

export async function revokeLicense(id: string) {
  const [updated] = await write<Pick<License, 'id'>>('licenses', 'PATCH', { id: 'eq.' + id, select: 'id' }, { status: 'revoked' });
  if (!updated) throw new HttpError(404, 'Lisensi tidak ditemukan.');
  return updated;
}

export type AutoApproveResult = {
  order: Order | null;
  license: License | undefined;
  autoApproved: boolean;
};

export async function autoApproveOrderIfEligible(orderId: string): Promise<AutoApproveResult> {
  const [order] = await query<Order[]>('orders', { id: 'eq.' + orderId, limit: '1' });
  if (!order) return { order: null, license: undefined, autoApproved: false };

  if (order.status !== 'pending') {
    const license = order.status === 'approved' ? await orderLicense(order) : undefined;
    return { order, license, autoApproved: false };
  }

  const createdAtMs = Date.parse(order.created_at);
  if (!Number.isFinite(createdAtMs) || Date.now() - createdAtMs < AUTO_APPROVE_DELAY_MS) {
    return { order, license: undefined, autoApproved: false };
  }

  const product = await fulfillmentProduct(order.product_id);
  const reference = 'AUTO-' + order.public_id;
  let license: License;
  try {
    license = await approveOrder(order, product, reference);
  } catch (error) {
    if (error instanceof HttpError && error.status === 409) {
      const [latest] = await query<Order[]>('orders', { id: 'eq.' + orderId, limit: '1' });
      const existingLicense = latest?.status === 'approved' ? await orderLicense(latest) : undefined;
      return { order: latest ?? order, license: existingLicense, autoApproved: false };
    }
    throw error;
  }

  let emailSent = false;
  try {
    emailSent = await sendLicense(license, product.site);
  } catch (error) {
    const detail = error instanceof Error ? `${error.name}: ${error.message}` : String(error);
    console.error('Pengiriman email auto-ACC gagal.', detail);
  }
  await notifyAutoApproved(order, license, emailSent);

  const reviewedAt = new Date().toISOString();
  return {
    order: {
      ...order,
      status: 'approved',
      transaction_reference: reference,
      reviewed_at: reviewedAt,
    },
    license: {
      ...license,
      email_sent_at: emailSent ? (license.email_sent_at ?? reviewedAt) : license.email_sent_at,
    },
    autoApproved: true,
  };
}
