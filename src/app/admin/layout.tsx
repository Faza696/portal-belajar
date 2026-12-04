import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Admin',
  robots: { index: false, follow: false },
  referrer: 'no-referrer',
  manifest: '/manifest.webmanifest',
  icons: { apple: '/admin-assets/icon-192.png' },
};

export default function AdminLayout({ children }: { children: ReactNode }) {
  return children;
}
