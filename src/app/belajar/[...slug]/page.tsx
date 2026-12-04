import { notFound } from 'next/navigation';
import Link from 'next/link';
import { BookOpen, Clock, Flame, ListChecks, ArrowRight } from 'lucide-react';
import type { MDXComponents } from 'mdx/types';
import defaultComponents from 'fumadocs-ui/mdx';
import { DocsBody, DocsDescription, DocsPage, DocsTitle } from 'fumadocs-ui/layouts/docs/page';
import { materiComponents } from '@/components/materi';
import { Latihan } from '@/components/latihan/BankSoal';
import { MarkRead } from '@/components/ui/reading-progress';
import { ScrollProgressBar } from '@/components/ui/scroll-progress';
import { getChapterMeta } from '@/config/curriculum';
import { SITE, site } from '@/config/sites';
import { getQuestions } from '@/lib/questions';
import { getMaterialSource } from '@/lib/source';

type Params = { params: Promise<{ slug: string[] }> };

export async function generateMetadata({ params }: Params) {
  const source = await getMaterialSource();
  const page = source.getPage((await params).slug);
  return page ? { title: page.data.title, description: page.data.description } : {};
}

export default async function Material({ params }: Params) {
  const { slug } = await params;
  const source = await getMaterialSource();
  const page = source.getPage(slug);
  if (!page) notFound();
  const course = site.courses.find(({ slug: key }) => key === slug[0]);
  const chapterSlug = slug[2];
  const chapterMeta = chapterSlug ? getChapterMeta(slug[0], chapterSlug) : undefined;
  const chapterPrefix = chapterSlug?.match(/^(\d+)(?:-|$)/)?.[1];
  const chapter = chapterPrefix ? Number(chapterPrefix) : undefined;
  const ujian = page.data.ujian ?? chapterMeta?.ujian;
  const questions = await getQuestions(slug[0]);
  const Body = page.data.body;
  const components = {
    ...defaultComponents,
    ...materiComponents,
    Latihan: (props: { bab: string; subbab: string; jumlah?: number }) => (
      <div className="reader-exercises"><Latihan {...props} soal={questions} site={SITE} /></div>
    ),
  } satisfies MDXComponents;

  return (
    <>
      <ScrollProgressBar />
      <DocsPage
        toc={page.data.toc}
        breadcrumb={{ enabled: false }}
        className="reader-page"
        data-color={course?.color}
        footer={{ className: 'reader-pagination' }}
        tableOfContent={{ style: 'clerk', container: { className: 'reader-toc' } }}
        tableOfContentPopover={{ style: 'clerk' }}
      >
        <div className="reader-card">
          <header className="reader-intro">
            <nav className="reader-crumb" aria-label="Lokasi materi">
              <ol>
                <li><Link href="/belajar">Belajar</Link></li>
                {course && <li>{course.title}</li>}
                {chapterMeta ? (
                  <li>Bab {chapterMeta.number} · {chapterMeta.title}</li>
                ) : (
                  chapter !== undefined && <li>Bab {chapter}</li>
                )}
              </ol>
            </nav>
            <DocsTitle>{page.data.title}</DocsTitle>
            {page.data.description && <DocsDescription>{page.data.description}</DocsDescription>}
            <div className="reader-meta">
              {ujian === 'uas' && (
                <Link href="/uas" className="uas-pill">
                  <Flame size={13} aria-hidden /> Fokus UAS
                </Link>
              )}
              {ujian === 'pra-uts' && <span className="pra-uts-pill">Materi Pra-UTS</span>}
              {chapter !== undefined && page.data.urutan !== undefined && (
                <span className="reader-sub-pill">
                  <BookOpen size={13} aria-hidden /> Subbab {chapter}.{page.data.urutan}
                </span>
              )}
              <span className="reader-time-pill">
                <Clock size={13} aria-hidden /> {page.data.estimasi_menit} menit baca
              </span>
            </div>
          </header>
          <DocsBody className="material reader-body">
            <Body components={components} />
            <div className="reader-completion">
              <div className="reader-completion-text">
                <strong>Selesai mempelajari subbab ini?</strong>
                <span>Tandai selesai agar progres belajarmu tercatat di dashboard.</span>
              </div>
              <div className="reader-completion-actions">
                <MarkRead path={page.url} site={SITE} />
                {course && (
                  <Link href={`/latihan/${course.slug}`} className="reader-completion-practice">
                    <ListChecks size={15} aria-hidden />
                    <span>Latihan {course.title}</span>
                    <ArrowRight size={14} aria-hidden />
                  </Link>
                )}
              </div>
            </div>
          </DocsBody>
        </div>
      </DocsPage>
    </>
  );
}
