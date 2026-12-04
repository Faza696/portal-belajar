import { z } from 'zod';
import { requireAdmin } from '@/lib/server/admin-auth';
import { adminSite } from '@/lib/server/admin-dashboard';
import { body, HttpError, json, route, sameOrigin } from '@/lib/server/http';
import { cleanupExpiredProofs } from '@/lib/server/proof-retention';

export const POST = route(async (request) => {
  await requireAdmin();
  sameOrigin(request);
  const { site } = await body(request, z.object({ site: adminSite }));
  const { deleted, failed } = await cleanupExpiredProofs(site);
  if (failed > 0) throw new HttpError(503, 'Sebagian bukti belum dapat dihapus. Coba lagi nanti.');
  return json({ removed: deleted });
});
