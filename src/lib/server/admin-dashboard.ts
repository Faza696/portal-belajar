import 'server-only';
import { z } from 'zod';
import { SITE } from '@/config/sites';
import { adminTabs } from '@/components/admin/tabs';
import { allRows, countRows, DbError, query, rpc, signProof, type Device, type License, type Order } from './db';
import { productForSite } from './orders';

export const adminSite = z.enum(['statistika', 'umum']);
const orderStatus = z.enum(['pending', 'approved', 'rejected']);
const pageSize = 20;
const input = z.object({
  site: adminSite.default(SITE),
  tab: z.enum(adminTabs.map(({ key }) => key)).default('pending'),
  q: z.string().trim().max(254).default(''),
  status: orderStatus.or(z.literal('')).default(''),
  page: z.coerce.number().int().min(1).max(Math.floor(2_147_483_647 / pageSize)).default(1),
});

function containsPattern(value: string) {
  const pattern = value.replace(/[\\%_*]/g, (character) => '\\' + character);
  return '"%' + pattern.replace(/[\\"]/g, (character) => '\\' + character) + '%"';
}

function search(value: string, field: 'public_id' | 'code'): Record<string, string> {
  if (!value) return {};
  const pattern = containsPattern(value);
  const normalized = value.toUpperCase().replace(/[\s-]/g, '');
  const fieldValue = field === 'code' && /^[A-Z]{2}[2-9A-HJ-NP-Z]{8}$/.test(normalized)
    ? containsPattern(normalized.slice(0, 2) + '-' + normalized.slice(2, 6) + '-' + normalized.slice(6))
    : pattern;
  return { or: '(email.ilike.' + pattern + ',' + field + '.ilike.' + fieldValue + ')' };
}

function idList(ids: string[]) {
  return 'in.(' + ids.join(',') + ')';
}

async function ordersView(params: Record<string, string>) {
  const rows = await query<Order[]>('orders', {
    ...params,
    select: 'id,public_id,email,full_name,whatsapp,amount_idr,proof_path,status,reject_reason,transaction_reference,created_at,reviewed_at',
  });
  const orders = await Promise.all(rows.slice(0, pageSize).map(async ({ proof_path, ...order }) => {
    if (!proof_path) return order;
    try {
      return { ...order, proofUrl: await signProof(proof_path) };
    } catch (error) {
      if (error instanceof DbError && (error.status === 404 || error.code === 'NoSuchKey')) return order;
      throw error;
    }
  }));
  return { orders, hasNext: rows.length > pageSize };
}

async function licensesView(productId: string, params: Record<string, string>) {
  const rows = await query<Omit<License, 'product_id' | 'device_binding_id'>[]>('licenses', {
    ...params,
    select: 'id,order_id,email,code,status,max_devices,expires_at,note,email_sent_at,created_at',
  });
  const visible = rows.slice(0, pageSize);
  const orderIds = visible.flatMap(({ order_id }) => order_id ? [order_id] : []);
  const [devices, orders] = await Promise.all([
    visible.length ? allRows<Device>('license_devices', {
      license_id: idList(visible.map(({ id }) => id)),
      select: 'license_id,device_id,user_agent,first_seen,last_seen',
      order: 'last_seen.desc,id.asc',
    }) : [],
    orderIds.length ? query<Pick<Order, 'id' | 'whatsapp'>[]>('orders', {
      id: idList(orderIds), product_id: 'eq.' + productId, select: 'id,whatsapp',
    }) : [],
  ]);
  const contacts = new Map(orders.map(({ id, whatsapp }) => [id, whatsapp]));
  const byLicense = new Map<string, Device[]>();
  for (const device of devices) {
    const list = byLicense.get(device.license_id) ?? [];
    list.push(device);
    byLicense.set(device.license_id, list);
  }
  return {
    licenses: visible.map(({ order_id, ...license }) => ({
      ...license, whatsapp: order_id ? contacts.get(order_id) : null, devices: byLicense.get(license.id) ?? [],
    })),
    hasNext: rows.length > pageSize,
  };
}

type Stats = { pending: number; approved: number; rejected: number; revenue: number; recentBuyers: number };

export async function loadDashboard(params: URLSearchParams) {
  const { site, tab, q, status, page } = input.parse(Object.fromEntries(params));
  const product = await productForSite(site);
  const product_id = 'eq.' + product.id;
  const summary = { product: { name: product.name } };
  if (tab === 'stats') {
    const stats = await rpc<Stats>('admin_order_stats', { p_product_id: product.id });
    return { ...summary, pendingCount: stats.pending, stats };
  }

  const pending = countRows('orders', { product_id, status: 'eq.pending' });
  const pagination = { product_id, offset: String((page - 1) * pageSize), limit: String(pageSize + 1) };
  if (tab === 'pending' || tab === 'history') {
    const filter = tab === 'pending' ? 'pending' : status;
    const [pendingCount, result] = await Promise.all([pending, ordersView({
      ...pagination,
      order: tab === 'pending' ? 'created_at.asc,id.asc' : 'created_at.desc,id.desc',
      ...(filter ? { status: 'eq.' + filter } : {}),
      ...(tab === 'history' ? search(q, 'public_id') : {}),
    })]);
    return { ...summary, pendingCount, ...result };
  }
  if (tab === 'licenses') {
    const [pendingCount, result] = await Promise.all([pending, licensesView(product.id, {
      ...pagination, order: 'created_at.desc,id.desc', ...search(q, 'code'),
    })]);
    return { ...summary, pendingCount, ...result };
  }
  return { ...summary, pendingCount: await pending };
}
