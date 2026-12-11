import { notFound } from 'next/navigation';
import Link from 'next/link';
import { BookOpen, Clock, Compass, Flame, ListChecks, ArrowRight, Layers } from 'lucide-react';
import type { ComponentPropsWithoutRef } from 'react';
import type { MDXComponents } from 'mdx/types';
import defaultComponents from 'fumadocs-ui/mdx';
import { DocsBody, DocsDescription, DocsPage, DocsTitle } from 'fumadocs-ui/layouts/docs/page';
import { materiComponents } from '@/components/materi';
import { Latihan } from '@/components/latihan/BankSoal';
import { MarkRead } from '@/components/ui/reading-progress';
import { ScrollProgressBar } from '@/components/ui/scroll-progress';
import { getChapterMeta, resolveExamScope } from '@/config/curriculum';
import { normalPracticeCourse, SITE, site } from '@/config/sites';
import { getQuestions } from '@/lib/questions';
import { getMaterialSource } from '@/lib/source';
import { getPrerequisiteSlugs, formatPrerequisiteSlug } from '@/lib/lesson-prerequisites';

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
  const ujian = resolveExamScope(chapterMeta?.ujian, page.data.ujian);
  const [questions, prerequisiteSlugs] = await Promise.all([
    getQuestions(slug[0]),
    getPrerequisiteSlugs(page.path, page.data),
  ]);
  const prerequisites = prerequisiteSlugs.length
    ? source.getPages().filter((lesson) => lesson.slugs[0] === slug[0] && lesson.url !== page.url)
    : [];
  const Body = page.data.body;
  const components = {
    ...defaultComponents,
    ...materiComponents,
    table: (props: ComponentPropsWithoutRef<'table'>) => (
      <div className="reader-table-scroll" role="region" aria-label="Tabel materi dapat digeser" tabIndex={0}>
        <table {...props} />
      </div>
    ),
    // Filter on the server: Latihan is a client component, so passing the
    // whole course bank would serialize hundreds of questions (with full
    // pembahasan) into every material page that renders only one subbab.
    Latihan: (props: { bab: string; subbab: string; jumlah?: number }) => (
      <div className="reader-exercises">
        <Latihan
          {...props}
          soal={questions.filter((question) => question.bab === props.bab && question.subbab === props.subbab)}
          site={SITE}
        />
      </div>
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
        <div className="reader-card" id="konten-utama">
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
              {ujian === 'fondasi-uas' && (
                <span className="reader-foundation-pill"><Layers size={13} aria-hidden /> Fondasi UAS</span>
              )}
              {chapter !== undefined && page.data.urutan !== undefined && (
                <span className="reader-sub-pill">
                  <BookOpen size={13} aria-hidden /> Subbab {chapter}.{page.data.urutan}
                </span>
              )}
              <span className="reader-time-pill">
                <Clock size={13} aria-hidden /> {page.data.estimasi_menit} menit baca
              </span>
            </div>
            {prerequisiteSlugs.length > 0 && (
              <div className="reader-prerequisites">
                <span id="reader-prerequisites-label">Prasyarat</span>
                <ul aria-labelledby="reader-prerequisites-label">
                  {prerequisiteSlugs.map((prerequisite) => {
                    const matches = prerequisites.filter((lesson) => lesson.slugs.at(-1) === prerequisite);
                    const lesson = matches.length === 1 ? matches[0] : undefined;
                    return (
                      <li key={prerequisite}>
                        {lesson ? (
                          <Link href={lesson.url}>{lesson.data.title}</Link>
                        ) : (
                          <span>{formatPrerequisiteSlug(prerequisite)} (Segera hadir)</span>
                        )}
                      </li>
                    );
                  })}
                </ul>
              </div>
            )}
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
                  <Link
                    href={
                      ujian === 'uas'
                        ? `/latihan/${course.slug}?fokus=uas`
                        : ujian === 'fondasi-uas'
                          ? `/latihan/${course.slug}?fokus=fondasi-uas`
                          : `/latihan/${course.slug}`
                    }
                    className="reader-completion-practice"
                  >
                    <ListChecks size={15} aria-hidden />
                    <span>
                      {ujian === 'uas'
                        ? 'Latihan Fokus UAS'
                        : ujian === 'fondasi-uas'
                          ? 'Latihan Fondasi UAS'
                          : `Latihan ${course.title}`}
                    </span>
                    <ArrowRight size={14} aria-hidden />
                  </Link>
                )}
                {course?.slug === normalPracticeCourse?.slug && (ujian === 'uas' || ujian === 'fondasi-uas') && (
                  <>
                    <Link href="/uas/tabel-z" className="reader-completion-practice">
                      <Compass size={15} aria-hidden />
                      <span>Simulator Tabel Z</span>
                    </Link>
                    <Link href="/uas/tabel-z?alat=pilih-uji" className="reader-completion-practice">
                      <Compass size={15} aria-hidden />
                      <span>Peta Pilih Uji</span>
                    </Link>
                  </>
                )}
              </div>
            </div>
          </DocsBody>
        </div>
      </DocsPage>
    </>
  );
}
