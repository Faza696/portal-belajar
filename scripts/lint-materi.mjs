import { existsSync, readFileSync } from 'node:fs';
import { basename, join, relative, sep } from 'node:path';
import { parse } from 'yaml';
import { checkImages, checkResult, checkText, filesUnder, lineAt, maskCode, mode, report, root, selectedLessons } from './validation.mjs';

const sectionsUmum = [
  /^(?:tujuan(?: pembelajaran)?|tujuan belajar)$/,
  /^(?:gambaran singkat|gambaran|intuisi|gambaran dan intuisi)$/,
  /^(?:konsep dan kaidah inti|konsep inti|kaidah inti|definisi(?: formal)?)$/,
  /^(?:bedah kasus|contoh(?: soal)?)$/,
  /^(?:jebakan umum|kesalahan umum)$/,
  /^ringkasan$/,
  /^latihan(?: soal)?$/,
];
const sections = [
  /^(?:tujuan(?: pembelajaran)?|tujuan belajar)$/,
  /^prasyarat$/,
  /^(?:gambaran|intuisi|gambaran dan intuisi|gambaran\/intuisi)$/,
  /^definisi(?: formal)?$/,
  /^(?:teorema|sifat|rumus)(?:\s*(?:\/|,|dan)\s*(?:teorema|sifat|rumus))*$/,
  /^prosedur(?: langkah demi langkah)?$/,
  /^contoh(?: soal)?$/,
  /^kesalahan umum$/,
  /^ringkasan$/,
  /^latihan(?: soal)?$/,
];
const validationMode = mode();
const preview = validationMode === 'pratinjau';
const content = join(root, 'content');
const files = validationMode === 'produksi'
  ? filesUnder(content, ['.mdx']).filter((file) => relative(content, file).split(sep)[2] === 'materi')
  : selectedLessons(validationMode).map((key) => {
    const [site, matkul, bab, subbab] = key.split('/');
    return join(content, site, matkul, 'materi', bab, `${subbab}.mdx`);
  });
const ids = new Set();

if (!files.length) report(content, 1, 'Tidak ada file materi MDX.');
for (const file of files) {
  if (existsSync(file)) checkLesson(file);
  else report(file, 1, 'File materi tidak ditemukan.');
}
if (!process.exitCode) console.log(`${files.length} materi lolos (${validationMode}).`);

