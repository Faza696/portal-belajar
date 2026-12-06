import { createMDX } from 'fumadocs-mdx/next';
import { PHASE_DEVELOPMENT_SERVER, PHASE_PRODUCTION_BUILD } from 'next/constants.js';
import { generateFreeRoutes } from './scripts/generate-free-routes.mjs';

const config = createMDX()({
  ...(process.env.PORTAL_REVIEW_ISOLATED === '1' && { distDir: '.dev-d/review-next' }),
  reactStrictMode: true,
  poweredByHeader: false,
  experimental: {
    webpackMemoryOptimizations: true,
    cpus: 1,
  },
  outputFileTracingIncludes: {
    '/**': ['./content/*/*/soal/*.yaml', './content/*/*/soal/*.yml', './content/*/aset-berbayar/**'],
  },
});

export default function nextConfig(phase) {
  if (phase === PHASE_DEVELOPMENT_SERVER || phase === PHASE_PRODUCTION_BUILD) {
    generateFreeRoutes(process.env.SITE === 'umum' ? 'umum' : 'statistika');
  }
  return config;
}
