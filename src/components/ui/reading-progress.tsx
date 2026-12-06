'use client';

import Link from 'next/link';
import { awardLearning } from '@/lib/learning-client';
import { examScopeLabels, type ExamScope } from '@/config/curriculum';
import {
  ArrowRight, Bookmark, BookOpen, CheckCircle2, Circle,
  Clock, Flame, ListChecks, Play, Sparkles,
} from 'lucide-react';
import styles from '@/app/learning-workspace.module.css';
import { useEffect, useState } from 'react';

type Progress = { last?: string; complete: string[] };
const empty: Progress = { complete: [] };

function read(key: string): Progress {
  try {
    return JSON.parse(localStorage.getItem(key) ?? 'null') ?? empty;
  } catch {
    return empty;
  }
}

export function MarkRead({ site, path }: { site: string; path: string }) {
  const key = `bacaan:${site}`;
  const [complete, setComplete] = useState(false);

  useEffect(() => {
    const progress = read(key);
    setComplete(progress.complete.includes(path));
    localStorage.setItem(key, JSON.stringify({ ...progress, last: path }));
  }, [key, path]);

  return (
    <button
      className="action"
      type="button"
      aria-pressed={complete}
      onClick={() => {
        const progress = read(key);
        const next = complete ? progress.complete.filter((url) => url !== path) : [...new Set([...progress.complete, path])];
        localStorage.setItem(key, JSON.stringify({ last: path, complete: next }));
        window.dispatchEvent(new Event('bacaan:ubah'));
        setComplete(!complete);
        if (!complete) awardLearning(site, { source: 'read', target: path });
      }}
    >
      {complete ? <CheckCircle2 size={17} aria-hidden /> : <Circle size={17} aria-hidden />}
      <span>{complete ? 'Selesai dibaca' : 'Tandai selesai'}</span>
    </button>
  );
}

export type LessonItem = {
  title: string;
  url: string;
  urutan?: number;
  estimasiMenit?: number;
  ujian?: ExamScope;
};

export type ChapterGroup = {
  slug: string;
  number?: number;
  title: string;
  ujian?: ExamScope;
  lessons: LessonItem[];
};

export type CourseDashboardItem = {
  slug: string;
  title: string;
  color: string;
  pages: LessonItem[];
  chapters: ChapterGroup[];
  hasQuestions: boolean;
  questionCount?: number;
  uasChapters?: number;
};