function checkLesson(file) {
  const [site, matkul, , bab, filename, ...extra] = relative(content, file).split(sep);
  if (!filename || extra.length || !/^\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*$/.test(bab) || !/^[a-z0-9]+(?:-[a-z0-9]+)*\.mdx$/.test(filename)) {
    return report(file, 1, 'Gunakan materi/<NN-slug-bab>/<slug-subbab>.mdx.');
  }
  const subbab = basename(filename, '.mdx');
  const raw = readFileSync(file, 'utf8').replace(/^\uFEFF/, '');
  const front = /^---[ \t]*\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)/.exec(raw);
  if (!front) return report(file, 1, 'Frontmatter YAML wajib ada di awal file.');
  let meta;
  try {
    meta = parse(front[1]);
  } catch (error) {
    return report(file, (error.linePos?.[0]?.line ?? 1) + 1, `Frontmatter YAML: ${error.message}`);
  }
  const nonempty = (value) => typeof value === 'string' && Boolean(value.trim());
  if (!meta || typeof meta !== 'object' || Array.isArray(meta)) return report(file, 2, 'Frontmatter harus berupa objek.');
  const fields = {
    title: nonempty(meta.title), description: nonempty(meta.description), matkul: meta.matkul === matkul,
    bab: Number.isInteger(meta.bab) && meta.bab > 0 && meta.bab === Number(bab.slice(0, 2)),
    urutan: Number.isInteger(meta.urutan) && meta.urutan > 0,
    gratis: typeof meta.gratis === 'boolean' && (!preview || meta.gratis),
    sumber: Array.isArray(meta.sumber) && meta.sumber.length > 0 && meta.sumber.every(nonempty),
    prasyarat: Array.isArray(meta.prasyarat) && meta.prasyarat.every(nonempty),
    estimasi_menit: Number.isInteger(meta.estimasi_menit) && meta.estimasi_menit > 0,
    ujian: meta.ujian === undefined || meta.ujian === 'pra-uts' || meta.ujian === 'uas',
  };
  for (const [key, valid] of Object.entries(fields)) {
    if (!valid) {
      const field = new RegExp(`^${key}:`, 'm').exec(front[1]);
      report(file, field ? lineAt(front[1], field.index) + 1 : 2, `Frontmatter ${key} hilang atau tidak valid.`);
    }
  }
  checkText(raw, file);
  const body = maskCode(raw.slice(front[0].length));
  const offset = lineAt(raw, front[0].length) - 1;
  checkImages(body, file, offset + 1);
  const headings = [...body.matchAll(/^ {0,3}##[ \t]+([^\r\n]+)$/gm)];
  const parts = headings.map((heading, index) => ({
    name: heading[1].trim().replace(/^\d+[.)]\s*/, '').replace(/\s+#+$/, '').toLowerCase(),
    line: offset + lineAt(body, heading.index),
    body: body.slice(heading.index + heading[0].length, headings[index + 1]?.index),
  }));
  const profile = site === 'umum' ? sectionsUmum : sections;
  const indices = parts.map(({ name }) => profile.findIndex((pattern) => pattern.test(name)));
  if (indices.length !== profile.length || indices.some((index, position) => index !== position)) {
    report(file, parts[0]?.line ?? offset + 1, site === 'umum'
      ? 'Tujuh heading ## Ruang Umum wajib ada dan berurutan.'
      : 'Sepuluh heading ## wajib ada dan berurutan sesuai docs/04.');
    return;
  }
  for (const part of parts) if (!part.body.trim()) report(file, part.line, `Bagian ${part.name} kosong.`);
  const required = site === 'umum'
    ? [[2, /<Definisi\b/], [4, /<KesalahanUmum\b/]]
    : [[3, /<Definisi\b/], [4, /<(?:Teorema|Rumus)\b/], [7, /<KesalahanUmum\b/]];
  for (const [index, pattern] of required) {
    if (!pattern.test(parts[index].body)) report(file, parts[index].line, `Komponen wajib untuk bagian ${parts[index].name} belum ada.`);
  }

  const context = { site, matkul, bab, subbab, file };
  checkExamples(parts[site === 'umum' ? 3 : 6], context);
  checkPractice(parts[site === 'umum' ? 6 : 9], context);
}

function prop(tag, name) {
  const match = new RegExp(`(?:^|\\s)${name}\\s*=\\s*(?:"([^"]*)"|'([^']*)'|\\{\\s*(true|false|-?\\d+(?:\\.\\d+)?|"[^"]*"|'[^']*')\\s*\\})`).exec(tag);
  return (match?.[1] ?? match?.[2] ?? match?.[3]?.replace(/^("|')([\s\S]*)\1$/, '$2'))?.trim();
}

function checkExamples(part, context) {
  const levels = new Set();
  const tags = [...part.body.matchAll(/<\/?Contoh\b([^>]*?)>/g)];
  for (let index = 0; index < tags.length; index++) {
    const example = tags[index];
    const line = part.line + lineAt(part.body, example.index) - 1;
    const close = tags[index + 1];
    if (example[0].startsWith('</') || !close?.[0].startsWith('</') || /\/\s*>$/.test(example[0])) {
      report(context.file, line, 'Setiap Contoh harus memiliki tag pembuka dan penutup.');
      continue;
    }
    const solution = part.body.slice(example.index + example[0].length, close.index);
    const umum = context.site === 'umum';
    const okA = umum ? /\b(?:diketahui|kasus)\b/i.test(solution) : /\bdiketahui\b/i.test(solution);
    const okB = umum ? /\b(?:ditanya|pertanyaan)\b/i.test(solution) : /\bditanya\b/i.test(solution);
    const okC = umum ? /\b(?:jawab|analisis|langkah\s+1)\b/i.test(solution) : /\b(?:jawab|langkah\s+1)\b/i.test(solution);
    if (!okA || !okB || !okC) {
      report(context.file, line, 'Pembahasan Contoh harus mencakup Diketahui, Ditanya, serta Jawab atau Langkah 1.');
    }
    index++;
    const id = prop(example[1], 'id');
    const tingkat = prop(example[1], 'tingkat');
    const hasil = prop(example[1], 'hasil');
    const hitungan = prop(example[1], 'hitungan');
    if (hitungan !== 'false' && !/\\boxed\s*\{/.test(solution)) {
      report(context.file, line, 'Tandai jawaban akhir Contoh hitungan dengan \\boxed{...}.');
    }
    if (!id || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/i.test(id)) report(context.file, line, 'Contoh harus memiliki ID statis.');
    else if (ids.has(id)) report(context.file, line, `ID contoh berulang: ${id}.`);
    else ids.add(id);
    if (!['mudah', 'sedang', 'ujian'].includes(tingkat)) report(context.file, line, 'Tingkat contoh harus mudah, sedang, atau ujian.');
    else levels.add(tingkat);
    if (hitungan === 'false' && hasil !== undefined) report(context.file, line, 'Contoh nonhitungan tidak boleh memiliki hasil hitungan.');
    else if (hitungan !== 'false' && !hasil) report(context.file, line, 'Isi hasil hitungan pada Contoh, atau tandai hitungan=false.');
    else if (id && hasil) checkResult({ ...context, id, hasil, line });
  }
  if (levels.size !== 3) report(context.file, part.line, 'Contoh harus mencakup tingkat mudah, sedang, dan ujian.');
}

function checkPractice(part, { file, site, matkul, bab, subbab }) {
  const latihan = [...part.body.matchAll(/<Latihan\b([^>]*?)\/\s*>/g)];
  if (latihan.length !== 1 || prop(latihan[0][1], 'bab') !== bab || prop(latihan[0][1], 'subbab') !== subbab) {
    return report(file, part.line, `Gunakan satu <Latihan bab="${bab}" subbab="${subbab}" /> dengan referensi yang sesuai.`);
  }
  const bank = filesUnder(join(content, site, matkul, 'soal'), ['.yaml', '.yml'])
    .find((path) => basename(path).replace(/\.ya?ml$/, '') === bab);
  if (!bank) return report(file, part.line, `Bank soal ${bab}.yaml tidak ditemukan.`);
  try {
    const entries = parse(readFileSync(bank, 'utf8'));
    const min = preview ? 3 : 5;
    const rows = Array.isArray(entries) ? entries.filter((row) => row?.subbab === subbab && (!preview || row.gratis === true)) : [];
    const ids = new Set(rows.map((row) => row.id).filter(Boolean));
    if (preview && rows.length !== min) report(file, part.line, `Pratinjau membutuhkan tepat ${min} soal gratis untuk subbab ${subbab}.`);
    if (ids.size < min) report(file, part.line, `Perlu minimal ${min} soal unik untuk subbab ${subbab}.`);
  } catch (error) {
    report(file, part.line, `Tidak dapat membaca bank soal ${bab}: ${error.message}`);
  }
}
