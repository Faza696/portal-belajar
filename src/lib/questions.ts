import 'server-only';
import { readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { parse } from 'yaml';
import { bankSoalSchema } from '../../scripts/soal-schema';
import { SITE, site } from '@/config/sites';
import { getChapterMeta, resolveExamScope } from '@/config/curriculum';
import { getAccess } from '@/lib/access';

// Keep the bank's shared question checks while accepting the additional presentation scope.
function parseQuestions(raw: unknown) {
  const foundations = new Set<number>();
  const questions = Array.isArray(raw) ? raw.map((row: unknown, i) => {
    if (row && typeof row === 'object' && 'ujian' in row && row.ujian === 'fondasi-uas') {
      foundations.add(i);
      return { ...row, ujian: undefined };
    }
    return row;
  }) : raw;
  return bankSoalSchema.parse(questions).map((question, i) => ({
    ...question, ujian: foundations.has(i) ? 'fondasi-uas' as const : question.ujian,
  }));
}

export async function getQuestions(course: string, { publicOnly = false } = {}) {
  if (!site.courses.some(({ slug }) => slug === course)) return [];
  const hasAccess = !publicOnly && Boolean(await getAccess());
  const directory = join(process.cwd(), 'content', SITE, course, 'soal');
  const entries = await readdir(directory, { withFileTypes: true }).catch((error: NodeJS.ErrnoException) => {
    if (error.code === 'ENOENT') return [];
    throw error;
  });
  const chapters = await Promise.all(entries
    .filter((entry) => entry.isFile() && /\.ya?ml$/.test(entry.name))
    .sort((a, b) => a.name.localeCompare(b.name))
    .map(async ({ name }) => {
      const raw: unknown = parse(await readFile(join(directory, name), 'utf8'));
      return parseQuestions(raw)
        .filter((question) => hasAccess || question.gratis)
        .map((question) => {
          const babSlug = name.replace(/\.ya?ml$/, '');
          const meta = getChapterMeta(course, babSlug);
          return {
            ...question,
            bab: babSlug,
            judulBab: meta ? `Bab ${meta.number} · ${meta.title}` : babSlug,
            ujian: resolveExamScope(meta?.ujian, question.ujian),
          };
        });
    }));
  return chapters.flat();
}
