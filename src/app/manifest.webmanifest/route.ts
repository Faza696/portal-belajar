import { site } from '@/config/sites';

export function GET() {
  return new Response(JSON.stringify({
    id: '/admin',
    name: 'Admin ' + site.name,
    short_name: 'Admin',
    start_url: '/admin',
    scope: '/admin',
    display: 'standalone',
    lang: 'id',
    theme_color: '#142135',
    background_color: '#fafafa',
    icons: [192, 512].map((size) => ({
      src: '/admin-assets/icon-' + size + '.png',
      sizes: size + 'x' + size,
      type: 'image/png',
    })),
  }), { headers: { 'Content-Type': 'application/manifest+json' } });
}
