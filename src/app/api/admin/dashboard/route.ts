import { requireAdmin } from '@/lib/server/admin-auth';
import { loadDashboard } from '@/lib/server/admin-dashboard';
import { json, route } from '@/lib/server/http';

export const GET = route(async (request) => {
  await requireAdmin();
  return json(await loadDashboard(new URL(request.url).searchParams));
});
