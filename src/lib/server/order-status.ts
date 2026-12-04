import 'server-only';
import { z } from 'zod';
import { body, clientIp, email, rate, sameOrigin } from './http';
import { findOrder, orderLicense } from './orders';

const input = z.object({
  email, publicId: z.string().trim().toUpperCase().regex(/^ORD-[23456789ABCDEFGHJKLMNPQRSTUVWXYZ]{6}$/),
});

export async function requestedOrder(request: Request) {
  sameOrigin(request);
  await rate('status', clientIp(request), 30, 900);
  const data = await body(request, input);
  const order = await findOrder(data.email, data.publicId);
  const license = order.status === 'approved' ? await orderLicense(order) : undefined;
  return { order, license };
}

