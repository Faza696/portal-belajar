import 'server-only';
import { SITE } from '@/config/sites';
import { query, type License, type Order, type Product } from './db';
import { HttpError } from './http';

export function filterValue(value: string) {
  // PostgREST single-value filters read the entire suffix literally. query() encodes it for the URL.
  return 'eq.' + value;
}

export async function productForSite(site: string, active = false) {
  const [product] = await query<Product[]>('products', {
    site: 'eq.' + site, ...(active ? { is_active: 'eq.true' } : {}), limit: '1',
  });
  if (!product) throw new HttpError(503, 'Paket sedang tidak tersedia.');
  return product;
}

export function currentProduct(active = false) {
  return productForSite(SITE, active);
}

export async function findOrder(email: string, publicId: string) {
  const product = await currentProduct();
  const [order] = await query<Order[]>('orders', {
    product_id: 'eq.' + product.id, public_id: 'eq.' + publicId, email: filterValue(email), limit: '1',
  });
  if (!order) throw new HttpError(404, 'Pesanan tidak ditemukan. Periksa email dan nomor pesanan.');
  return order;
}

export async function orderLicense(order: Order) {
  const [license] = await query<License[]>('licenses', {
    order_id: 'eq.' + order.id, product_id: 'eq.' + order.product_id, limit: '1',
  });
  return license;
}

