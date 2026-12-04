import { z } from 'zod';
import { SITE } from '@/config/sites';
import { ACCESS_MAX_AGE, issueAccessToken } from '@/lib/access';
import { normalizeAccessNext } from '@/lib/access-next';
import { cookieOptions } from '@/lib/server/admin-auth';
import { DbError, rpc, type License } from '@/lib/server/db';
import { body, clientIp, email, HttpError, json, rate, route, sameOrigin, userAgent } from '@/lib/server/http';
import { normalizeCode } from '@/lib/server/ids';

const input = z.object({
  email, code: z.string().max(100).transform(normalizeCode).pipe(z.string().regex(/^[23456789ABCDEFGHJKLMNPQRSTUVWXYZ]{10}$/)),
  deviceId: z.uuid().transform((value) => value.toLowerCase()), next: z.string().max(2048).optional(),
});

export const POST = route(async (request) => {
  sameOrigin(request);
  await rate('redeem', clientIp(request), 10, 900);
  const data = await body(request, input);
  let license: License;
  try {
    license = await rpc<License>('redeem_license', {
      p_site: SITE, p_email: data.email, p_code: data.code, p_device_id: data.deviceId, p_user_agent: userAgent(request),
    });
  } catch (error) {
    if (error instanceof DbError && error.message === 'invalid_license') {
      throw new HttpError(401, 'Email atau kode akses tidak berlaku.');
    }
    if (error instanceof DbError && error.message === 'device_limit') {
      throw new HttpError(409, 'Kode ini sudah terdaftar di satu perangkat. Hubungi admin jika kamu perlu pindah perangkat.');
    }
    throw error;
  }
  const token = await issueAccessToken(license.id, data.deviceId, license.expires_at, license.device_binding_id);
  const response = json({ next: normalizeAccessNext(data.next) });
  const options = { ...cookieOptions, maxAge: ACCESS_MAX_AGE };
  response.cookies.set('akses', token, options);
  response.cookies.set('did', data.deviceId, options);
  return response;
});

