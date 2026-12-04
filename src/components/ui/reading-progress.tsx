'use client';
import Link from 'next/link';
import { ArrowRight, Bookmark, BookOpen } from 'lucide-react';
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

  return <button className="action" type="button" aria-pressed={complete} onClick={() => {
    const progress = read(key);
    const next = complete ? progress.complete.filter((url) => url !== path) : [...new Set([...progress.complete, path])];
    localStorage.setItem(key, JSON.stringify({ last: path, complete: next }));
    setComplete(!complete);
  }}>{complete ? 'Selesai dibaca' : 'Tandai selesai'}</button>;
}

type ReadingPage = { title: string; url: string };
type Course = { slug: string; title: string; color: string; pages: ReadingPage[]; hasQuestions: boolean; uasChapters?: number };

export function ReadingDashboard({ site, courses }: { site: string; courses: Course[] }) {
  const [progress, setProgress] = useState<Progress>(empty);
  useEffect(() => setProgress(read(`bacaan:${site}`)), [site]);
  const completed = new Set(progress.complete);
  const lastCourse = courses.find((course) => course.pages.some(({ url }) => url === progress.last));
  const last = lastCourse?.pages.find(({ url }) => url === progress.last);

  return (
    <>
      {last && lastCourse && (
        <section className={styles.resume} aria-labelledby="resume-title" data-color={lastCourse.color}>
          <div className={styles.iconTile}><Bookmark size={21} aria-hidden /></div>
          <div>
            <h2 id="resume-title">Lanjutkan bacaan</h2>
            <p>{lastCourse.title} · {last.title}</p>
          </div>
          <Link className={`action ${styles.button}`} href={last.url}>Lanjutkan <ArrowRight size={16} aria-hidden /></Link>
        </section>
      )}
      <section className={styles.section} aria-labelledby="dashboard-courses">
        <header className={styles.sectionHeader}>
          <h2 id="dashboard-courses">Mata kuliah</h2>
          <Link className={styles.textLink} href="/latihan">Semua latihan <ArrowRight size={16} aria-hidden /></Link>
        </header>
        <div className={styles.courseGrid}>
          {courses.map((course) => {
            const finished = course.pages.filter(({ url }) => completed.has(url)).length;
            const first = course.pages.find(({ url }) => !completed.has(url)) ?? course.pages[0];

            return (
              <article className={styles.course} key={course.slug} data-color={course.color}>
                <div className={styles.courseCardTop}>
                  <div className={styles.iconTile}><BookOpen size={21} aria-hidden /></div>
                  {Boolean(course.uasChapters) && <span className="uas-pill">{course.uasChapters} bab UAS</span>}
                </div>
                <h3>{course.title}</h3>
                {first ? (
                  <div className={styles.courseProgress}>
                    <p>{finished} dari {course.pages.length} subbab selesai</p>
                    <progress aria-label={`Progres ${course.title}`} value={finished} max={course.pages.length} />
                  </div>
                ) : <p>Belum ada materi yang bisa dibuka.</p>}
                {(first || course.hasQuestions) && (
                  <div className={styles.courseLinks}>
                    {first && <Link className={styles.textLink} href={first.url}>Buka materi <ArrowRight size={16} aria-hidden /></Link>}
                    {course.hasQuestions && <Link className={styles.textLink} href={`/latihan/${course.slug}`}>Bank soal <ArrowRight size={16} aria-hidden /></Link>}
                  </div>
                )}
              </article>
            );
          })}
        </div>
      </section>
    </>
  );
}
