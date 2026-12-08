import 'server-only';
import { createHash } from 'node:crypto';
import { SITE } from '@/config/sites';
import {
  parseNickname, XP_BY_SOURCE,
  type LeaderboardEntry, type LeaderboardSnapshot, type LearningActivity,
} from '@/lib/learning-profile';

type Member = { id: string; nickname: string };
type ProgressStore = {
  members: () => Promise<Member[]>;
  events: () => Promise<string[]>;
  saveNickname: (id: string, nickname: string) => Promise<void>;
  insertEvent: (event: string) => Promise<boolean>;
};

const hash = (value: string) => createHash('sha256').update(value).digest('hex');
export const profileId = hash;

class StorageRequestError extends Error {
  constructor(readonly status: number, readonly code: string | undefined) {
    super('Penyimpanan progres tidak dapat diakses');
  }
}

function duplicate(error: unknown) {
  return error instanceof StorageRequestError &&
    (error.status === 409 || error.code === 'Duplicate' || error.code === 'ResourceAlreadyExists');
}

const bucket = 'learning-progress';
const profiles = SITE + '/profiles';
const events = SITE + '/events';
const jsonHeaders = { 'Content-Type': 'application/json' };

async function storage(path: string, init?: RequestInit) {
  const url = process.env.SUPABASE_URL;
  const key = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!url || !key) throw new Error('Konfigurasi Supabase belum lengkap.');
  const headers = new Headers(init?.headers);
  headers.set('apikey', key);
  headers.set('Authorization', 'Bearer ' + key);
  const response = await fetch(new URL('/storage/v1/' + path, url), { ...init, headers, cache: 'no-store' });
  if (!response.ok) {
    const detail = await response.json().catch(() => null) as { statusCode?: number | string; code?: string; error?: string } | null;
    throw new StorageRequestError(Number(detail?.statusCode) || response.status, detail?.code || detail?.error);
  }
  return response;
}

async function getBucket() {
  try {
    const response = await storage('bucket/' + bucket);
    const data = await response.json() as { public?: boolean };
    if (data.public !== false) throw new Error('Bucket progres harus privat.');
    return true;
  } catch (error) {
    if (error instanceof StorageRequestError && (error.status === 404 || error.code === 'NoSuchBucket')) return false;
    throw error;
  }
}

async function createBucket() {
  try {
    await storage('bucket', {
      method: 'POST', headers: jsonHeaders,
      body: JSON.stringify({ id: bucket, name: bucket, public: false, allowed_mime_types: ['application/json'], file_size_limit: 8192 }),
    });
  } catch (error) {
    if (!duplicate(error) || !await getBucket()) throw error;
  }
}

async function listNames(prefix: string) {
  const names = new Set<string>();
  const limit = 1000;
  let offset = 0;
  while (true) {
    const response = await storage('object/list/' + bucket, {
      method: 'POST', headers: jsonHeaders,
      body: JSON.stringify({ prefix, limit, offset, sortBy: { column: 'name', order: 'asc' } }),
    });
    const page = await response.json() as { name: string }[];
    for (const { name } of page) names.add(name);
    if (page.length < limit) return [...names];
    offset += page.length;
  }
}

const liveStore: ProgressStore = {
  async members() {
    const ids = (await listNames(profiles)).filter((name) => /^[a-f0-9]{64}$/.test(name));
    const result: Member[] = [];
    for (let start = 0; start < ids.length; start += 20) {
      const members = await Promise.all(ids.slice(start, start + 20).map(async (id) => {
        const response = await storage('object/authenticated/' + bucket + '/' + profiles + '/' + id);
        const data = await response.json() as { nickname?: unknown };
        if (typeof data.nickname !== 'string') throw new Error('Nama profil tidak dapat dibaca.');
        const nickname = parseNickname(data.nickname);
        if (!nickname) throw new Error('Nama profil tidak valid.');
        return { id, nickname };
      }));
      result.push(...members);
    }
    return result;
  },
  events: () => listNames(events),
  async saveNickname(id, nickname) {
    await storage('object/' + bucket + '/' + profiles + '/' + id, {
      method: 'POST', headers: { ...jsonHeaders, 'x-upsert': 'true', 'Cache-Control': 'max-age=0' },
      body: JSON.stringify({ nickname }),
    });
  },
  async insertEvent(event) {
    try {
      await storage('object/' + bucket + '/' + events + '/' + event, {
        method: 'POST', headers: jsonHeaders, body: '{}',
      });
      return true;
    } catch (error) {
      if (duplicate(error)) return false;
      throw error;
    }
  },
};

