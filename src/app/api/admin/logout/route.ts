import { cookieOptions } from '@/lib/server/admin-auth';
import { json, route, sameOrigin } from '@/lib/server/http';

export const POST = route(async (request) => {
  sameOrigin(request);
  const response = json({});
  response.cookies.set('admin', '', { ...cookieOptions, maxAge: 0 });
  return response;
});

