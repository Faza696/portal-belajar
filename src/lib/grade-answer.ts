import { normalizeAnswer, parseAnswerNumber } from './answer-number';
import type { Soal } from '../../scripts/soal-schema';

export function isCorrectAnswer(question: Pick<Soal, 'tipe' | 'jawaban' | 'toleransi'>, answer: string) {
  if (question.tipe === 'uraian' || !answer.trim()) return false;
  if (question.tipe === 'isian') {
    const expected = parseAnswerNumber(question.jawaban);
    const submitted = parseAnswerNumber(answer);
    if (expected !== null && submitted !== null) {
      const rounding = Number.EPSILON * Math.max(Math.abs(expected), Math.abs(submitted));
      return Math.abs(submitted - expected) <= (question.toleransi ?? 0) + rounding;
    }
  }
  return normalizeAnswer(answer) === normalizeAnswer(question.jawaban);
}
