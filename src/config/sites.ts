export const SITES = {
  statistika: {
    name: 'Ruang Statistika', productSlug: 'paket-statistika', codePrefix: 'ST', price: 2000,
    qrisImage: '/qris/qris-statistika.png',
    qrisRecipient: 'Vandy Creative Creator',
    courses: [
      { slug: 'kalkulus', title: 'Kalkulus I', color: 'blue' },
      { slug: 'aljabar-linier', title: 'Aljabar Linier', color: 'violet' },
      { slug: 'msp', title: 'Metode Statistika Parametrik', color: 'teal' },
    ],
  },
  umum: {
    name: 'Ruang Umum', productSlug: 'paket-umum', codePrefix: 'UM', price: 2000,
    qrisImage: '/qris/qris-umum.png',
    qrisRecipient: '',
    courses: [
      { slug: 'agama', title: 'Pendidikan Agama', color: 'emerald' },
      { slug: 'ppkn', title: 'Pendidikan Kewarganegaraan', color: 'red' },
      { slug: 'pancasila', title: 'Pancasila', color: 'amber' },
      { slug: 'bahasa-indonesia', title: 'Bahasa Indonesia', color: 'sky' },
    ],
  },
} as const;

export const SITE = process.env.SITE === 'umum' ? 'umum' : 'statistika';
export const site = SITES[SITE];
export const formatRupiah = (amount: number) => `Rp${amount.toLocaleString('id-ID')}`;
