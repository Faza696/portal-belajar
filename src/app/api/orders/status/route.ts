import { json, route } from '@/lib/server/http';
import { requestedOrder } from '@/lib/server/order-status';

export const POST = route(async (request) => {
  const { order, license } = await requestedOrder(request);
  return json({
    publicId: order.public_id, status: order.status, rejectReason: order.reject_reason,
    emailSentAt: license?.email_sent_at ?? null,
  });
});

