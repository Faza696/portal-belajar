'use client';

import type { LeaderboardSnapshot, LearningActivity, LearningMutation } from './learning-profile';

const prefix = (site: string) => 'learning:' + site + ':';
const eventKey = (site: string, item: LearningActivity) => prefix(site) + item.source + ':' + item.target;
let queue: Promise<unknown> = Promise.resolve();

export class LearningRequestError extends Error {
  constructor(readonly status: number) {
    super('Profil belum tersinkron. Coba lagi saat koneksi tersedia.');
  }
}

async function request(mutation?: LearningMutation): Promise<LeaderboardSnapshot> {
  const response = await fetch('/api/leaderboard', mutation ? {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(mutation),
  } : { cache: 'no-store' });
  if (!response.ok) throw new LearningRequestError(response.status);
  return response.json();
}

function readActivity(site: string, key: string) {
  const suffix = key.slice(prefix(site).length);
  const value = localStorage.getItem(key);
  if (!value) return null;
  if (suffix.startsWith('read:')) {
    return { activity: { source: 'read', target: suffix.slice(5) } as const, sent: value === 'sent' };
  }
  if (!suffix.startsWith('correct:')) return null;
  try {
    const data = JSON.parse(value) as { answer?: unknown; sent?: unknown } | null;
    if (typeof data?.answer === 'string') {
      return {
        activity: { source: 'correct', target: suffix.slice(8), answer: data.answer } as const,
        sent: data.sent === true,
      };
    }
  } catch {
    // Old answer events did not retain the submitted answer.
  }
  return null;
}

function saveActivity(site: string, activity: LearningActivity, sent: boolean) {
  const value = activity.source === 'read' ?
    (sent ? 'sent' : 'pending') : JSON.stringify({ answer: activity.answer, sent });
  localStorage.setItem(eventKey(site, activity), value);
}

export function syncLearning(site: string, nickname?: string): Promise<LeaderboardSnapshot> {
  const run = async () => {
    let snapshot = await request();
    const nameKey = prefix(site) + 'name';
    const restore = snapshot.mode === 'demo' && !snapshot.profile;
    const name = nickname ?? (restore ? localStorage.getItem(nameKey) : null);
    if (name) {
      snapshot = await request({ action: 'profile', nickname: name });
      localStorage.setItem(nameKey, name);
    }
    const keys = Object.keys(localStorage).filter(key =>
      key.startsWith(prefix(site) + 'read:') || key.startsWith(prefix(site) + 'correct:'));
    for (const key of keys) {
      const stored = readActivity(site, key);
      if (!stored) {
        localStorage.removeItem(key);
        continue;
      }
      if (!restore && stored.sent) continue;
      try {
        snapshot = await request({ action: 'award', ...stored.activity });
        saveActivity(site, stored.activity, true);
      } catch (error) {
        if (error instanceof LearningRequestError && [400, 404, 422].includes(error.status)) {
          localStorage.removeItem(key);
          continue;
        }
        // Kegagalan sementara (429/5xx/jaringan) pada satu aktivitas tertunda
        // tidak boleh menggagalkan seluruh sinkronisasi: snapshot peringkat
        // yang sudah berhasil dimuat tetap dipakai, dan aktivitas ini dicoba
        // lagi pada sinkronisasi berikutnya.
        break;
      }
    }
    return snapshot;
  };
  const locked = async (): Promise<LeaderboardSnapshot> =>
    navigator.locks ? await navigator.locks.request(prefix(site), run) : run();
  const next = queue.then(locked, locked);
  queue = next.catch(() => undefined);
  return next;
}

export function awardLearning(site: string, item: LearningActivity) {
  try {
    const key = eventKey(site, item);
    if (!readActivity(site, key)) saveActivity(site, item, false);
    void syncLearning(site).catch(() => undefined);
  } catch {
    // The activity can still be credited when browser storage is disabled.
    void request({ action: 'award', ...item }).catch(() => undefined);
  }
}
