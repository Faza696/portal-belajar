import { z } from 'zod';
import { requireAdmin } from '@/lib/server/admin-auth';
import { issueManualLicense, sendLicense } from '@/lib/server/fulfillment';
import { body, email, fullName, json, route, sameOrigin } from '@/lib/server/http';
import { productForSite } from '@/lib/server/orders';

export const runtime = 'nodejs';
const input = z.object({
  site: z.enum(['statistika', 'umum']), name: fullName, email,
  note: z.string().trim().max(500).default(''), sendEmail: z.boolean().default(false),
});

export const POST = route(async (request) => {
  sameOrigin(request);
  await requireAdmin();
  const details = await body(request, input);
  const product = await productForSite(details.site, true);
  const license = await issueManualLicense(product, details);
  const emailSent = details.sendEmail && await sendLicense(license, product.site);
  return json({ license: { code: license.code }, emailSent }, 201);
});
