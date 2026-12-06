'use client';

import { usePathname } from 'next/navigation';
import { useEffect, useRef, useState } from 'react';

// Garis progres tipis di tepi atas viewport: mulai segera saat tautan
// internal diklik, menetes perlahan ke 90%, lalu tuntas saat rute berganti.
export function TopLoadingBar() {
  const pathname = usePathname();
  const [progress, setProgress] = useState(0);
  const [visible, setVisible] = useState(false);
  const trickle = useRef<number | undefined>(undefined);
  const safety = useRef<number | undefined>(undefined);
  const doneTimer = useRef<number | undefined>(undefined);
  const prevPathname = useRef(pathname);
  const visibleRef = useRef(false);

  useEffect(() => {
    function stopTimers() {
      window.clearInterval(trickle.current);
      window.clearTimeout(safety.current);
      window.clearTimeout(doneTimer.current);
    }

    function onClick(event: MouseEvent) {
      if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      const anchor = (event.target as HTMLElement | null)?.closest?.('a[href]');
      if (!anchor || anchor.hasAttribute('download')) return;
      if (anchor.getAttribute('target') === '_blank') return;
      const href = anchor.getAttribute('href');
      if (!href || href.startsWith('#')) return;
      let url: URL;
      try {
        url = new URL(href, window.location.href);
      } catch {
        return;
      }
      if (url.origin !== window.location.origin) return;
      if (url.pathname === window.location.pathname) return;

      stopTimers();
      visibleRef.current = true;
      setVisible(true);
      setProgress(12);
      trickle.current = window.setInterval(() => {
        setProgress((value) => (value >= 90 ? value : value + (90 - value) * 0.12));
      }, 120);
      // Pengaman: jangan biarkan garis menggantung bila navigasi batal.
      safety.current = window.setTimeout(() => {
        window.clearInterval(trickle.current);
        setProgress(100);
        doneTimer.current = window.setTimeout(() => {
          visibleRef.current = false;
          setVisible(false);
          setProgress(0);
        }, 250);
      }, 5000);
    }

    document.addEventListener('click', onClick, true);
    return () => {
      document.removeEventListener('click', onClick, true);
      stopTimers();
    };
  }, []);

  useEffect(() => {
    if (prevPathname.current === pathname) return;
    prevPathname.current = pathname;
    if (!visibleRef.current) return;

    window.clearInterval(trickle.current);
    window.clearTimeout(safety.current);
    window.clearTimeout(doneTimer.current);
    setProgress(100);
    doneTimer.current = window.setTimeout(() => {
      visibleRef.current = false;
      setVisible(false);
      setProgress(0);
    }, 250);
  }, [pathname]);

  if (!visible) return null;
  return (
    <div
      aria-hidden="true"
      style={{
        position: 'fixed',
        top: 0,
        left: 0,
        height: 3,
        width: `${progress}%`,
        background: 'linear-gradient(90deg, #0d9488 0%, #10b981 65%, #f59e0b 100%)',
        boxShadow: '0 0 8px var(--primary, #0d9488)',
        zIndex: 9999,
        opacity: progress >= 100 ? 0 : 1,
        transition: 'width .18s ease, opacity .25s ease',
        pointerEvents: 'none',
      }}
    />
  );
}
