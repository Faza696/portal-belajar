import { readFile } from 'node:fs/promises';
import { extname, join } from 'node:path';
import { NextResponse } from 'next/server';
import { SITE } from '@/config/sites';
import { getAccess, privateHeaders } from '@/lib/access';

export const dynamic = 'force-dynamic';

const formats = new Map([
  ['.png', 'image/png'], ['.jpg', 'image/jpeg'], ['.jpeg', 'image/jpeg'],
  ['.webp', 'image/webp'], ['.avif', 'image/avif'], ['.gif', 'image/gif'],
]);

export async function GET(_request: Request, { params }: { params: Promise<{ path: string[] }> }) {
  if (!await getAccess()) {
    return NextResponse.json({ error: 'Masuk untuk mengakses aset.' }, { status: 401, headers: privateHeaders });
  }
  const { path } = await params;
  const mime = formats.get(extname(path.at(-1) ?? '').toLowerCase());
  if (!mime || path.some((segment) => !/^[a-zA-Z0-9][a-zA-Z0-9_.-]*$/.test(segment))) {
    return new Response(null, { status: 404, headers: privateHeaders });
  }
  try {
    const body = await readFile(join(process.cwd(), 'content', SITE, 'aset-berbayar', ...path));
    return new Response(new Uint8Array(body), {
      headers: { ...privateHeaders, 'Content-Type': mime, 'X-Content-Type-Options': 'nosniff' },
    });
  } catch (error) {
    if ((error as NodeJS.ErrnoException).code !== 'ENOENT') throw error;
    return new Response(null, { status: 404, headers: privateHeaders });
  }
}