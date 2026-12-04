import 'server-only';
import { timingSafeEqual } from 'node:crypto';
import { cleanupExpiredProofs } from '@/lib/server/proof-retention';

export const runtime = 'nodejs';

export async function POST(request: Request) {
  const secret = process.env.PROOF_RETENTION_SECRET;
  if (!secret || !/^[A-Za-z0-9_-]{32,}$/.test(secret)) {
    return Response.json({ error: 'retention_unavailable' }, { status: 503 });
  }

  const expected = Buffer.from(`Bearer ${secret}`);
  const provided = Buffer.from(request.headers.get('authorization') ?? '');
  if (provided.length !== expected.length || !timingSafeEqual(provided, expected)) {
    return Response.json({ error: 'unauthorized' }, { status: 401 });
  }

  try {
    const result = await cleanupExpiredProofs();
    return Response.json(result, { status: result.failed > 0 ? 503 : 200 });
  } catch {
    return Response.json({ error: 'retention_failed' }, { status: 503 });
  }
}
