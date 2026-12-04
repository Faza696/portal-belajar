export const adminTabs = [
  { key: 'pending', label: 'Pesanan Masuk' },
  { key: 'history', label: 'Riwayat' },
  { key: 'licenses', label: 'Lisensi' },
  { key: 'manual', label: 'Buat Kode Manual' },
  { key: 'stats', label: 'Statistik' },
  { key: 'settings', label: 'Pengaturan' },
] as const;

export type AdminTab = (typeof adminTabs)[number]['key'];
