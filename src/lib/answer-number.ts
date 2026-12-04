export function normalizeAnswer(value: string) {
  return value.normalize('NFKC').replace(/[−–]/g, '-').replace(/\s+/g, '').toLowerCase();
}

const decimal = '[+-]?(?:\\d+(?:\\.\\d+)?|\\.\\d+)(?:e[+-]?\\d+)?';
const fraction = new RegExp(`^(${decimal})(?:/(${decimal}))?$`);

export function parseAnswerNumber(value: string): number | null {
  const match = fraction.exec(normalizeAnswer(value).replace(/,/g, '.'));
  if (!match) return null;
  const denominator = Number(match[2] ?? 1);
  if (!Number.isFinite(denominator)) return null;
  const number = Number(match[1]) / denominator;
  return Number.isFinite(number) ? number : null;
}
