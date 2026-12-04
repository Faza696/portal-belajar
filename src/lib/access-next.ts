export function normalizeAccessNext(value?: string | null) {
  if (!value || value.length > 1024 || /[\\\u0000-\u0020\u007f]/.test(value)) return '/belajar';
  if (!/^\/(?:belajar|latihan)(?:\/|\?|$)/.test(value)) return '/belajar';
  const url = new URL(value, 'https://localhost');
  if (!/^\/(?:belajar|latihan)(?:\/|$)/.test(url.pathname) || /%(?:2f|5c|25)/i.test(url.pathname)) return '/belajar';
  return url.pathname + url.search;
}