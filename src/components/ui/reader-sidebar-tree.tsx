'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import type * as PageTree from 'fumadocs-core/page-tree';
import { BookOpen, CheckCircle2, ChevronDown, Flame, FolderOpen } from 'lucide-react';
import { useEffect, useState, useSyncExternalStore, type ReactNode } from 'react';
import { SITE, site } from '@/config/sites';

function normalizePath(url: string): string {
  return url.length > 1 && url.endsWith('/') ? url.slice(0, -1) : url;
}

function firstPageUrl(node: PageTree.Folder): string | undefined {
  if (node.index) return node.index.url;
  for (const child of node.children) {
    if (child.type === 'page') return child.url;
    if (child.type === 'folder') {
      const url = firstPageUrl(child);
      if (url) return url;
    }
  }
  return undefined;
}

function folderContainsPath(node: PageTree.Folder, pathname: string): boolean {
  const target = normalizePath(pathname);
  if (node.index && normalizePath(node.index.url) === target) return true;
  for (const child of node.children) {
    if (child.type === 'page' && normalizePath(child.url) === target) return true;
    if (child.type === 'folder' && folderContainsPath(child, target)) return true;
  }
  return false;
}

function parseChapterTitle(rawName: string): {
  badge?: string;
  title: string;
  isUas: boolean;
  isFondasi: boolean;
} {
  const isUas = /\[UAS\]\s*$/i.test(rawName);
  const isFondasi = /\[Fondasi\s+UAS\]\s*$/i.test(rawName);
  const cleaned = rawName.replace(/\s*\[(?:Fondasi\s+)?UAS\]\s*$/i, '').trim();
  const match = /^(Bab\s+\d+)\s*·\s*(.+)$/i.exec(cleaned);
  if (match) {
    return { badge: match[1], title: match[2].trim(), isUas, isFondasi };
  }
  return { title: cleaned, isUas, isFondasi };
}

function useCompletedLessons(): ReadonlySet<string> {
  return useSyncExternalStore(subscribeCompleted, getCompletedSnapshot, getCompletedServerSnapshot);
}

// One shared store for every sidebar item: a single storage listener and a
// single JSON parse, instead of one listener + parse per rendered lesson.
const emptyCompleted: ReadonlySet<string> = new Set();
let completedSnapshot: ReadonlySet<string> = emptyCompleted;
let completedRaw: string | null | undefined;
const completedListeners = new Set<() => void>();

function readCompletedSnapshot(): ReadonlySet<string> {
  let raw: string | null = null;
  try {
    raw = localStorage.getItem(`bacaan:${SITE}`);
  } catch {
    return completedSnapshot;
  }
  if (raw === completedRaw) return completedSnapshot;
  completedRaw = raw;
  try {
    const parsed = JSON.parse(raw ?? 'null') as { complete?: unknown } | null;
    completedSnapshot = parsed && Array.isArray(parsed.complete)
      ? new Set(parsed.complete.filter((v): v is string => typeof v === 'string'))
      : emptyCompleted;
  } catch {
    completedSnapshot = emptyCompleted;
  }
  return completedSnapshot;
}

function subscribeCompleted(onChange: () => void): () => void {
  if (completedListeners.size === 0) {
    readCompletedSnapshot();
    window.addEventListener('storage', notifyCompleted);
    window.addEventListener('bacaan:ubah', notifyCompleted);
  }
  completedListeners.add(onChange);
  return () => {
    completedListeners.delete(onChange);
    if (completedListeners.size === 0) {
      window.removeEventListener('storage', notifyCompleted);
      window.removeEventListener('bacaan:ubah', notifyCompleted);
    }
  };
}

function notifyCompleted(): void {
  readCompletedSnapshot();
  for (const listener of completedListeners) listener();
}

function getCompletedSnapshot(): ReadonlySet<string> {
  return readCompletedSnapshot();
}

function getCompletedServerSnapshot(): ReadonlySet<string> {
  return emptyCompleted;
}

