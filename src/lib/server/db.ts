import 'server-only';

export type Order = {
  id: string; public_id: string; product_id: string; email: string; full_name: string;
  whatsapp: string | null; amount_idr: number; proof_path: string | null;
  status: 'pending' | 'approved' | 'rejected'; reject_reason: string | null;
  transaction_reference: string | null; created_at: string; reviewed_at: string | null;
};
export type License = {
  id: string; order_id: string | null; product_id: string; email: string; code: string;
  status: 'active' | 'revoked'; max_devices: number; expires_at: string | null;
  device_binding_id: string | null;
  note: string | null; full_name?: string | null; email_sent_at: string | null; created_at: string;
};
export type Device = {
  license_id: string; device_id: string; user_agent: string | null; first_seen: string; last_seen: string;
};
export type Product = { id: string; site: 'statistika' | 'umum'; name: string; code_prefix: string; price_idr: number };

export class DbError extends Error {
  constructor(readonly status: number, readonly code: string | undefined, message: string) {
    super(message);
  }
}

async function request(path: string, init: RequestInit = {}) {
  const url = process.env.SUPABASE_URL;
  const key = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!url || !key) throw new Error('Supabase belum dikonfigurasi');
  const headers = new Headers(init.headers);
  headers.set('apikey', key);
  headers.set('Authorization', 'Bearer ' + key);
  const response = await fetch(new URL(path, url), { ...init, headers, cache: 'no-store' });
  if (!response.ok) {
    const detail = await response.json().catch(() => ({})) as { code?: string; message?: string };
    throw new DbError(response.status, detail.code, detail.message ?? 'Supabase request failed');
  }
  return response;
}

export async function db<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await request('/rest/v1/' + path, init);
  const body = await response.text();
  return (body ? JSON.parse(body) : null) as T;
}

export function rpc<T>(name: string, args: Record<string, unknown>) {
  return db<T>('rpc/' + name, {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(args),
  });
}

export function query<T>(table: string, params: Record<string, string>, init?: RequestInit) {
  return db<T>(table + '?' + new URLSearchParams(params), init);
}

export async function countRows(table: string, params: Record<string, string>) {
  const response = await request('/rest/v1/' + table + '?' + new URLSearchParams({
    ...params, select: 'id', limit: '1',
  }), { headers: { Prefer: 'count=exact' } });
  const total = response.headers.get('content-range')?.match(/\/(\d+)$/)?.[1];
  if (total === undefined) throw new Error('Jumlah baris tidak tersedia');
  return Number(total);
}

export function write<T>(table: string, method: 'PATCH' | 'POST', params: Record<string, string>, values: Record<string, unknown>) {
  return query<T[]>(table, params, {
    method, headers: { 'Content-Type': 'application/json', Prefer: 'return=representation' },
    body: JSON.stringify(values),
  });
}

export async function allRows<T>(table: string, params: Record<string, string>) {
  const rows: T[] = [];
  const pageSize = 500;
  while (true) {
    const page = await query<T[]>(table, { order: 'id.asc', ...params, limit: String(pageSize), offset: String(rows.length) });
    rows.push(...page);
    if (page.length < pageSize) return rows;
  }
}

const proofBucket = '/storage/v1/object/payment-proofs';
const proofObject = (path: string) => proofBucket + '/' + path.split('/').map(encodeURIComponent).join('/');

export function putProof(path: string, proof: Uint8Array<ArrayBuffer>) {
  return request(proofObject(path), {
    method: 'POST', body: proof, headers: { 'Content-Type': 'image/webp' },
  });
}

export function readProof(path: string) {
  return request(proofObject(path));
}

export async function signProof(path: string) {
  const object = path.split('/').map(encodeURIComponent).join('/');
  const response = await request('/storage/v1/object/sign/payment-proofs/' + object, {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ expiresIn: 600 }),
  });
  const { signedURL } = await response.json() as { signedURL: string };
  if (!signedURL.startsWith('/object/sign/payment-proofs/')) throw new Error('URL bukti tidak valid');
  return new URL('/storage/v1' + signedURL, response.url).href;
}

export function removeProofs(paths: string[]) {
  return request(proofBucket, {
    method: 'DELETE', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ prefixes: paths }),
  });
}
