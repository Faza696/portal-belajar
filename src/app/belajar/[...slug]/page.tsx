import { notFound } from 'next/navigation';
import Link from 'next/link';
import type { MDXComponents } from 'mdx/types';
import defaultComponents from 'fumadocs-ui/mdx';
import { DocsBody, DocsDescription, DocsPage, DocsTitle } from 'fumadocs-ui/layouts/docs/page';
import { materiComponents } from '@/components/materi';
import { Latihan } from '@/components/latihan/BankSoal';
import { MarkRead } from '@/components/ui/reading-progress';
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

  return <DocsPage
    toc={page.data.toc}
    breadcrumb={{ enabled: false }}
    className="reader-page"
    data-color={course?.color}
    footer={{ className: 'reader-pagination' }}
    tableOfContent={{ style: 'clerk', container: { className: 'reader-toc' } }}
  >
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
      <p className="reader-meta">
        {ujian === 'uas' && <Link href="/uas" className="uas-pill">Fokus UAS</Link>}
        {ujian === 'pra-uts' && <span className="pra-uts-pill">Materi Pra-UTS</span>}
        {chapter !== undefined && page.data.urutan !== undefined && <span>Subbab {chapter}.{page.data.urutan}</span>}
        <span className="reader-meta-detail">{page.data.estimasi_menit} menit baca</span>
      </p>
    </header>
    <DocsBody className="material reader-body">
      <Body components={components} />
      <div className="reader-completion"><MarkRead path={page.url} site={SITE} /></div>
    </DocsBody>
  </DocsPage>;
}
