import 'server-only';
import { cache } from 'react';
import { cookies } from 'next/headers';
import { site } from '@/config/sites';
import { db } from '@/lib/server/db';

const ACCESS_MAX_AGE = 30 * 86400;
const LEGACY_ACCESS_MAX_AGE = 180 * 86400;
const REFRESH_AGE = 86400;
const JWT_HEADER = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9';
const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
export const privateHeaders = {
  'Cache-Control': 'private, no-store, max-age=0',
  'X-Robots-Tag': 'noindex, nofollow',
};
export function accessCookieOptions(rememberMe: boolean) {
  return {
    httpOnly: true, secure: process.env.NODE_ENV === 'production',
    sameSite: 'lax' as const, path: '/',
    ...(rememberMe ? { maxAge: ACCESS_MAX_AGE } : {}),
  };
}

type Access = { lid: string; prod: string; did: string; bid?: string; iat: number; exp: number; rememberMe?: boolean };

async function signingKey() {
  const secret = process.env.ACCESS_JWT_SECRET;
  if (!secret || secret.length < 32) throw new Error('ACCESS_JWT_SECRET harus memiliki minimal 32 karakter.');
  return crypto.subtle.importKey('raw', new TextEncoder().encode(secret),
    { name: 'HMAC', hash: 'SHA-256' }, false, ['sign', 'verify']);
}

export async function issueAccessToken(
  licenseId: string, deviceId: string, expiresAt: string | null, bindingId?: string | null, rememberMe = true,
) {
  const iat = Math.floor(Date.now() / 1000);
  const exp = Math.min(iat + ACCESS_MAX_AGE, expiresAt ? Math.floor(Date.parse(expiresAt) / 1000) : Infinity);
  if (!Number.isFinite(exp) || exp <= iat) throw new Error('Lisensi sudah kedaluwarsa.');
  const claims: Access = { lid: licenseId, prod: site.productSlug, did: deviceId, iat, exp, rememberMe };
  if (bindingId) claims.bid = bindingId;
  const data = JWT_HEADER + '.' + Buffer.from(JSON.stringify(claims)).toString('base64url');
  const signature = await crypto.subtle.sign('HMAC', await signingKey(), new TextEncoder().encode(data));
  return data + '.' + Buffer.from(signature).toString('base64url');
}

async function readToken(token?: string, device?: string): Promise<Access | null> {
  if (!token || token.length > 1024 || !device || !uuid.test(device)) return null;
  const parts = token.split('.');
  if (parts.length !== 3 || parts[0] !== JWT_HEADER || !parts.slice(1).every((part) => /^[\w-]+$/.test(part))) return null;
  const [, payload, signature] = parts;
  try {
    const valid = await crypto.subtle.verify('HMAC', await signingKey(), new Uint8Array(Buffer.from(signature, 'base64url')),
      new TextEncoder().encode(JWT_HEADER + '.' + payload));
    if (!valid) return null;
    const claims = JSON.parse(Buffer.from(payload, 'base64url').toString('utf8')) as Partial<Access>;
    const now = Math.floor(Date.now() / 1000);
    if (!claims || claims.prod !== site.productSlug || claims.did !== device ||
      typeof claims.lid !== 'string' || !uuid.test(claims.lid) ||
      (claims.bid !== undefined && (typeof claims.bid !== 'string' || !uuid.test(claims.bid))) ||
      (claims.rememberMe !== undefined && typeof claims.rememberMe !== 'boolean') ||
      typeof claims.exp !== 'number' || !Number.isSafeInteger(claims.exp) || claims.exp <= now ||
      typeof claims.iat !== 'number' || !Number.isSafeInteger(claims.iat) || claims.iat > now ||
      claims.exp - claims.iat > (claims.rememberMe === undefined ? LEGACY_ACCESS_MAX_AGE : ACCESS_MAX_AGE)) return null;
    return claims as Access;
  } catch {
    return null;
  }
}

type LicenseDevice = { licenses: {
  status: string; expires_at: string | null; device_binding_id: string | null;
  products: { slug: string; is_active: boolean };
} };

export async function verifyAccess(token?: string, device?: string): Promise<{
  access: Access | null; refresh?: string; revoked?: boolean;
}> {
  const access = await readToken(token, device);
  if (!access) return { access: null };

  try {
    // Check the live binding even for JWTs issued moments before a reset.
    const query = new URLSearchParams({
      select: 'licenses!inner(status,expires_at,device_binding_id,products!inner(slug,is_active))',
      license_id: 'eq.' + access.lid,
      device_id: 'eq.' + access.did,
      limit: '1',
    });
    const [row] = await db<LicenseDevice[]>('license_devices?' + query);
    const license = row?.licenses;
    if (license?.status !== 'active' || license.device_binding_id !== (access.bid ?? null) ||
      license.products.slug !== site.productSlug ||
      !license.products.is_active || (license.expires_at && !(Date.parse(license.expires_at) > Date.now()))) {
      return { access: null, revoked: true };
    }
    if (Date.now() / 1000 - access.iat < REFRESH_AGE) return { access };
    return {
      access,
      refresh: await issueAccessToken(access.lid, access.did, license.expires_at, license.device_binding_id, access.rememberMe),
    };
  } catch {
    return { access: null };
  }
}

export const getAccess = cache(async () => {
  const jar = await cookies();
  return (await verifyAccess(jar.get('akses')?.value, jar.get('did')?.value)).access;
});
