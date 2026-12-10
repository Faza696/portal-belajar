import { SITE } from "@/config/sites";

export const XP_BY_SOURCE = { read: 10, correct: 20 } as const;

export const LEARNING_TIERS = [
  { minimum: 0, label: "Baru Belajar" },
  { minimum: 100, label: "Mulai Paham" },
  { minimum: 300, label: "Si Pintar" },
  { minimum: 600, label: "Si Ambis" },
  { minimum: 1000, label: SITE === "umum" ? "Suhu Ruang Umum" : "Suhu Statistika" },
] as const;

export function getLearningTier(xp: number) {
  return LEARNING_TIERS.findLast(({ minimum }) => xp >= minimum) ?? LEARNING_TIERS[0];
}

export type LearningActivity =
  | { source: "read"; target: string }
  | { source: "correct"; target: string; answer: string };
export type LearningProfile = { nickname: string | null; xp: number; rank: number | null };
export type LeaderboardEntry = {
  nickname: string; xp: number; rank: number; isYou: boolean; isDemo?: boolean;
  readCount: number; correctCount: number;
};
export type LeaderboardSnapshot = {
  mode: "live" | "demo";
  entries: LeaderboardEntry[];
  total: number;
  profile: LearningProfile | null;
  awardedXp?: number;
};
export type LearningMutation =
  | { action: "profile"; nickname: string }
  | ({ action: "award" } & LearningActivity);

export function parseNickname(value: string) {
  const nickname = value.normalize("NFKC").trim().replace(/ +/g, " ");
  return /^[\p{L}\p{N}][\p{L}\p{M}\p{N} ._-]{1,23}$/u.test(nickname) ? nickname : null;
}

