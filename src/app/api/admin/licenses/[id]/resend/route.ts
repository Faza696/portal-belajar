import { authorizeFulfillment, fulfillmentProduct, resendLicense } from '@/lib/server/fulfillment';
import { query, type License } from '@/lib/server/db';
import { HttpError, json, route } from '@/lib/server/http';

export const runtime = 'nodejs';

export const POST = route(async (request, context: { params: Promise<{ id: string }> }) => {
  const id = await authorizeFulfillment(request, context);
  const [license] = await query<License[]>('licenses', { id: 'eq.' + id, limit: '1' });
  if (!license) throw new HttpError(404, 'Lisensi tidak ditemukan.');
  const product = await fulfillmentProduct(license.product_id);
  return json({ emailSent: await resendLicense(license, product.site) });
});
