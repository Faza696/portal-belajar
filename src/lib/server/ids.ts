import 'server-only';
import { randomInt } from 'node:crypto';

const alphabet = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ';

function suffix(size: number) {
  return Array.from({ length: size }, () => alphabet[randomInt(alphabet.length)]).join('');
}

export const orderNumber = () => 'ORD-' + suffix(6);
export const accessCode = (prefix: string) => [prefix, suffix(4), suffix(4)].join('-');
export const normalizeCode = (code: string) => code.toUpperCase().replace(/[\s-]/g, '');

