import 'server-only';
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { frontmatter } from 'fumadocs-core/content/md/frontmatter';
import { SITE } from '@/config/sites';

function extractPrerequisites(data: unknown): string[] | undefined {
  if (!data || typeof data !== 'object' || !('prasyarat' in data)) return;
  if (!Array.isArray(data.prasyarat)) return;
  return [...new Set(data.prasyarat.filter(
    (slug): slug is string => typeof slug === 'string' && /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(slug),
  ))];
}

// Lesson files are static content, so the fallback file read is memoized per
// lesson in production instead of hitting the disk on every request.
const prerequisiteCache = new Map<string, string[]>();

export async function getPrerequisiteSlugs(lessonPath: string, data: unknown): Promise<string[]> {
  const declared = extractPrerequisites(data);
  if (declared) return declared;

  if (process.env.NODE_ENV === 'production') {
    const cached = prerequisiteCache.get(lessonPath);
    if (cached) return cached;
  }

  // The collection schema currently strips prasyarat. Read the already visible lesson's source.
  const raw = await readFile(join(process.cwd(), 'content', SITE, lessonPath), 'utf8').catch(
    (error: NodeJS.ErrnoException) => {
      if (error.code === 'ENOENT') return '';
      throw error;
    },
  );
  const slugs = extractPrerequisites(frontmatter(raw).data) ?? [];
  if (process.env.NODE_ENV === 'production') prerequisiteCache.set(lessonPath, slugs);
  return slugs;
}

const acronyms = /\b(?:anova|clt|fkt|obe|ols|spl|tdk|uas|uts|z)\b/g;

export function formatPrerequisiteSlug(slug: string) {
  const words = slug.replaceAll('-', ' ').replace(acronyms, (word) => word.toUpperCase());
  return words.charAt(0).toUpperCase() + words.slice(1);
}
