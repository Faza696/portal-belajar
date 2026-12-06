import { cookieOptions } from '@/lib/server/admin-auth';
import { json, route, sameOrigin } from '@/lib/server/http';

export const POST = route(async (request) => {
  sameOrigin(request);
  const response = json({});
  response.cookies.set('akses', '', { ...cookieOptions, maxAge: 0 });
  response.cookies.set('did', '', { ...cookieOptions, maxAge: 0 });
  return response;
});

