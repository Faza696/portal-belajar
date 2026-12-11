import { existsSync, readFileSync } from 'node:fs';
import { join, relative, sep } from 'node:path';
import { isMap, isSeq, LineCounter, parseDocument } from 'yaml';
import { bankSoalSchema, type Soal } from './soal-schema.js';
import { parseAnswerNumber } from '../src/lib/answer-number.js';
import { checkImages, checkResult, checkText, filesUnder, mode, report, root, selectedLessons } from './validation.mjs';

// Python verifiers are spawned from validation.mjs and inherit this env;
// force UTF-8 so Windows consoles do not raise UnicodeEncodeError.
process.env.PYTHONUTF8 ??= '1';
process.env.PYTHONIOENCODING ??= 'utf-8';
const validationMode = mode();
const preview = validationMode === 'pratinjau';
const content = join(root, 'content');
const expectedGroups = new Map<string, Set<string>>();
for (const key of selectedLessons(validationMode)) {
  const [site, matkul, bab, subbab] = key.split('/');
  const chapterKey = `${site}/${matkul}/${bab}`;
  if (!expectedGroups.has(chapterKey)) expectedGroups.set(chapterKey, new Set());
  expectedGroups.get(chapterKey)?.add(subbab);
}
const files = filesUnder(content, ['.yaml', '.yml']).filter((file) => {
  const [site, matkul, folder, filename, ...extra] = relative(content, file).split(sep);
  if (folder !== 'soal') return false;
  if (validationMode === 'produksi') return true;
  return filename && extra.length === 0 && expectedGroups.has(`${site}/${matkul}/${filename.replace(/\.ya?ml$/, '')}`);
});
const seenIds = new Set<string>();
const seenChapters = new Set<string>();
let questionCount = 0;

if (!files.length) report(content, 1, 'Tidak ada bank soal YAML.');
for (const file of files) validateBank(file);
for (const chapterKey of expectedGroups.keys()) {
  if (!seenChapters.has(chapterKey)) {
    const [site, matkul, bab] = chapterKey.split('/');
    report(join(content, site, matkul, 'soal', `${bab}.yaml`), 1, 'Bank soal tidak ditemukan.');
  }
}
if (!process.exitCode) console.log(`${questionCount} soal dalam ${files.length} bank lolos (${validationMode}).`);

