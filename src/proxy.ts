import { NextRequest, NextResponse } from 'next/server';
import { SITE } from '@/config/sites';
import { accessCookieOptions, privateHeaders, verifyAccess } from '@/lib/access';
import { normalizeAccessNext } from '@/lib/access-next';
import free from '@/generated/free-routes.json';

const freeRoutes = new Set<string>(free.routes);

export async function proxy(request: NextRequest) {
  const path = request.nextUrl.pathname.replace(/\/$/, '');
  const isFree = path === '/belajar' || path === '/latihan' || (free.site === SITE && freeRoutes.has(path));
  const token = request.cookies.get('akses')?.value;
  const device = request.cookies.get('did')?.value;
  const check = await verifyAccess(token, device);
  let response: NextResponse;
  if (!check.access && !isFree) {
    if (path.startsWith('/api/') || path.startsWith('/materi/')) {
      response = NextResponse.json({ error: 'Masuk untuk mengakses konten ini.' }, { status: 401 });
    } else {
      const login = new URL('/masuk', request.url);
      login.searchParams.set('next', normalizeAccessNext(path + request.nextUrl.search));
      if (check.revoked) login.searchParams.set('alasan', 'dicabut');
      response = NextResponse.redirect(login);
    }
  } else if (check.refresh || check.revoked) {
    if (check.refresh) request.cookies.set('akses', check.refresh);
    else request.cookies.delete('akses');
    response = NextResponse.next({ request: { headers: request.headers } });
  } else {
    response = NextResponse.next();
  }
  if (check.refresh && check.access) {
    const options = accessCookieOptions(check.access.rememberMe ?? true);
    response.cookies.set('akses', check.refresh, options);
    response.cookies.set('did', check.access.did, options);
  }
  if (check.revoked) response.cookies.set('akses', '', { ...accessCookieOptions(false), maxAge: 0 });
  for (const [header, value] of Object.entries(privateHeaders)) {
    if (header === 'Cache-Control' || !isFree) response.headers.set(header, value);
  }
  return response;
}

export const config = {
  matcher: ['/belajar/:path*', '/latihan/:path*', '/api/search/:path*', '/materi/berbayar/:path*'],
};
