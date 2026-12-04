import { z } from 'zod';
import { ADMIN_MAX_AGE, cookieOptions, issueAdminToken } from '@/lib/server/admin-auth';
import { body, clientIp, equal, HttpError, json, rate, route, sameOrigin } from '@/lib/server/http';

export const POST = route(async (request) => {
  sameOrigin(request);
  await rate('admin_login', clientIp(request), 5, 900);
  const { password } = await body(request, z.object({ password: z.string().min(1).max(512) }));
  const expected = process.env.ADMIN_PASSWORD;
  if (!expected || !equal(password, expected)) throw new HttpError(401, 'Password admin salah.');
  const response = json({});
  response.cookies.set('admin', issueAdminToken(), { ...cookieOptions, maxAge: ADMIN_MAX_AGE });
  return response;
});

