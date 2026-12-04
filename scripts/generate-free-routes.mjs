import { existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { parse } from 'yaml';

export function generateFreeRoutes(site, root = process.cwd()) {
  const path = join(root, 'content', site);
  const entries = (dir) => (existsSync(dir) ? readdirSync(dir, { withFileTypes: true }) : []);
  const routes = new Set(['/belajar', '/latihan']);
  function collectLessons(dir, prefix) {
    for (const entry of entries(dir)) {
      const target = join(dir, entry.name);
      if (entry.isDirectory()) {
        collectLessons(target, [...prefix, entry.name]);
      } else if (entry.isFile() && /\.mdx?$/.test(entry.name)) {
        const match = readFileSync(target, 'utf8').match(/^\uFEFF?---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/);
        if (match && parse(match[1])?.gratis === true) {
          const slug = entry.name.replace(/\.mdx?$/, '');
          routes.add('/' + (slug === 'index' ? prefix : [...prefix, slug]).join('/'));
        }
      }
    }
  }

  for (const course of entries(path).filter((entry) => entry.isDirectory() && entry.name !== 'aset-berbayar')) {
    const directory = join(path, course.name);
    collectLessons(join(directory, 'materi'), ['belajar', course.name, 'materi']);
    const questions = join(directory, 'soal');
    for (const entry of entries(questions)) {
      if (!entry.isFile() || !/\.ya?ml$/.test(entry.name)) continue;
      const bank = parse(readFileSync(join(questions, entry.name), 'utf8'));
      if (Array.isArray(bank) && bank.some((item) => item?.gratis === true)) {
        routes.add('/latihan/' + course.name);
        routes.add('/latihan/' + course.name + '/' + entry.name.replace(/\.ya?ml$/, ''));
      }
    }
  }

  const directory = join(root, 'src', 'generated');
  const file = join(directory, 'free-routes.json');
  const json = JSON.stringify({ site, routes: [...routes].sort() }, null, 2) + '\n';
  mkdirSync(directory, { recursive: true });
  let previous;
  try {
    previous = readFileSync(file, 'utf8');
  } catch (error) {
    if (error.code !== 'ENOENT') throw error;
  }
  if (previous !== json) writeFileSync(file, json);
}