import 'server-only';
import { allRows, removeProofs, write, type Order } from './db';
import { SITE } from '@/config/sites';
import { productForSite, filterValue } from './orders';

export async function cleanupExpiredProofs(site = SITE) {
  const product = await productForSite(site);
  const cutoff = new Date(Date.now() - 30 * 86400_000).toISOString();
  const due = await allRows<{ id: string; proof_path: string }>('orders', {
    select: 'id,proof_path', product_id: 'eq.' + product.id, status: 'in.(approved,rejected)',
    reviewed_at: 'lte.' + cutoff, proof_path: 'not.is.null',
  });
  let deleted = 0;
  let failed = 0;
  for (let index = 0; index < due.length; index += 50) {
    const batch = due.slice(index, index + 50);
    try {
      await removeProofs(batch.map((order) => order.proof_path));
    } catch {
      failed += batch.length;
      continue;
    }
    const outcomes = await Promise.allSettled(batch.map((order) => write<Order>('orders', 'PATCH', {
      id: 'eq.' + order.id, proof_path: filterValue(order.proof_path),
    }, { proof_path: null })));
    for (const outcome of outcomes) {
      if (outcome.status === 'rejected') failed++;
      else deleted += outcome.value.length;
    }
  }
  return { deleted, failed };
}

