import { SITE } from '@/config/sites';
import { resendLicense } from '@/lib/server/fulfillment';
import { HttpError, json, route } from '@/lib/server/http';
import { requestedOrder } from '@/lib/server/order-status';

export const runtime = 'nodejs';

export const POST = route(async (request) => {
  const { license } = await requestedOrder(request);
  if (!license) throw new HttpError(409, 'Kode akses belum tersedia.');
  return json({ emailSent: await resendLicense(license, SITE) });
});
