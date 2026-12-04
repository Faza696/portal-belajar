import assert from 'node:assert/strict';
import test from 'node:test';
import { accessCode, normalizeCode, orderNumber } from '../../src/lib/server/ids.ts';
import { email, fullName, whatsapp } from '../../src/lib/server/http.ts';

test('nomor pesanan dan kode kedua produk menggunakan alfabet yang mudah dibaca', () => {
  const alphabet = '[23456789ABCDEFGHJKLMNPQRSTUVWXYZ]';
  for (let sample = 0; sample < 64; sample++) {
    assert.match(orderNumber(), new RegExp('^ORD-' + alphabet + '{6}$'));
    for (const prefix of ['ST', 'UM']) {
      const code = accessCode(prefix);
      assert.match(code, new RegExp('^' + prefix + '-' + alphabet + '{4}-' + alphabet + '{4}$'));
      assert.equal(normalizeCode(code), code.replaceAll('-', ''));
    }
  }
});

test('normalisasi menerima huruf kecil, spasi, dan tanda hubung', () => {
  assert.equal(normalizeCode(' st-ab23  cd45 '), 'STAB23CD45');
});

test('formulir menerima identitas valid dan memeriksa batas panjang', () => {
  assert.equal(email.parse(' Pembeli@EXAMPLE.ORG '), 'pembeli@example.org');
  assert.equal(email.safeParse('alamat belum lengkap').success, false);
  assert.equal(fullName.parse('  Pembeli Uji  '), 'Pembeli Uji');
  assert.equal(fullName.safeParse('A'.repeat(100)).success, true);
  assert.equal(fullName.safeParse('A'.repeat(101)).success, false);
  assert.equal(fullName.safeParse(' ').success, false);
  assert.equal(whatsapp.safeParse('6281234567890').success, true);
  assert.equal(whatsapp.safeParse('nomor telepon').success, false);
});
