import 'server-only';
import { readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { parse } from 'yaml';
import { bankSoalSchema } from '../../scripts/soal-schema';
import { SITE, site } from '@/config/sites';
import { getChapterMeta } from '@/config/curriculum';
import { getAccess } from '@/lib/access';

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
      return bankSoalSchema.parse(raw)
        .filter((question) => hasAccess || question.gratis)
        .map((question) => {
          const babSlug = name.replace(/\.ya?ml$/, '');
          const meta = getChapterMeta(course, babSlug);
          return {
            ...question,
            bab: babSlug,
            judulBab: meta ? `Bab ${meta.number} · ${meta.title}` : babSlug,
            ujian: question.ujian ?? meta?.ujian,
          };
        });
    }));
  return chapters.flat();
}
