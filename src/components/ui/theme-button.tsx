'use client';

import { useEffect, useState } from 'react';
import { useTheme } from 'next-themes';
import { SunMoon } from 'lucide-react';

export function ThemeButton() {
  const { resolvedTheme, setTheme } = useTheme();
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
  }, []);

  const nextLabel = mounted
    ? (resolvedTheme === 'dark' ? 'Ganti ke mode terang' : 'Ganti ke mode gelap')
    : 'Ganti tema';

  return (
    <button
      className="theme-button"
      type="button"
      aria-label={nextLabel}
      title={nextLabel}
      onClick={() => setTheme(resolvedTheme === 'dark' ? 'light' : 'dark')}
    >
      <SunMoon size={20} aria-hidden />
    </button>
  );
}
