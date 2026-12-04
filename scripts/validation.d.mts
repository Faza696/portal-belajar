export const root: string;
export type ValidationMode = 'produksi' | 'pratinjau' | 'pilot';
export function mode(): ValidationMode;
export function selectedLessons(mode: ValidationMode): readonly string[];
export function filesUnder(dir: string, extensions: string[]): string[];
export function report(file: string, line: number, message: string): void;
export function checkText(value: string, file: string, line?: number): void;
export function checkImages(value: string, file: string, startLine?: number): void;
export function checkResult(record: {
  matkul: string;
  bab: string;
  subbab: string;
  id: string;
  hasil: string | number;
  file: string;
  line: number;
}): void;
