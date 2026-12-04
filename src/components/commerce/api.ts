export async function api<T>(url: string, payload?: object | FormData): Promise<T> {
  const multipart = payload instanceof FormData;
  const response = await fetch(url, payload === undefined ? { cache: 'no-store' } : {
    method: 'POST',
    headers: multipart ? undefined : { 'Content-Type': 'application/json' },
    body: multipart ? payload : JSON.stringify(payload),
  });
  const result = await response.json().catch(() => null);
  if (!response.ok || result === null) {
    throw new ApiError(
      typeof result?.error === 'string' ? result.error : 'Server belum dapat memproses permintaan. Coba lagi.',
      result?.fields,
    );
  }
  return result;
}

export function message(error: unknown) {
  return error instanceof Error ? error.message : 'Terjadi kesalahan. Coba lagi.';
}

export type OrderState = 'pending' | 'approved' | 'rejected';

export const statusLabel: Record<OrderState, string> = {
  pending: 'Menunggu verifikasi',
  approved: 'Disetujui',
  rejected: 'Ditolak',
};

export const displayTime = (value: string) => new Intl.DateTimeFormat('id-ID', {
  dateStyle: 'medium', timeStyle: 'short', timeZone: 'Asia/Jakarta',
}).format(new Date(value)) + ' WIB';
export class ApiError extends Error {
  constructor(message: string, readonly fields?: Record<string, string[]>) { super(message); }
}