function validateBank(file: string) {
  const [site, matkul, , filename, ...extra] = relative(content, file).split(sep);
  if (!filename || extra.length || !/^\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.ya?ml$/.test(filename)) {
    return report(file, 1, 'Gunakan soal/<NN-slug-bab>.yaml.');
  }
  const bab = filename.replace(/\.ya?ml$/, '');
  const chapterKey = `${site}/${matkul}/${bab}`;
  if (seenChapters.has(chapterKey)) report(file, 1, `Bank soal ${bab} berulang.`);
  seenChapters.add(chapterKey);

  const lineCounter = new LineCounter();
  const doc = parseDocument(readFileSync(file, 'utf8'), { lineCounter });
  if (doc.errors.length) {
    for (const error of doc.errors) report(file, lineCounter.linePos(error.pos[0]).line, error.message);
    return;
  }

  const items = isSeq(doc.contents) ? doc.contents.items : [];
  const line = (index: number, field?: string) => {
    const item = items[index];
    if (!isMap(item)) return 1;
    const range = field ? item.items.find(({ key }) => isScalarKey(key, field))?.key : undefined;
    const start = range && typeof range === 'object' && 'range' in range && Array.isArray(range.range)
      ? Number(range.range[0]) : item.range?.[0] ?? 0;
    return lineCounter.linePos(start).line;
  };
  let json: unknown;
  try {
    json = doc.toJS();
  } catch (error) {
    return report(file, 1, `Bank YAML tidak dapat dibaca: ${String(error)}`);
  }
  const expected = expectedGroups.get(chapterKey);
  const selectedIndices: number[] = [];
  if (expected && Array.isArray(json)) {
    json = json.filter((row, index) => {
      const selected = expected.has(row?.subbab) && (!preview || row.gratis === true);
      if (selected) selectedIndices.push(index);
      return selected;
    });
  }
  const originalIndex = (index: number) => selectedIndices[index] ?? index;
  const result = bankSoalSchema.safeParse(json);
  if (!result.success) {
    for (const issue of result.error.issues) {
      const [index, field] = issue.path;
      report(file, typeof index === 'number' ? line(originalIndex(index), typeof field === 'string' ? field : undefined) : 1,
        `${issue.path.join('.') || 'bank soal'}: ${issue.message}`);
    }
    return;
  }

  const groups = new Map<string, { questions: Soal[]; line: number }>();
  const subbabByNumber = new Map<string, string>();
  const numberBySubbab = new Map<string, string>();
  questionCount += result.data.length;
  for (const [selectedIndex, question] of result.data.entries()) {
    const index = originalIndex(selectedIndex);
    const { id, subbab, hasil, hitungan } = question;
    const idLine = line(index, 'id');
    const [prefix, chapterNumber, subbabNumber] = id.split('-');
    const prefixes: Readonly<Record<string, string>> = { 'aljabar-linier': 'al', kalkulus: 'kal', msp: 'msp', 'bahasa-indonesia': 'bi', pancasila: 'pan', ppkn: 'pkn', agama: 'pai' };
    const expectedPrefix = prefixes[matkul];
    if (expectedPrefix && prefix !== expectedPrefix) report(file, idLine, `Awalan ID untuk ${matkul} harus ${expectedPrefix}.`);
    if (chapterNumber !== bab.slice(0, 2)) report(file, idLine, 'Nomor bab di ID berbeda dari bank soal.');
    if (seenIds.has(id)) report(file, idLine, `ID soal berulang: ${id}.`);
    seenIds.add(id);
    if ((subbabByNumber.has(subbabNumber) && subbabByNumber.get(subbabNumber) !== subbab) ||
        (numberBySubbab.has(subbab) && numberBySubbab.get(subbab) !== subbabNumber)) {
      report(file, idLine, 'Nomor subbab pada ID harus memetakan ke satu slug subbab dalam bab ini.');
    }
    subbabByNumber.set(subbabNumber, subbab);
    numberBySubbab.set(subbab, subbabNumber);
    if (!groups.has(subbab)) {
      groups.set(subbab, { questions: [], line: idLine });
      if (!existsSync(join(content, site, matkul, 'materi', bab, `${subbab}.mdx`))) {
        report(file, line(index, 'subbab'), `Referensi materi ${bab}/${subbab}.mdx tidak ditemukan.`);
      }
    }
    groups.get(subbab)?.questions.push(question);
    for (const field of ['soal', 'jawaban', 'pembahasan', 'petunjuk'] as const) {
      const value = question[field];
      if (value) checkQuestionText(value, file, line(index, field));
    }
    for (const choice of question.pilihan) checkQuestionText(choice, file, line(index, 'pilihan'));
    if (hasil !== undefined) {
      checkResult({ file, line: line(index, 'hasil'), matkul, bab, subbab, id, hasil });
      const shownAnswer = question.tipe === 'pg'
        ? question.pilihan[question.jawaban.charCodeAt(0) - 65] : question.jawaban;
      const shownNumber = parseAnswerNumber(shownAnswer);
      const verifiedNumber = parseAnswerNumber(String(hasil));
      if (verifiedNumber !== null && (question.tipe === 'isian' || (question.tipe === 'pg' && shownNumber !== null)) &&
          shownNumber !== verifiedNumber) {
        report(file, line(index, 'jawaban'), 'Jawaban numerik berbeda dari hasil yang diverifikasi.');
      }
    } else if (hitungan !== false) {
      report(file, idLine, 'Isi hasil hitungan, atau tandai soal konseptual dengan hitungan: false.');
    } else if (question.tipe === 'isian' && parseAnswerNumber(question.jawaban) !== null) {
      report(file, idLine, 'Isian dengan jawaban numerik wajib memiliki hasil hitungan.');
    }
  }

  // Anti-bloat policy: a curated chapter may hold as few as 4 sharp
  // questions (pra-UTS 4-6, UAS/MSP 8-20). Schema, unique IDs, options,
  // keys, pembahasan, and Python verifier checks above stay fully strict;
  // there is no answer-letter distribution rule, so small banks cannot
  // hit a key-distribution false positive.
  if (validationMode === 'produksi' && result.data.length < 4) report(file, 1, 'Setiap bab membutuhkan minimal 4 soal.');
  for (const subbab of expected ?? []) {
    if (!groups.has(subbab)) report(file, 1, `Soal untuk subbab ${subbab} tidak ditemukan.`);
  }
  for (const [subbab, group] of groups) {
    const levels = [1, 2, 3].map((level) => group.questions.filter((question) => question.tingkat === level).length);
    if (preview && (group.questions.length !== 3 || levels.some((level) => level !== 1))) {
      report(file, group.line, `Pratinjau subbab ${subbab} membutuhkan tepat 3 soal gratis dengan distribusi 1/1/1 untuk tingkat 1/2/3.`);
    } else if (!preview && group.questions.length >= 10 && (levels[0] < 1 || levels[1] < 2 || levels[2] < 1)) {
      // Level spread is only enforced once a subbab is large enough to
      // satisfy it; curated subbabs below 5 questions stay free-form,
      // while every expected subbab must still appear (checked above).
      report(file, group.line, `Subbab ${subbab} dengan 10 soal atau lebih membutuhkan minimal 1/2/1 untuk tingkat 1/2/3.`);
    }
  }
}

function isScalarKey(value: unknown, field: string) {
  return value !== null && typeof value === 'object' && 'value' in value && value.value === field;
}

function checkQuestionText(value: string, file: string, line: number) {
  checkText(value, file, line);
  checkImages(value, file, line);
}
