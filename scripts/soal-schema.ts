import { z } from 'zod';
import { parseAnswerNumber } from '../src/lib/answer-number';

const text = z.string().trim().min(1);
const slug = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

export const soalSchema = z.object({
  id: text.regex(/^[a-z][a-z0-9]*-\d{2}-\d{2}-\d{3}$/),
  subbab: text.regex(slug),
  tipe: z.enum(['pg', 'isian', 'uraian', 'benar-salah']),
  tingkat: z.union([z.literal(1), z.literal(2), z.literal(3)]),
  sumber: text,
  gratis: z.boolean(),
  soal: text,
  pilihan: z.array(text).default([]),
  jawaban: text,
  toleransi: z.number().finite().nonnegative().nullish(),
  pembahasan: text,
  petunjuk: text.optional(),
  tag: z.array(text).min(1),
  hitungan: z.boolean().optional(),
  hasil: z.union([text, z.number().finite()]).optional(),
  ujian: z.enum(['pra-uts', 'uas']).optional(),
}).superRefine((soal, context) => {
  const issue = (path: string, message: string) => context.addIssue({ code: 'custom', path: [path], message });
  if (soal.tipe === 'pg') {
    if (soal.pilihan.length < 4 || soal.pilihan.length > 5 || new Set(soal.pilihan).size !== soal.pilihan.length) {
      issue('pilihan', 'Soal pg membutuhkan 4–5 opsi yang berbeda.');
    }
    if (!/^[A-E]$/.test(soal.jawaban) || soal.jawaban.charCodeAt(0) - 65 >= soal.pilihan.length) {
      issue('jawaban', 'Huruf jawaban pg harus menunjuk ke salah satu opsi.');
    }
  } else if (soal.pilihan.length) {
    issue('pilihan', 'Opsi pilihan dipakai untuk soal pg.');
  }
  if (soal.tipe === 'benar-salah' && !/^(benar|salah)$/i.test(soal.jawaban)) {
    issue('jawaban', 'Jawaban harus Benar atau Salah.');
  }
  if (soal.toleransi != null && (soal.tipe !== 'isian' || parseAnswerNumber(soal.jawaban) === null)) {
    issue('toleransi', 'Toleransi berlaku untuk isian dengan jawaban numerik.');
  }
  if (soal.hitungan === false && soal.hasil !== undefined) {
    issue('hasil', 'Soal bertanda hitungan: false tidak boleh sekaligus memiliki hasil hitungan.');
  }
  if (soal.hitungan === true && soal.hasil === undefined) issue('hasil', 'Isi hasil hitungan.');
});

export const bankSoalSchema = z.array(soalSchema).min(1);
export type Soal = z.infer<typeof soalSchema>;