function ChapterModules({
  chapters,
  color,
  completed,
  lastUrl,
}: {
  chapters: ChapterGroup[];
  color: string;
  completed: Set<string>;
  lastUrl?: string;
}) {
  if (chapters.length === 0) {
    return (
      <div className={styles.emptyChapterBox}>
        <p>Belum ada bab yang diterbitkan untuk mata kuliah ini.</p>
      </div>
    );
  }

  return (
    <div className={styles.chapterStack} data-color={color}>
      {chapters.map((chapter) => {
        const doneCount = chapter.lessons.filter((l) => completed.has(l.url)).length;
        const total = chapter.lessons.length;
        const totalMinutes = chapter.lessons.reduce((sum, l) => sum + (l.estimasiMenit ?? 0), 0);
        const nextIdx = chapter.lessons.findIndex((l) => !completed.has(l.url));
        const activeIdx = nextIdx === -1 ? -1 : nextIdx;

        return (
          <article key={chapter.slug} className={styles.moduleCard}>
            <header className={styles.moduleHeader}>
              <div className={styles.moduleTitleGroup}>
                <div className={styles.moduleBadges}>
                  {chapter.number !== undefined && (
                    <span className={styles.chapterNumPill}>Bab {chapter.number}</span>
                  )}
                  {chapter.ujian === 'uas' && (
                    <span className="uas-pill"><Flame size={12} aria-hidden /> Fokus UAS</span>
                  )}
                  {chapter.ujian === 'fondasi-uas' && <span className="fondasi-uas-pill">Fondasi UAS</span>}
                  {chapter.ujian === 'pra-uts' && (
                    <span className="pra-uts-pill">Pra-UTS</span>
                  )}
                  {total > 0 && doneCount === total && (
                    <span className={styles.donePill}><CheckCircle2 size={12} aria-hidden /> Tuntas</span>
                  )}
                </div>
                <h3>{chapter.title}</h3>
                <p className={styles.moduleMeta}>
                  <span>{doneCount} dari {total} selesai</span>
                  {totalMinutes > 0 && <span>· ±{totalMinutes} menit</span>}
                </p>
              </div>
              {total > 0 && (
                <div className={styles.segmentedBar} role="progressbar" aria-label={`Progres ${chapter.title}: ${doneCount} dari ${total}`} aria-valuemin={0} aria-valuemax={total} aria-valuenow={doneCount}>
                  {chapter.lessons.map((lesson) => {
                    const isDone = completed.has(lesson.url);
                    return (
                      <span
                        key={lesson.url}
                        className={`${styles.segment} ${isDone ? styles.segmentDone : ''}`}
                      />
                    );
                  })}
                </div>
              )}
            </header>

            <ol className={styles.learningPath}>
              {chapter.lessons.map((lesson, idx) => {
                const isDone = completed.has(lesson.url);
                const isActive = idx === activeIdx;
                const isLastVisited = lesson.url === lastUrl;
                const subLabel = chapter.number !== undefined && lesson.urutan !== undefined
                  ? `${chapter.number}.${lesson.urutan}`
                  : `${idx + 1}`;

                return (
                  <li
                    key={lesson.url}
                    className={`${styles.pathItem} ${isDone ? styles.pathDone : ''} ${isActive ? styles.pathActive : ''}`}
                  >
                    <span className={styles.pathNode} aria-hidden>
                      {isDone ? (
                        <CheckCircle2 size={16} />
                      ) : isActive ? (
                        <Play size={13} fill="currentColor" />
                      ) : (
                        <span>{idx + 1}</span>
                      )}
                    </span>

                    <div className={styles.pathCard}>
                      <div className={styles.pathInfo}>
                        <div className={styles.pathTopMeta}>
                          <span className={styles.pathSubCode}>Subbab {subLabel}</span>
                          {lesson.estimasiMenit && (
                            <span className={styles.pathTime}>
                              <Clock size={12} aria-hidden /> {lesson.estimasiMenit} mnt
                            </span>
                          )}
                          {isDone && <span className={styles.statusDoneTag}>Selesai</span>}
                          {!isDone && isLastVisited && <span className={styles.statusResumeTag}>Terakhir dibuka</span>}
                          {!isDone && !isLastVisited && isActive && <span className={styles.statusNextTag}>Lanjut berikutnya</span>}
                        </div>
                        <Link href={lesson.url} className={styles.pathTitleLink}>
                          {lesson.title}
                        </Link>
                      </div>

                      <Link
                        href={lesson.url}
                        className={isActive ? styles.pathCtaActive : styles.pathCta}
                      >
                        <span>{isDone ? 'Baca ulang' : isActive ? 'Mulai belajar' : 'Buka'}</span>
                        <ArrowRight size={14} aria-hidden />
                      </Link>
                    </div>
                  </li>
                );
              })}
            </ol>
          </article>
        );
      })}
    </div>
  );
}

