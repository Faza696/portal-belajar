import type { Metadata } from 'next';
import { RootProvider } from 'fumadocs-ui/provider/next';
import type { ReactNode } from 'react';
import { formatRupiah, SITE, site } from '@/config/sites';
import { TopLoadingBar } from '@/components/ui/top-loading-bar';
import '@fontsource-variable/inter';
import '@fontsource-variable/jetbrains-mono';
import '@fontsource-variable/plus-jakarta-sans';
import 'katex/dist/katex.min.css';
import './globals.css';
import './portal.css';

const siteUrl = process.env.NEXT_PUBLIC_SITE_URL;
const description = `Catatan kuliah ${site.name} berbahasa jernih, contoh terverifikasi, latihan auto-cek, dan persiapan UAS lengkap. Akses penuh sekali bayar ${formatRupiah(site.price)}.`;

export const metadata: Metadata = {
  ...(siteUrl ? { metadataBase: new URL(siteUrl) } : {}),
  title: { default: site.name, template: `%s | ${site.name}` },
  description,
  icons: {
    icon: [{ url: '/icon.svg', type: 'image/svg+xml' }],
    apple: [{ url: '/apple-icon.png', sizes: '180x180', type: 'image/png' }],
  },
  openGraph: {
    type: 'website',
    locale: 'id_ID',
    siteName: site.name,
    title: site.name,
    description,
  },
  twitter: {
    card: 'summary',
    title: site.name,
    description,
  },
};

export default function Layout({ children }: { children: ReactNode }) {
  return <html lang="id" data-site={SITE} suppressHydrationWarning>
    <body className="portal flex min-h-screen flex-col">
      <a className="skip-link" href="#konten-utama">Lewati ke konten utama</a>
      <TopLoadingBar />
      <RootProvider search={{ enabled: false }}>{children}</RootProvider>
    </body>
  </html>;
}
