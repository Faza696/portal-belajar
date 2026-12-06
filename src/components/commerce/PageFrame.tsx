import type { ReactNode } from 'react';
import { SiteHeader } from '@/components/ui/site-header';
import styles from './commerce.module.css';

export function PageFrame({ title, children, description, wide }: {
  title: string; description?: string; wide?: boolean; children: ReactNode;
}) {
  return <><SiteHeader /><main id="konten-utama" className={wide ? styles.wide : styles.page}>
    <header className="page-intro"><h1>{title}</h1>{description && <p>{description}</p>}</header>
    {children}
  </main></>;
}
