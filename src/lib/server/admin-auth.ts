import 'server-only';
import { createHmac } from 'node:crypto';
import { cookies } from 'next/headers';
import { SITE } from '@/config/sites';
import { equal, HttpError } from './http';

const header = Buffer.from('{"alg":"HS256","typ":"JWT"}').toString('base64url');
export const ADMIN_MAX_AGE = 30 * 86400;
export const cookieOptions = { httpOnly: true, secure: process.env.NODE_ENV === 'production', sameSite: 'lax', path: '/' } as const;

function signature(input: string) {
  const secret = process.env.ADMIN_JWT_SECRET?.trim();
  if (!secret || secret.length < 32) throw new Error('Admin JWT belum dikonfigurasi');
  return createHmac('sha256', secret).update(input).digest('base64url');
}

export function issueAdminToken() {
  const payload = Buffer.from(JSON.stringify({ sub: 'admin', site: SITE, exp: Math.floor(Date.now() / 1000) + ADMIN_MAX_AGE })).toString('base64url');
  const input = header + '.' + payload;
  return input + '.' + signature(input);
}

export async function isAdmin() {
  const token = (await cookies()).get('admin')?.value;
  if (!token) return false;
  try {
    const [protectedHeader, payload, mac, extra] = token.split('.');
    if (protectedHeader !== header || !payload || !mac || extra !== undefined || !equal(mac, signature(header + '.' + payload))) return false;
    const claims = JSON.parse(Buffer.from(payload, 'base64url').toString()) as { sub?: string; site?: string; exp?: number };
    return claims.sub === 'admin' && claims.site === SITE && typeof claims.exp === 'number' && claims.exp > Date.now() / 1000;
  } catch {
    return false;
  }
}

export async function requireAdmin() {
  if (!await isAdmin()) throw new HttpError(401, 'Silakan masuk sebagai admin.');
}

