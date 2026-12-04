import 'server-only';
import { createHash, timingSafeEqual } from 'node:crypto';
import { isIP } from 'node:net';
import { NextResponse } from 'next/server';
import { z } from 'zod';
import { rpc } from './db';

export class HttpError extends Error {
  constructor(readonly status: number, message: string) { super(message); }
}

export const json = (body: unknown, status = 200) => NextResponse.json(body, {
  status, headers: { 'Cache-Control': 'private, no-store' },
});

export function route<T extends unknown[]>(handler: (request: Request, ...args: T) => Promise<Response>) {
  return async (request: Request, ...args: T) => {
    try {
      return await handler(request, ...args);
    } catch (error) {
      if (error instanceof HttpError) return json({ error: error.message }, error.status);
      if (error instanceof z.ZodError) return json({ error: 'Periksa kembali isian formulir.' }, 400);
      console.error('Operasi portal gagal', error instanceof Error ? error.name : 'UnknownError');
      return json({ error: 'Layanan sedang tidak tersedia. Coba lagi nanti.' }, 503);
    }
  };
}

export async function body<T>(request: Request, schema: z.ZodType<T>) {
  const data: unknown = await request.json().catch(() => null);
  return schema.parse(data);
}

const sha256 = (value: string) => createHash('sha256').update(value).digest();
export const equal = (left: string, right: string) => timingSafeEqual(sha256(left), sha256(right));

export function clientIp(request: Request) {
  // Set this only to a header the reverse proxy always overwrites.
  const header = process.env.TRUSTED_CLIENT_IP_HEADER;
  if (!header) return 'unknown';
  const ip = request.headers.get(header)?.trim();
  return ip && isIP(ip) ? ip : 'unknown';
}

export const userAgent = (request: Request) => request.headers.get('user-agent')?.slice(0, 500) ?? null;

export async function rate(kind: string, key: string, limit: number, seconds: number) {
  const allowed = await rpc<boolean>('take_rate_event', {
    p_kind: kind, p_key: key, p_limit: limit, p_window_seconds: seconds,
  });
  if (!allowed) throw new HttpError(429, 'Terlalu banyak percobaan. Coba lagi nanti.');
}

export function sameOrigin(request: Request) {
  const origin = request.headers.get('origin');
  const configured = process.env.NEXT_PUBLIC_SITE_URL;
  if (origin && origin !== (configured ? new URL(configured).origin : new URL(request.url).origin)) {
    throw new HttpError(403, 'Asal permintaan tidak diizinkan.');
  }
}

export { email, fullName, whatsapp } from '../buyer-details';