export function CourseSyllabusExplorer({
  site,
  courses,
  heading,
  subheading,
}: {
  site: string;
  courses: CourseDashboardItem[];
  heading: string;
  subheading?: string;
}) {
  const [progress, setProgress] = useState<Progress>(empty);
  const [scope, setScope] = useState<ExamScope | ''>('');
  const availableCourses = courses.filter((c) => c.chapters.length > 0);
  const [selectedSlug, setSelectedSlug] = useState(availableCourses[0]?.slug ?? '');

  useEffect(() => {
    const sync = () => setProgress(read(`bacaan:${site}`));
    sync();
    window.addEventListener('storage', sync);
    window.addEventListener('bacaan:ubah', sync);
    return () => {
      window.removeEventListener('storage', sync);
      window.removeEventListener('bacaan:ubah', sync);
    };
  }, [site]);

  if (availableCourses.length === 0) return null;

  const completed = new Set(progress.complete);
  const activeCourse = availableCourses.find((c) => c.slug === selectedSlug) ?? availableCourses[0];

  const visibleChapters = activeCourse.chapters.filter((chapter) => !scope || chapter.ujian === scope);

  return (
    <section className={styles.section} aria-labelledby="syllabus-heading">
      <header className={styles.sectionHeader}>
        <div>
          <h2 id="syllabus-heading">{heading}</h2>
          {subheading && <p className={styles.sectionSub}>{subheading}</p>}
        </div>
        {activeCourse.hasQuestions && (
          <Link className={styles.textLink} href={`/latihan/${activeCourse.slug}`}>
            Latihan {activeCourse.title} <ArrowRight size={16} aria-hidden />
          </Link>
        )}
      </header>

      <div className={styles.courseTabs} role="group" aria-label="Pilih mata kuliah">
        {availableCourses.map((course) => {
          const isSelected = course.slug === activeCourse.slug;
          const doneCount = course.pages.filter((p) => completed.has(p.url)).length;
          return (
            <button
              key={course.slug}
              type="button"
              aria-pressed={isSelected}
              data-color={course.color}
              className={`${styles.courseTab} ${isSelected ? styles.courseTabActive : ''}`}
              onClick={() => setSelectedSlug(course.slug)}
            >
              <span className={styles.courseDot} aria-hidden />
              <span>{course.title}</span>
              <span className={styles.tabCount}>{doneCount}/{course.pages.length}</span>
            </button>
          );
        })}
      </div>

      <div className={styles.scopeFilterGroup} role="group" aria-label="Fokus bab">
        <span className={styles.scopeFilterLabel} aria-hidden>Fokus bab</span>
        <div className={styles.scopePills}>
          <button
            type="button"
            aria-pressed={scope === ''}
            className={`${styles.scopePill} ${scope === '' ? styles.scopePillActive : ''}`}
            onClick={() => setScope('')}
          >
            Semua
          </button>
          {Object.entries(examScopeLabels).map(([value, label]) => {
            const isActive = scope === value;
            const count = activeCourse.chapters.filter((ch) => ch.ujian === value).length;
            return (
              <button
                key={value}
                type="button"
                aria-pressed={isActive}
                className={`${styles.scopePill} ${isActive ? styles.scopePillActive : ''}`}
                onClick={() => setScope(value as ExamScope)}
              >
                <span>{label}</span>
                <span className={styles.scopeCount}>{count}</span>
              </button>
            );
          })}
        </div>
      </div>
      {visibleChapters.length === 0 ? <p role="status">Belum ada bab {scope && examScopeLabels[scope]} untuk {activeCourse.title}.</p> : <ChapterModules
        chapters={visibleChapters}
        color={activeCourse.color}
        completed={completed}
        lastUrl={progress.last}
      />}
    </section>
  );
}

