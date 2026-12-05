import { z } from 'zod';
import { approveOrder, authorizeFulfillment, fulfillmentProduct, reviewOrder, sendLicense } from '@/lib/server/fulfillment';
import { body, json, route } from '@/lib/server/http';

export const runtime = 'nodejs';
const input = z.object({
  reference: z.string().trim().max(100).regex(/^[^\x00-\x1f\x7f]*$/).optional().default(''),
});

export const POST = route(async (request, context: { params: Promise<{ id: string }> }) => {
  const id = await authorizeFulfillment(request, context);
  const { reference } = await body(request, input);
  const order = await reviewOrder(id);
  const product = await fulfillmentProduct(order.product_id);
  const ref = reference || 'ACC-' + order.public_id;
  const license = await approveOrder(order, product, ref);
  const emailSent = await sendLicense(license, product.site);
  return json({ license: { id: license.id, code: license.code }, emailSent });
});
