import type { Metadata } from 'next';
import { PageFrame } from '@/components/commerce/PageFrame';
import { site } from '@/config/sites';
import styles from '@/components/commerce/commerce.module.css';

export const metadata: Metadata = {
  title: 'Ketentuan',
  description: 'Ketentuan penggunaan, pembelian akses, dan kebijakan layanan portal belajar.',
  openGraph: { title: 'Ketentuan', description: 'Ketentuan penggunaan, pembelian akses, dan kebijakan layanan portal belajar.' },
};

export default function TermsPage() {
  const phone = process.env.OWNER_WHATSAPP;
  return <PageFrame title="Ketentuan" description={site.name} wide>
    <div className={styles.stack}>
      <section className={styles.panel}><h2>Data pembelian</h2>
        <p>Portal menyimpan nama, email, nomor WhatsApp jika kamu mengisinya, beserta foto bukti pembayaran. Kami menggunakan data tersebut untuk mencocokkan pembayaran, mengirim kode akses, dan membantu jika ada masalah dengan pesanan. Nomor WhatsApp hanya dipakai sebagai kontak cadangan bila email gagal.</p>
        <p>Foto bukti hanya dapat dilihat oleh admin dan dihapus paling lambat 30 hari setelah pesanan diproses. Sertakan nominal, waktu, dan referensi transaksi pada foto. Tutupi informasi lain seperti saldo rekening.</p>
      </section>
      <section className={styles.panel}><h2>Kode akses</h2>
        <p>Kode akses bersifat pribadi dan berlaku untuk satu perangkat. Portal menyimpan pengenal browser yang kamu gunakan untuk masuk. Hubungi admin jika kamu perlu pindah perangkat atau memakai browser lain. Simpan kode dan jangan bagikan ke orang lain.</p>
      </section>
      <section className={styles.panel}><h2>Pengembalian dana</h2>
        <p>Pengembalian dana tersedia jika terjadi kesalahan sistem.</p>
        {phone && /^62\d{8,13}$/.test(phone) && <a className="action" href={`https://wa.me/${phone}`} target="_blank" rel="noopener noreferrer">Hubungi admin melalui WhatsApp</a>}
      </section>
    </div>
  </PageFrame>;
}
