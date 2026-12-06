import { existsSync, readdirSync } from 'node:fs';
import { dirname, extname, join, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

export const root = fileURLToPath(new URL('../', import.meta.url));
const previewSubbab = 'statistika/msp/07-penarikan-sampel/teorema-limit-pusat';
const pilotLessons = [
  previewSubbab,
  'statistika/aljabar-linier/07-kombinasi-span-dan-basis/kombinasi-linier',
  'statistika/kalkulus/07-aplikasi-integral/luas-antara-dua-kurva',
];

export function mode() {
  const args = process.argv.slice(2);
  if (args.length === 0) return 'produksi';
  if (args.length === 1 && args[0] === '--preview') return 'pratinjau';
  if (args.length === 1 && args[0] === '--pilot') return 'pilot';
  console.error('Gunakan tanpa argumen, --preview, atau --pilot.');
  process.exit(1);
}

export function selectedLessons(mode) {
  if (mode === 'pratinjau') return [previewSubbab];
  if (mode === 'pilot') return pilotLessons;
  return [];
}

export function filesUnder(dir, extensions) {
  if (!existsSync(dir)) return [];
  return readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) return filesUnder(path, extensions);
    return entry.isFile() && extensions.includes(extname(path)) ? [path] : [];
  }).sort();
}

export function report(file, line, message) {
  console.error(`${relative(root, file)}:${line}: ${message}`);
  process.exitCode = 1;
}

const banned = /\b(?:sisanya sama|langsung diperoleh|dibiarkan sebagai latihan|tugas melengkapi|tanyakan ke ai)\b/giu;
const placeholder = /\b(?:TODO|TBD|lorem|isi nanti|xxx)\b/giu;

export function checkText(value, file, line = 1) {
  const prose = maskCode(value);
  for (const pattern of [banned, placeholder]) {
    for (const match of prose.matchAll(pattern)) {
      report(file, line + lineAt(prose, match.index) - 1, `Frasa atau placeholder: ${match[0]}`);
    }
  }
}

export function lineAt(value, index) {
  return value.slice(0, index).split('\n').length;
}

export function maskCode(value) {
  let fence = '';
  const mask = (code) => code.replace(/[^\r\n]/g, ' ');
  return value.split('\n').map((line) => {
    const marker = /^ {0,3}(`{3,}|~{3,})(.*)$/.exec(line);
    if (fence) {
      if (marker && marker[1].startsWith(fence) && !marker[2].trim()) fence = '';
      return mask(line);
    }
    if (marker) {
      fence = marker[1];
      return mask(line);
    }
    return line.replace(/(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)/g, mask);
  }).join('\n');
}

export function checkImages(value, file, startLine = 1) {
  const imageLinks = /!\[[^\]\n]*\]\(<?([^\s)>]+)>?(?:\s+["'][^\n]*?["'])?\)|<(?:img|Image|Gambar)\b[^>]*?\bsrc\s*=\s*(?:\{\s*)?["']([^"']+)["']/gi;
  for (const match of maskCode(value).matchAll(imageLinks)) {
    const target = match[1] ?? match[2];
    const line = startLine + lineAt(value, match.index) - 1;
    if (/^data:/i.test(target)) {
      report(file, line, 'Gambar data URI tidak diizinkan.');
      continue;
    }
    if (/^(?:https?:)?\/\//i.test(target)) continue;
    try {
      const local = decodeURIComponent(target.split(/[?#]/, 1)[0]);
      let path;
      if (local.startsWith('/materi-berbayar/')) {
        const rel = relative(join(root, 'content'), file);
        const first = rel.split(/[\\/]/)[0];
        const site = first && !first.startsWith('..') ? first : 'statistika';
        path = resolve(root, 'content', site, 'aset-berbayar', local.slice('/materi-berbayar/'.length));
      } else {
        path = local.startsWith('/') ? resolve(root, 'public', `.${local}`) : resolve(dirname(file), local);
      }
      if (!existsSync(path) || !extname(path)) report(file, line, `Gambar tidak ditemukan: ${target}`);
    } catch {
      report(file, line, `Tautan gambar tidak valid: ${target}`);
    }
  }
}

const verification = new Map();

export function checkResult({ matkul, bab, subbab, id, hasil, file, line }) {
  const script = join(root, 'scripts', 'verify', matkul, `${bab.slice(0, 2)}_${subbab}.py`);
  if (!verification.has(script)) verification.set(script, runVerifier(script));
  const { results, error } = verification.get(script);
  if (error) {
    report(file, line, error);
  } else if (!Object.hasOwn(results, id)) {
    report(file, line, `ID ${id} belum dicakup oleh ${relative(root, script)}.`);
  } else if (String(results[id]).trim() !== String(hasil).trim()) {
    report(file, line, `Hasil ${id} berbeda: konten ${hasil}, verifikasi ${results[id]}.`);
  }
}

function runVerifier(script) {
  const name = relative(root, script);
  if (!existsSync(script)) return { error: `Skrip verifikasi belum ada: ${name}` };
  for (const [command, ...args] of [['python'], ['py', '-3'], ['python3']]) {
    const run = spawnSync(command, [...args, script], { encoding: 'utf8', cwd: root, timeout: 30_000 });
    if (run.error?.code === 'ENOENT') continue;
    if (run.error || run.status !== 0) {
      return { error: `Verifikasi gagal (${name}): ${run.error?.message ?? (run.stderr.trim() || run.status)}` };
    }
    try {
      const results = JSON.parse(run.stdout);
      if (results === null || typeof results !== 'object' || Array.isArray(results) ||
          Object.values(results).some((value) => !['number', 'string'].includes(typeof value))) throw new Error();
      return { results };
    } catch {
      return { error: `Skrip ${name} harus menghasilkan objek JSON ID ke hasil.` };
    }
  }
  return { error: 'Python 3 tidak ditemukan.' };
}