export function ReaderSidebarFolder({
  item,
  children,
}: {
  item: PageTree.Folder;
  children: ReactNode;
}) {
  const pathname = usePathname() ?? '';
  const hasActive = folderContainsPath(item, pathname);
  const nameStr = typeof item.name === 'string' ? item.name : '';
  const matchedCourse = site.courses.find((course) => course.title === nameStr);
  const isCourse = Boolean(matchedCourse) || item.children.some((child) => child.type === 'folder');
  // Mata kuliah folder ini dan mata kuliah pada URL aktif, dari segmen
  // /belajar/<slug-matkul>/... — bukan dari urutan render pohon.
  const courseSlug = matchedCourse?.slug ?? firstPageUrl(item)?.split('/')[2];
  const activeCourseSlug = pathname.startsWith('/belajar/') ? pathname.split('/')[2] : undefined;
  const [open, setOpen] = useState(() => hasActive || Boolean(item.defaultOpen));

  useEffect(() => {
    if (hasActive) {
      setOpen(true);
    } else if (isCourse && activeCourseSlug && courseSlug && activeCourseSlug !== courseSlug) {
      // URL pindah ke mata kuliah lain: tutup mata kuliah ini agar sidebar
      // tidak nyangkut menampilkan mata kuliah sebelumnya (mis. Kalkulus I).
      setOpen(false);
    }
  }, [hasActive, isCourse, activeCourseSlug, courseSlug]);

  if (isCourse) {
    return (
      <div
        className="sb-course"
        data-color={matchedCourse?.color}
        data-active-branch={hasActive ? 'true' : 'false'}
      >
        <button
          type="button"
          className="sb-course-trigger"
          aria-expanded={open}
          onClick={() => setOpen((prev) => !prev)}
        >
          <span className="sb-course-icon" aria-hidden>
            <BookOpen size={15} />
          </span>
          <span className="sb-course-name">{item.name}</span>
          {hasActive && <span className="sb-active-dot" aria-label="Mata kuliah aktif" />}
          <ChevronDown
            size={15}
            className={`sb-chevron ${open ? 'sb-chevron-open' : ''}`}
            aria-hidden
          />
        </button>
        {open && <div className="sb-course-children">{children}</div>}
      </div>
    );
  }

  const parsed = parseChapterTitle(nameStr);

  return (
    <div
      className="sb-chapter"
      data-active-branch={hasActive ? 'true' : 'false'}
    >
      <button
        type="button"
        className="sb-chapter-trigger"
        aria-expanded={open}
        onClick={() => setOpen((prev) => !prev)}
      >
        <span className="sb-chapter-main">
          <span className="sb-chapter-meta">
            {parsed.badge ? (
              <span className="sb-chapter-badge">{parsed.badge}</span>
            ) : (
              <FolderOpen size={13} aria-hidden />
            )}
            {parsed.isUas && (
              <span className="sb-uas-badge">
                <Flame size={10} aria-hidden /> UAS
              </span>
            )}
            {parsed.isFondasi && (
              <span className="sb-fondasi-badge">Fondasi</span>
            )}
          </span>
          <span className="sb-chapter-title">{parsed.title || item.name}</span>
        </span>
        <ChevronDown
          size={14}
          className={`sb-chevron ${open ? 'sb-chevron-open' : ''}`}
          aria-hidden
        />
      </button>
      {open && <div className="sb-chapter-children">{children}</div>}
    </div>
  );
}

export function ReaderSidebarItem({ item }: { item: PageTree.Item }) {
  const pathname = usePathname() ?? '';
  const active = normalizePath(pathname) === normalizePath(item.url);
  const completed = useCompletedLessons();
  const isDone = completed.has(item.url);
  const subLabel = typeof item.description === 'string' && item.description.startsWith('Subbab ')
    ? item.description.replace(/^Subbab\s+/, '')
    : undefined;

  return (
    <Link
      href={item.url}
      className="sb-lesson"
      data-active={active ? 'true' : 'false'}
      data-done={isDone ? 'true' : 'false'}
      aria-current={active ? 'page' : undefined}
    >
      <span className="sb-lesson-indicator" aria-hidden>
        {isDone ? (
          <CheckCircle2 size={14} />
        ) : (
          <span className="sb-lesson-dot" />
        )}
      </span>
      <span className="sb-lesson-text">
        {subLabel && <span className="sb-lesson-code">{subLabel}</span>}
        <span className="sb-lesson-title">{item.name}</span>
        {isDone && <span className="sr-only"> (selesai)</span>}
      </span>
    </Link>
  );
}
