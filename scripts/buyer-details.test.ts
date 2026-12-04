import assert from 'node:assert/strict';
import test from 'node:test';
import { buyerDetails, parseOrderDetails, readBuyerDetails } from '../src/lib/buyer-details';

const buyer = {
  fullName: '  Nama Pembeli  ',
  email: '  PEMBELI@example.com  ',
  terms: 'true',
};

test('normalizes Indonesian WhatsApp numbers and buyer details', () => {
  for (const whatsapp of ['0812 3456 7890', '+62 812 3456 7890', '6281234567890']) {
    assert.deepEqual(buyerDetails.parse({ ...buyer, whatsapp }), {
      fullName: 'Nama Pembeli',
      email: 'pembeli@example.com',
      terms: 'true',
      whatsapp: '6281234567890',
    });
  }
});

test('identifies invalid buyer fields before the payment step', () => {
  const form = new FormData();
  form.set('fullName', '   ');
  form.set('email', 'nama@localhost');
  form.set('whatsapp', '62123456789');
  const parsed = buyerDetails.safeParse(readBuyerDetails(form));
  assert.equal(parsed.success, false);
  assert.deepEqual(parsed.error?.issues.map((issue) => issue.path[0]), [
    'fullName', 'email', 'whatsapp', 'terms',
  ]);
});

test('accepts omitted, empty and whitespace-only WhatsApp in multipart requests', async () => {
  for (const whatsapp of [undefined, '', '  ']) {
    const form = new FormData();
    for (const [key, value] of Object.entries(buyer)) form.set(key, value);
    if (whatsapp !== undefined) form.set('whatsapp', whatsapp);
    if (whatsapp === '') form.set('website', '');
    form.set('idempotencyKey', '19848392-7247-4f92-a072-e71ed679f0af');
    form.set('proof', new Blob(['example'], { type: 'image/webp' }), 'bukti.webp');
    const request = new Request('http://localhost/api/orders', { method: 'POST', body: form });
    const parsed = parseOrderDetails(await request.formData());
    assert.equal(parsed.success, true);
    assert.equal(parsed.data?.whatsapp, undefined);
    assert.equal(parsed.data?.email, 'pembeli@example.com');
  }
});

test('rejects multipart orders containing a filled honeypot', () => {
  const form = new FormData();
  for (const [key, value] of Object.entries(buyer)) form.set(key, value);
  form.set('idempotencyKey', '19848392-7247-4f92-a072-e71ed679f0af');
  form.set('website', 'https://example.com');
  const parsed = parseOrderDetails(form);
  assert.equal(parsed.success, false);
  assert.deepEqual(parsed.error?.issues.map((issue) => issue.path[0]), ['website']);
});
