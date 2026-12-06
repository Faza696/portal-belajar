import { randomBytes } from 'node:crypto';
import { NextRequest } from 'next/server';
import { z } from 'zod';
import { SITE, site } from '@/config/sites';
import { isCorrectAnswer } from '@/lib/grade-answer';
import { parseNickname, type LearningActivity } from '@/lib/learning-profile';
import { getQuestions } from '@/lib/questions';
import { awardActivity, getProgressStore, leaderboard, profileId } from '@/lib/server/learning-progress';
import { clientIp, HttpError, json, rate, route, sameOrigin } from '@/lib/server/http';
import { getMaterialSource } from '@/lib/source';

export const dynamic = 'force-dynamic';

const cookieName = 'progres-' + SITE;
const awardFields = { action: z.literal('award'), target: z.string().max(240) };
const mutationSchema = z.union([
  z.object({ action: z.literal('profile'), nickname: z.string().max(96) }),
  z.object({ ...awardFields, source: z.literal('read') }),
  z.object({ ...awardFields, source: z.literal('correct'), answer: z.string().trim().min(1).max(1000) }),
]);

function identity(request: NextRequest) {
  const stored = request.cookies.get(cookieName)?.value;
  const fresh = !stored || !/^[a-zA-Z0-9_-]{43}$/.test(stored);
  const token = fresh ? randomBytes(32).toString('base64url') : stored;
  return { token, id: profileId(token), fresh };
}

function responseFor(session: ReturnType<typeof identity>, data: unknown) {
  const response = json(data);
  if (session.fresh) {
    response.cookies.set(cookieName, session.token, {
      httpOnly: true, sameSite: 'lax', secure: process.env.NODE_ENV === 'production',
      path: '/api/leaderboard', maxAge: 365 * 24 * 60 * 60,
    });
  }
  return response;
}

async function assertAwardable(activity: LearningActivity) {
  const { source, target } = activity;
  if (source === 'read') {
    if (!/^\/belajar\/[a-z0-9-]+\/materi(?:\/[a-z0-9-]+){1,2}$/.test(target)) {
      throw new HttpError(400, 'Alamat materi tidak valid.');
    }
    const material = await getMaterialSource();
    if (material.getPage(target.split('/').slice(2))?.url === target) return;
  } else {
    if (!/^[a-z][a-z0-9]*-\d{2}-\d{2}-\d{3}$/.test(target)) {
      throw new HttpError(400, 'Kode soal tidak valid.');
    }
    const questions = await Promise.all(site.courses.map(({ slug }) => getQuestions(slug)));
    const question = questions.flat().find((item) => item.id === target);
    if (question) {
      if (!isCorrectAnswer(question, activity.answer)) {
        throw new HttpError(422, 'Jawaban belum bisa memperoleh XP.');
      }
      return;
    }
  }
  throw new HttpError(404, 'Aktivitas belajar tidak tersedia.');
}

export const GET = route(async (request: Request) => {
  const session = identity(request as NextRequest);
  return responseFor(session, await leaderboard(session.id, await getProgressStore()));
});

export const POST = route(async (request: Request) => {
  sameOrigin(request);
  if (request.headers.get('sec-fetch-site') === 'cross-site') {
    throw new HttpError(403, 'Asal permintaan tidak diizinkan.');
  }
  if (request.headers.get('content-type')?.split(';')[0].trim() !== 'application/json') {
    throw new HttpError(415, 'Gunakan format JSON.');
  }

  const mutation = mutationSchema.parse(await request.json().catch(() => null));
  const session = identity(request as NextRequest);
  // Batasi tebakan jawaban XP dan spam ganti nama: per profil dan per IP.
  // Batas per IP hanya diterapkan bila IP klien benar-benar teridentifikasi;
  // tanpa header tepercaya semua klien berbagi ember 'unknown' yang sama.
  await rate('leaderboard', session.id, 120, 900);
  const ip = clientIp(request);
  if (ip !== 'unknown') await rate('leaderboard_ip', ip, 300, 900);
  if (mutation.action === 'profile') {
    const nickname = parseNickname(mutation.nickname);
    if (!nickname) throw new HttpError(400, 'Nama panggilan harus berisi 2–24 huruf, angka, spasi, atau tanda . _ -.');
    const progress = await getProgressStore(true);
    await progress.store.saveNickname(session.id, nickname);
    return responseFor(session, { ...await leaderboard(session.id, progress), awardedXp: 0 });
  }

  await assertAwardable(mutation);
  const progress = await getProgressStore(true);
  const awardedXp = await awardActivity(progress.store, session.id, mutation);
  return responseFor(session, { ...await leaderboard(session.id, progress), awardedXp });
});

