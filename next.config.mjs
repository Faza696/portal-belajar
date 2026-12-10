import { createMDX } from 'fumadocs-mdx/next';
import { PHASE_DEVELOPMENT_SERVER, PHASE_PRODUCTION_BUILD } from 'next/constants.js';
import { generateFreeRoutes } from './scripts/generate-free-routes.mjs';

const site = process.env.SITE === 'umum' ? 'umum' : 'statistika';

const config = createMDX()({
  ...(process.env.PORTAL_REVIEW_ISOLATED === '1' && { distDir: '.dev-d/review-next' }),
  reactStrictMode: true,
  poweredByHeader: false,
  experimental: {
    cpus: 1,
  },
  outputFileTracingIncludes: {
    '/**': [
      `./content/${site}/*/soal/*.yaml`,
      `./content/${site}/*/soal/*.yml`,
      `./content/${site}/aset-berbayar/**`,
    ],
  },
});

export default function nextConfig(phase) {
  if (phase === PHASE_DEVELOPMENT_SERVER || phase === PHASE_PRODUCTION_BUILD) {
    generateFreeRoutes(site);
  }
  return config;
}
