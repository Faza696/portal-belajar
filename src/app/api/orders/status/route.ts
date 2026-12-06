import { AUTO_APPROVE_DELAY_MS, autoApproveOrderIfEligible } from '@/lib/server/fulfillment';
import { json, route } from '@/lib/server/http';
import { requestedOrder } from '@/lib/server/order-status';

export const runtime = 'nodejs';

export const POST = route(async (request) => {
  let { order, license } = await requestedOrder(request);
  let autoApproved = false;

  if (order.status === 'pending') {
    const resolved = await autoApproveOrderIfEligible(order.id);
    if (resolved.order) {
      order = resolved.order;
      license = resolved.license;
      autoApproved = resolved.autoApproved;
    }
  }

  const createdAtMs = Date.parse(order.created_at);
  const autoApproveAtMs = Number.isFinite(createdAtMs)
    ? createdAtMs + AUTO_APPROVE_DELAY_MS
    : Date.now() + AUTO_APPROVE_DELAY_MS;
  const remainingSeconds = order.status === 'pending'
    ? Math.max(0, Math.ceil((autoApproveAtMs - Date.now()) / 1000))
    : 0;

  return json({
    publicId: order.public_id,
    status: order.status,
    rejectReason: order.reject_reason,
    emailSentAt: license?.email_sent_at ?? null,
    createdAt: order.created_at,
    autoApproveAt: new Date(autoApproveAtMs).toISOString(),
    remainingSeconds,
    autoApproved,
  });
});