const globalScope = globalThis as typeof globalThis & {
  learningProgressDemo?: Map<string, { members: Map<string, string>; events: Set<string> }>;
};

function demoStore(): ProgressStore {
  const sites = globalScope.learningProgressDemo ??= new Map();
  const state = sites.get(SITE) ?? { members: new Map<string, string>(), events: new Set<string>() };
  sites.set(SITE, state);
  return {
    async members() {
      return [...state.members].map(([id, nickname]) => ({ id, nickname }));
    },
    async events() {
      return [...state.events];
    },
    async saveNickname(id, nickname) {
      state.members.set(id, nickname);
    },
    async insertEvent(event) {
      if (state.events.has(event)) return false;
      state.events.add(event);
      return true;
    },
  };
}

export async function getProgressStore(write = false) {
  if (!process.env.SUPABASE_URL && !process.env.SUPABASE_SERVICE_ROLE_KEY) {
    return { store: demoStore(), mode: 'demo' as const, available: true };
  }
  const exists = await getBucket();
  if (write && !exists) await createBucket();
  return { store: liveStore, mode: 'live' as const, available: exists || write };
}

const demoExamples = [
  { id: 'demo-awan', nickname: 'Awan', xp: 380, readCount: 18, correctCount: 10, isDemo: true },
  { id: 'demo-kenanga', nickname: 'Kenanga', xp: 220, readCount: 12, correctCount: 5, isDemo: true },
  { id: 'demo-nara', nickname: 'Nara', xp: 90, readCount: 5, correctCount: 2, isDemo: true },
];

export async function leaderboard(
  id: string, { store, mode, available }: Awaited<ReturnType<typeof getProgressStore>>,
): Promise<LeaderboardSnapshot> {
  const [members, eventNames] = available ? await Promise.all([store.members(), store.events()]) : [[], []];
  const totals = new Map<string, { xp: number; readCount: number; correctCount: number }>();
  for (const event of eventNames) {
    const match = /^([a-f0-9]{64})-(read|correct)-[a-f0-9]{64}$/.exec(event);
    if (!match) continue;
    const [, member, source] = match;
    const row = totals.get(member) ?? { xp: 0, readCount: 0, correctCount: 0 };
    if (source === 'read') { row.xp += XP_BY_SOURCE.read; row.readCount += 1; }
    else { row.xp += XP_BY_SOURCE.correct; row.correctCount += 1; }
    totals.set(member, row);
  }

  const rankedMembers = members.map((member) => ({
    ...member,
    xp: totals.get(member.id)?.xp ?? 0,
    readCount: totals.get(member.id)?.readCount ?? 0,
    correctCount: totals.get(member.id)?.correctCount ?? 0,
    isDemo: false,
  }));
  if (mode === 'demo') rankedMembers.push(...demoExamples);
  const ordered = rankedMembers.sort((left, right) => right.xp - left.xp ||
      left.nickname.localeCompare(right.nickname, 'id') || left.id.localeCompare(right.id));
  const entries: LeaderboardEntry[] = ordered.map(({ id: member, nickname, xp, readCount, correctCount, isDemo }, index) => ({
    nickname, xp, readCount, correctCount, rank: index + 1, isYou: member === id, isDemo,
  }));
  const own = entries.find(({ isYou }) => isYou);
  const xp = totals.get(id)?.xp ?? 0;
  return {
    mode, entries,
    total: entries.length,
    profile: own ? { nickname: own.nickname, xp: own.xp, rank: own.rank } :
      xp > 0 ? { nickname: null, xp, rank: null } : null,
  };
}

export async function awardActivity(store: ProgressStore, id: string, { source, target }: LearningActivity) {
  // Activity is append-only. A retry or concurrent request writes the same key.
  const event = id + '-' + source + '-' + hash(target);
  return await store.insertEvent(event) ? XP_BY_SOURCE[source] : 0;
}

