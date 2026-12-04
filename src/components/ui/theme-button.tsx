'use client';
import { useTheme } from 'next-themes';
import { SunMoon } from 'lucide-react';

export function ThemeButton() {
  const { resolvedTheme, setTheme } = useTheme();
  return <button className="theme-button" type="button" aria-label="Ganti tema" onClick={() => setTheme(resolvedTheme === 'dark' ? 'light' : 'dark')}><SunMoon size={20} aria-hidden /></button>;
}
