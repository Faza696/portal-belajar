import { spawn } from 'node:child_process';
import { randomBytes } from 'node:crypto';
import { once } from 'node:events';
import { mkdir } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';
import { createFixtureServer, fixtureKey } from './test/supabase-fixture.mjs';

const require = createRequire(import.meta.url);
const project = fileURLToPath(new URL('../', import.meta.url));
const scratch = join(project, '.dev-d', 'review-fase-4');
const host = '127.0.0.1';
const port = Number(process.env.PORTAL_REVIEW_PORT ?? 3414);
if (!Number.isInteger(port) || port < 1 || port > 65535) throw new Error('Port review tidak valid.');
const useBuild = process.argv.includes('--built');
const url = `http://${host}:${port}`;
const password = randomBytes(9).toString('base64url');
const secret = () => randomBytes(32).toString('base64url');
const sample = join(scratch, 'bukti-simulasi.png');
const sampleSvg = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="480" height="240">
  <rect width="480" height="240" fill="#eef5f8"/>
  <rect x="40" y="42" width="400" height="156" rx="16" fill="#fff" stroke="#00618a"/>
  <text x="240" y="116" text-anchor="middle" font-size="34" font-family="sans-serif" fill="#003d58">SIMULASI</text>
  <text x="240" y="154" text-anchor="middle" font-size="18" font-family="sans-serif" fill="#003d58">Contoh unggahan Fase 4</text>
</svg>`);

await mkdir(scratch, { recursive: true });
await sharp(sampleSvg).png().toFile(sample);

const fixture = createFixtureServer();
fixture.listen(0, host);
await once(fixture, 'listening');

try {
  const command = useBuild ? ['start'] : ['dev', '--webpack'];
  const app = spawn(process.execPath, [require.resolve('next/dist/bin/next'), ...command, '--hostname', host, '--port', String(port)], {
    cwd: project,
    stdio: 'inherit',
    env: {
      ...process.env,
      NODE_ENV: useBuild ? 'production' : 'development',
      TEMP: scratch,
      TMP: scratch,
      NEXT_TELEMETRY_DISABLED: '1',
      SITE: 'statistika',
      NEXT_PUBLIC_SITE_URL: url,
      SUPABASE_URL: `http://${host}:${fixture.address().port}`,
      SUPABASE_SERVICE_ROLE_KEY: fixtureKey,
      ACCESS_JWT_SECRET: secret(),
      ADMIN_PASSWORD: password,
      ADMIN_JWT_SECRET: secret(),
      PROOF_RETENTION_SECRET: '',
      QRIS_TEST_MODE: 'true',
      QRIS_RECIPIENT: '',
      EMAIL_MODE: 'log',
      SMTP_HOST: '',
      SMTP_PORT: '',
      SMTP_USER: '',
      SMTP_PASS: '',
      TELEGRAM_BOT_TOKEN: '',
      TELEGRAM_CHAT_ID: '',
      OWNER_WHATSAPP: '',
      TRUSTED_CLIENT_IP_HEADER: '',
    },
  });
  const stop = () => app.kill();
  process.once('SIGINT', stop);
  process.once('SIGTERM', stop);

  console.log(`\nSimulasi Fase 4 · tunggu pesan Ready, lalu buka ${url}/beli`);
  console.log(`Admin  ${url}/admin\nSandi sementara  ${password}`);
  console.log(`Gambar unggahan simulasi  ${sample}`);
  console.log('Gunakan nama dan email contoh. Hasil email muncul di terminal ini. Ctrl+C untuk berhenti.\n');

  try {
    const [code, signal] = await once(app, 'exit');
    process.exitCode = code ?? (signal ? 130 : 1);
  } finally {
    process.off('SIGINT', stop);
    process.off('SIGTERM', stop);
  }
} finally {
  fixture.close();
  fixture.closeAllConnections();
}
