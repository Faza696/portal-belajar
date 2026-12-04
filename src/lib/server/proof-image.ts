import 'server-only';
import sharp from 'sharp';
import { HttpError } from './http';

export const MAX_PROOF_BYTES = 5 * 1024 * 1024;
const allowedTypes = new Set(['image/jpeg', 'image/png', 'image/webp', 'image/heic', 'image/heif']);
const allowedFormats = new Set(['jpeg', 'png', 'webp', 'heif']);

export async function normalizeProof(file: File) {
  if (!allowedTypes.has(file.type) || file.size === 0 || file.size > MAX_PROOF_BYTES) {
    throw new HttpError(400, 'Pilih gambar JPG, PNG, WebP, atau HEIC dengan ukuran maksimal 5 MB.');
  }
  try {
    const image = sharp(await file.arrayBuffer(), { limitInputPixels: 40_000_000, failOn: 'warning' });
    const { format, pages } = await image.metadata();
    if (!format || !allowedFormats.has(format) || (pages ?? 1) > 1) throw new Error('Format bukti tidak didukung');
    const decoded = await image.autoOrient().resize({ width: 1600, height: 1600, fit: 'inside', withoutEnlargement: true }).webp({ quality: 88 }).toBuffer();
    if (decoded.length > MAX_PROOF_BYTES) throw new Error('Bukti terlalu besar setelah konversi');
    return new Uint8Array(decoded);
  } catch {
    throw new HttpError(400, 'Gambar tidak bisa dibaca. Pilih tangkapan layar JPG atau PNG dan coba lagi.');
  }
}

