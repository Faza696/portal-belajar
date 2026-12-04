import { z } from 'zod';
import { authorizeFulfillment, fulfillmentProduct, rejectOrder, reviewOrder } from '@/lib/server/fulfillment';
import { body, json, route } from '@/lib/server/http';

export const runtime = 'nodejs';
const input = z.object({ reason: z.string().trim().min(1).max(500) });

export const POST = route(async (request, context: { params: Promise<{ id: string }> }) => {
  const id = await authorizeFulfillment(request, context);
  const { reason } = await body(request, input);
  const order = await reviewOrder(id);
  const product = await fulfillmentProduct(order.product_id);
  return json({ emailSent: await rejectOrder(order, product.site, reason) });
});