export function ReadingDashboard({ site, courses }: { site: string; courses: CourseDashboardItem[] }) {
  const [progress, setProgress] = useState<Progress>(empty);
  useEffect(() => {
    const sync = () => setProgress(read(`bacaan:${site}`));
    sync();
    window.addEventListener('storage', sync);
    window.addEventListener('bacaan:ubah', sync);
    return () => {
      window.removeEventListener('storage', sync);
      window.removeEventListener('bacaan:ubah', sync);
    };
  }, [site]);
  const completed = new Set(progress.complete);
  const lastCourse = courses.find((course) => course.pages.some(({ url }) => url === progress.last));
  const last = lastCourse?.pages.find(({ url }) => url === progress.last);

  const totalPages = courses.reduce((sum, c) => sum + c.pages.length, 0);
  const totalDone = courses.reduce((sum, c) => sum + c.pages.filter((p) => completed.has(p.url)).length, 0);

  return (
    <>
      {last && lastCourse && (
        <section className={styles.resume} aria-labelledby="resume-title" data-color={lastCourse.color}>
          <div className={styles.iconTile}><Bookmark size={21} aria-hidden /></div>
          <div className={styles.resumeInfo}>
            <span className={styles.resumeKicker}><Sparkles size={13} aria-hidden /> Lanjutkan bacaan terakhir</span>
            <h2 id="resume-title">{last.title}</h2>
            <p>{lastCourse.title}</p>
          </div>
          <Link className={`action primary ${styles.button}`} href={last.url}>Lanjutkan <ArrowRight size={16} aria-hidden /></Link>
        </section>
      )}

      <section className={styles.section} aria-labelledby="dashboard-courses">
        <header className={styles.sectionHeader}>
          <div>
            <h2 id="dashboard-courses">Progres mata kuliah</h2>
            <p className={styles.sectionSub}>{totalDone} dari {totalPages} subbab ditandai selesai</p>
          </div>
          <Link className={styles.textLink} href="/latihan">Semua bank soal <ArrowRight size={16} aria-hidden /></Link>
        </header>

        <div className={styles.courseGrid}>
          {courses.map((course) => {
            const finished = course.pages.filter(({ url }) => completed.has(url)).length;
            const total = course.pages.length;
            const pct = total > 0 ? Math.round((finished / total) * 100) : 0;
            const first = course.pages.find(({ url }) => !completed.has(url)) ?? course.pages[0];
            const uasLessons = course.chapters.filter((ch) => ch.ujian === 'uas').flatMap((ch) => ch.lessons);
            const uasDone = uasLessons.filter(({ url }) => completed.has(url)).length;
            const nextUas = uasLessons.find(({ url }) => !completed.has(url)) ?? uasLessons[0];

            return (
              <article className={styles.course} key={course.slug} data-color={course.color}>
                <div className={styles.courseCardTop}>
                  <div className={styles.iconTile}><BookOpen size={21} aria-hidden /></div>
                  <div className={styles.courseBadges}>
                    {Boolean(course.uasChapters) && <span className="uas-pill"><Flame size={12} aria-hidden /> {course.uasChapters} bab UAS</span>}
                    {total > 0 && finished === total && <span className={styles.donePill}><CheckCircle2 size={12} aria-hidden /> Tuntas</span>}
                  </div>
                </div>
                <h3>{course.title}</h3>
                {first ? (
                  <div className={styles.courseProgress}>
                    <div className={styles.progressLabelRow}>
                      <span>{finished} dari {total} subbab selesai</span>
                      <strong>{pct}%</strong>
                    </div>
                    <div className={styles.progressTrack} aria-hidden>
                      <div className={styles.progressFill} style={{ width: `${pct}%` }} />
                    </div>
                    {uasLessons.length > 0 && (
                      <p className={styles.uasProgressNote}>
                        Fokus UAS: <strong>{uasDone}/{uasLessons.length}</strong> subbab selesai
                      </p>
                    )}
                  </div>
                ) : <p>Belum ada materi yang bisa dibuka.</p>}
                {(first || nextUas || course.hasQuestions) && (
                  <div className={styles.courseLinks}>
                    {nextUas ? (
                      <Link className={styles.courseBtnPrimary} href={nextUas.url}>
                        <Flame size={14} aria-hidden />
                        <span>{uasDone > 0 ? 'Lanjut Fokus UAS' : 'Mulai Fokus UAS'}</span>
                        <ArrowRight size={15} aria-hidden />
                      </Link>
                    ) : first && (
                      <Link className={styles.courseBtnPrimary} href={first.url}>
                        {finished > 0 ? 'Lanjut belajar' : 'Mulai belajar'} <ArrowRight size={15} aria-hidden />
                      </Link>
                    )}
                    {nextUas && first && (
                      <Link className={styles.courseBtnSecondary} href={first.url}>
                        Mulai dari awal
                      </Link>
                    )}
                    {course.hasQuestions && (
                      <Link
                        className={styles.courseBtnSecondary}
                        href={uasLessons.length > 0 ? `/latihan/${course.slug}?fokus=uas` : `/latihan/${course.slug}`}
                      >
                        <ListChecks size={15} aria-hidden /> {uasLessons.length > 0 ? 'Latihan UAS' : 'Bank soal'}
                      </Link>
                    )}
                  </div>
                )}
              </article>
            );
          })}
        </div>
      </section>

      <CourseSyllabusExplorer
        site={site}
        courses={courses}
        heading="Daftar bab & jalur belajar"
        subheading="Ikuti urutan subbab per bab. Subbab yang sudah selesai otomatis tercentang hijau."
      />
    </>
  );
}
