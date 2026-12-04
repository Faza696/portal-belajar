import type { Metadata } from 'next';
import { RootProvider } from 'fumadocs-ui/provider/next';
import type { ReactNode } from 'react';
import { site } from '@/config/sites';
import '@fontsource-variable/inter';
import '@fontsource-variable/jetbrains-mono';
import '@fontsource-variable/plus-jakarta-sans';
import './globals.css';
import './portal.css';
import 'katex/dist/katex.min.css';

export const metadata: Metadata = {
  title: { default: site.name, template: `%s | ${site.name}` },
  description: 'Materi kuliah dan latihan dengan pembahasan langkah demi langkah.',
};

export default function Layout({ children }: { children: ReactNode }) {
  return <html lang="id" suppressHydrationWarning>
    <body className="portal flex min-h-screen flex-col">
      <a className="skip-link" href="#konten-utama">Lewati ke konten utama</a>
      <RootProvider search={{ enabled: false }}>{children}</RootProvider>
    </body>
  </html>;
}
