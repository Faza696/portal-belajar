import 'server-only';
import { cache } from 'react';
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

type BankQuestion = ReturnType<typeof parseQuestions>[number] & {
  bab: string;
  judulBab: string;
  ujian: ReturnType<typeof resolveExamScope>;
};

// Question banks are static content that only changes on deploy, so the
// parsed bank is memoized per course in production. The per-user access
// filter below still runs on every request with a fresh access check.
const parsedBankCache = new Map<string, Promise<BankQuestion[]>>();

async function loadParsedBank(course: string): Promise<BankQuestion[]> {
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

function getParsedBank(course: string): Promise<BankQuestion[]> {
  if (process.env.NODE_ENV !== 'production') return loadParsedBank(course);
  let cached = parsedBankCache.get(course);
  if (!cached) {
    // Do not memoize a failure: a transient read error must not poison
    // the course bank for the rest of the server process.
    cached = loadParsedBank(course).catch((error: unknown) => {
      parsedBankCache.delete(course);
      throw error;
    });
    parsedBankCache.set(course, cached);
  }
  return cached;
}

// React.cache deduplicates repeated calls within one request render
// (for example a page and its layout asking for the same course).
const getQuestionsForAccess = cache(async (course: string, publicOnly: boolean) => {
  if (!site.courses.some(({ slug }) => slug === course)) return [];
  const hasAccess = !publicOnly && Boolean(await getAccess());
  const questions = await getParsedBank(course);
  return hasAccess ? questions : questions.filter((question) => question.gratis);
});

export async function getQuestions(course: string, { publicOnly = false } = {}) {
  return getQuestionsForAccess(course, publicOnly);
}
