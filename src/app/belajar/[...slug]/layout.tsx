import type { Node as SidebarNode } from 'fumadocs-core/page-tree';
import { DocsLayout } from 'fumadocs-ui/layouts/docs';
import { BookOpen } from 'lucide-react';
import type { ReactNode } from 'react';
import { formatChapterSidebarLabel } from '@/config/curriculum';
import { site } from '@/config/sites';
import { getMaterialSource } from '@/lib/source';
import './reader.css';

function firstUrl(node: SidebarNode): string | undefined {
  if (node.type === 'page') return node.url;
  if (node.type === 'folder') {
    for (const child of node.children) {
      const url = firstUrl(child);
      if (url) return url;
    }
  }
  return undefined;
}

function chapterNumber(node: SidebarNode): number {
  if (node.type === 'folder') {
    const hasSubfolders = node.children.some((child) => child.type === 'folder');
    const slug = node.$ref?.folder ?? (hasSubfolders ? '' : firstUrl(node)?.split('/')[4] ?? '');
    const num = Number.parseInt(slug, 10);
    if (Number.isInteger(num) && num > 0) return num;
  }
  return Number.MAX_SAFE_INTEGER;
}

function sortLessons(nodes: SidebarNode[], order: ReadonlyMap<string, number>, currentCourse?: string): SidebarNode[] {
  const sortedPages = nodes.filter((node) => node.type === 'page').sort((a, b) =>
    (order.get(a.url) ?? Number.MAX_SAFE_INTEGER) - (order.get(b.url) ?? Number.MAX_SAFE_INTEGER),
  );
  const folders = nodes.filter((node) => node.type === 'folder').sort((a, b) => chapterNumber(a) - chapterNumber(b));
  let pageIndex = 0;
  let folderIndex = 0;

  return nodes.map((node) => {
    if (node.type === 'folder') {
      const nextFolder = folders[folderIndex++];
      const folderRef = nextFolder.$ref?.folder;
      const urlParts = firstUrl(nextFolder)?.split('/');
      const hasSubfolders = nextFolder.children.some((child) => child.type === 'folder');
      const matchedCourse = !currentCourse
        ? site.courses.find(({ slug }) => slug === (folderRef ?? urlParts?.[2]))
        : undefined;
      const resolvedCourse = matchedCourse?.slug ?? currentCourse ?? urlParts?.[2];
      let nextName = nextFolder.name;

      if (matchedCourse) {
        nextName = matchedCourse.title;
      } else if (
        folderRef === 'materi' ||
        (typeof nextFolder.name === 'string' && nextFolder.name.toLowerCase() === 'materi') ||
        hasSubfolders
      ) {
        nextName = 'Daftar Bab & Subbab';
      } else if (resolvedCourse) {
        const chapterSlug = (folderRef && /^\d{2}-/.test(folderRef) ? folderRef : undefined) ?? urlParts?.[4];
        if (chapterSlug && /^\d{2}-/.test(chapterSlug)) {
          nextName = formatChapterSidebarLabel(resolvedCourse, chapterSlug);
        }
      }

      return { ...nextFolder, name: nextName, children: sortLessons(nextFolder.children, order, resolvedCourse) };
    }
    return node.type === 'page' ? sortedPages[pageIndex++] : node;
  });
}

export default async function MaterialLayout({ children }: { children: ReactNode }) {
  const source = await getMaterialSource();
  const tree = source.getPageTree();
  const order = new Map<string, number>();
  for (const page of source.getPages()) {
    if (page.data.urutan !== undefined) order.set(page.url, page.data.urutan);
  }
  return <DocsLayout
    tree={{ ...tree, children: sortLessons(tree.children, order) }}
    containerProps={{ className: 'reader-layout' }}
    sidebar={{ className: 'reader-sidebar', 'aria-label': 'Navigasi materi' }}
    nav={{
      title: (
        <span className="reader-brand">
          <span className="brand-mark" aria-hidden><BookOpen size={15} /></span>
          <span>{site.name}</span>
        </span>
      ),
      url: '/',
    }}
    links={[
      { text: 'Dashboard belajar', url: '/belajar' },
      { text: 'Fokus UAS', url: '/uas' },
      { text: 'Bank soal', url: '/latihan' },
    ]}
    searchToggle={{ enabled: false }}
  >{children}</DocsLayout>;
}
