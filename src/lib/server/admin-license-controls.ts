import 'server-only';
import { z } from 'zod';
import { query, rpc, write, type License, type Product } from './db';
import { requireAdmin } from './admin-auth';
import { body, HttpError, json, route, sameOrigin } from './http';

const changes = {
  status: z.object({ status: z.enum(['active', 'revoked']) }),
  update: z.object({
    maxDevices: z.literal(1).optional(),
    expiresAt: z.iso.datetime().nullable(),
  }).transform(({ expiresAt }) => ({ expires_at: expiresAt })),
};

export function licenseControl(action: 'status' | 'update' | 'reset-devices') {
  return route(async (request, context: { params: Promise<{ id: string }> }) => {
    await requireAdmin();
    sameOrigin(request);
    const id = z.uuid().parse((await context.params).id);
    const [lease] = await query<Pick<License, 'product_id'>[]>('licenses', {
      id: 'eq.' + id, select: 'product_id', limit: '1',
    });
    if (!lease) throw new HttpError(404, 'Lisensi tidak ditemukan.');
    if (action === 'reset-devices') {
      const [product] = await query<Pick<Product, 'site'>[]>('products', {
        id: 'eq.' + lease.product_id, select: 'site', limit: '1',
      });
      if (!product || !await rpc<boolean>('reset_license_devices', { p_license_id: id, p_site: product.site })) {
        throw new HttpError(404, 'Lisensi tidak ditemukan.');
      }
    } else {
      const values = action === 'status' ? await body(request, changes.status) : await body(request, changes.update);
      const [updated] = await write<Pick<License, 'id'>>('licenses', 'PATCH', {
        id: 'eq.' + id, product_id: 'eq.' + lease.product_id, select: 'id',
      }, values);
      if (!updated) throw new HttpError(404, 'Lisensi tidak ditemukan.');
    }
    return json({ ok: true });
  });
}
