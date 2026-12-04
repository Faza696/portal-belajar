import type { Node as SidebarNode } from 'fumadocs-core/page-tree';
import { DocsLayout } from 'fumadocs-ui/layouts/docs';
import { BookOpen } from 'lucide-react';
import type { ReactNode } from 'react';
import { ReaderSidebarFolder, ReaderSidebarItem } from '@/components/ui/reader-sidebar-tree';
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

function isMateriWrapper(folder: Extract<SidebarNode, { type: 'folder' }>): boolean {
  const ref = folder.$ref?.folder;
  if (ref === 'materi') return true;
  return typeof folder.name === 'string' && folder.name.toLowerCase() === 'materi';
}

function sortLessons(
  nodes: SidebarNode[],
  order: ReadonlyMap<string, number>,
  subbabCodes: ReadonlyMap<string, string>,
  currentCourse?: string,
): SidebarNode[] {
  const expanded: SidebarNode[] = [];
  for (const node of nodes) {
    if (node.type === 'folder' && currentCourse && isMateriWrapper(node)) {
      expanded.push(...node.children);
    } else {
      expanded.push(node);
    }
  }

  const sortedPages = expanded
    .filter((node): node is Extract<SidebarNode, { type: 'page' }> => node.type === 'page')
    .sort((a, b) => (order.get(a.url) ?? Number.MAX_SAFE_INTEGER) - (order.get(b.url) ?? Number.MAX_SAFE_INTEGER))
    .map((page) => {
      const code = subbabCodes.get(page.url);
      return code ? { ...page, description: `Subbab ${code}` } : page;
    });

  const folders = expanded
    .filter((node): node is Extract<SidebarNode, { type: 'folder' }> => node.type === 'folder')
    .sort((a, b) => {
      if (!currentCourse) {
        const slugA = a.$ref?.folder ?? firstUrl(a)?.split('/')[2] ?? '';
        const slugB = b.$ref?.folder ?? firstUrl(b)?.split('/')[2] ?? '';
        const idxA = site.courses.findIndex((c) => c.slug === slugA);
        const idxB = site.courses.findIndex((c) => c.slug === slugB);
        if (idxA !== -1 || idxB !== -1) {
          return (idxA === -1 ? 999 : idxA) - (idxB === -1 ? 999 : idxB);
        }
      }
      return chapterNumber(a) - chapterNumber(b);
    });

  const mappedFolders = folders.map((nextFolder) => {
    const folderRef = nextFolder.$ref?.folder;
    const urlParts = firstUrl(nextFolder)?.split('/');
    const matchedCourse = !currentCourse
      ? site.courses.find(({ slug }) => slug === (folderRef ?? urlParts?.[2]))
      : undefined;
    const resolvedCourse = matchedCourse?.slug ?? currentCourse ?? urlParts?.[2];
    let nextName = nextFolder.name;

    if (matchedCourse) {
      nextName = matchedCourse.title;
    } else if (resolvedCourse) {
      const chapterSlug = (folderRef && /^\d{2}-/.test(folderRef) ? folderRef : undefined) ?? urlParts?.[4];
      if (chapterSlug && /^\d{2}-/.test(chapterSlug)) {
        nextName = formatChapterSidebarLabel(resolvedCourse, chapterSlug);
      }
    }

    return {
      ...nextFolder,
      name: nextName,
      children: sortLessons(nextFolder.children, order, subbabCodes, resolvedCourse),
    };
  });

  const others = expanded.filter((node) => node.type !== 'folder' && node.type !== 'page');
  return [...mappedFolders, ...sortedPages, ...others];
}

export default async function MaterialLayout({ children }: { children: ReactNode }) {
  const source = await getMaterialSource();
  const tree = source.getPageTree();
  const order = new Map<string, number>();
  const subbabCodes = new Map<string, string>();
  for (const page of source.getPages()) {
    if (page.data.urutan !== undefined) {
      order.set(page.url, page.data.urutan);
      const chapterNum = Number.parseInt(page.slugs[2] ?? '', 10);
      if (Number.isInteger(chapterNum) && chapterNum > 0) {
        subbabCodes.set(page.url, `${chapterNum}.${page.data.urutan}`);
      }
    }
  }
  return <DocsLayout
    tree={{ ...tree, children: sortLessons(tree.children, order, subbabCodes) }}
    containerProps={{ className: 'reader-layout' }}
    sidebar={{
      className: 'reader-sidebar',
      'aria-label': 'Navigasi materi',
      components: {
        Folder: ReaderSidebarFolder,
        Item: ReaderSidebarItem,
      },
    }}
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
