export type NormalRegion = "left" | "right" | "between" | "tails";
export type StandardInterval = readonly [number, number];

export type MiniZTable = {
  rows: number[];
  cols: number[];
  cells: number[][];
  activeRowIndex: number;
  activeColIndex: number;
  clamped: boolean;
};

export const MAX_Z = 8;
const MAX_TABLE_Z = 3.99;

function normalDensity(z: number): number {
  return Math.exp((-z * z) / 2) / Math.sqrt(2 * Math.PI);
}

function integrateDensity(from: number, to: number): number {
  // Composite Simpson quadrature keeps short intervals meaningful without
  // subtracting two nearly equal cumulative probabilities.
  if (!Number.isFinite(from) || !Number.isFinite(to) || to <= from) return 0;
  const segments = 512;
  const step = (to - from) / segments;
  let sum = normalDensity(from) + normalDensity(to);
  for (let i = 1; i < segments; i += 1) {
    sum += (i % 2 === 0 ? 2 : 4) * normalDensity(from + i * step);
  }
  return Math.max(0, (sum / (3 * segments)) * (to - from));
}

function upperTail(absZ: number): number {
  if (!Number.isFinite(absZ)) {
    if (Number.isNaN(absZ)) return NaN;
    return absZ > 0 ? 0 : 0.5;
  }
  if (absZ <= 0) return 0.5;
  if (absZ >= 38) return 0;
  if (absZ >= 10) {
    // Mills ratio upper/lower guard for extreme tails so upperTail is always >= 0.
    return Math.min(0.5, Math.max(0, normalDensity(absZ) / absZ));
  }
  // Beyond 10, less than 8 × 10⁻²⁴ of the distribution remains.
  return Math.min(0.5, Math.max(0, integrateDensity(absZ, 10)));
}

export function tableScore(z: number): number {
  if (!Number.isFinite(z)) return 0;
  const [mantissa, exponent = "0"] = Math.abs(z).toString().split("e");
  const hundredths = Number(mantissa + "e" + (Number(exponent) + 2));
  if (!Number.isFinite(hundredths)) return MAX_TABLE_Z;
  return Math.round(hundredths) / 100;
}

export function tableArea(z: number): number {
  if (!Number.isFinite(z)) return 0;
  return Number(Math.max(0, Math.min(0.5, 0.5 - upperTail(tableScore(z)))).toFixed(4));
}

export function normalCdf(z: number): number {
  if (!Number.isFinite(z)) {
    if (Number.isNaN(z)) return NaN;
    return z < 0 ? 0 : 1;
  }
  const tail = upperTail(Math.abs(z));
  return z < 0 ? tail : 1 - tail;
}

export function normalArea(region: NormalRegion, z: number, endZ = z): number {
  if (Number.isNaN(z) || Number.isNaN(endZ)) return 0;
  if (region === "between") {
    if (z >= endZ) return 0;
    if (z === -Infinity && endZ === Infinity) return 1;
    const from = Math.max(-10, z);
    const to = Math.min(10, endZ);
    if (to <= from) return 0;
    return Math.min(1, Math.max(0, integrateDensity(from, to)));
  }

  const tail = upperTail(Math.abs(z));
  if (region === "left") return z < 0 ? tail : 1 - tail;
  if (region === "right") return z < 0 ? 1 - tail : tail;
  return Math.min(1, Math.max(0, 2 * tail));
}

export function inverseBoundary(region: NormalRegion, area: number): number {
  if (!Number.isFinite(area)) return 0;
  if (area <= 0) {
    if (region === "left") return -MAX_Z;
    if (region === "between") return 0;
    return MAX_Z;
  }
  if (area >= 1) {
    if (region === "left") return MAX_Z;
    if (region === "right") return -MAX_Z;
    if (region === "tails") return 0;
    return MAX_Z;
  }

  const tail = region === "tails"
    ? area / 2
    : region === "between"
      ? (1 - area) / 2
      : Math.min(area, 1 - area);
  if (tail >= 0.5) return 0;

  let low = 0;
  let high = MAX_Z;
  for (let i = 0; i < 56; i += 1) {
    const middle = (low + high) / 2;
    if (upperTail(middle) > tail) low = middle;
    else high = middle;
  }

  const absZ = (low + high) / 2;
  const negative = (region === "left" && area < 0.5) ||
    (region === "right" && area > 0.5);
  return negative ? -absZ : absZ;
}

export function inverseCutoffs(mean: number, deviation: number, firstZ: number, lastZ = firstZ) {
  if (!Number.isFinite(mean) || !Number.isFinite(deviation) || deviation <= 0) return null;
  if (!Number.isFinite(firstZ) || !Number.isFinite(lastZ)) return null;
  const first = mean + firstZ * deviation;
  const last = mean + lastZ * deviation;
  if (!Number.isFinite(first) || !Number.isFinite(last)) return null;
  if ((firstZ !== 0 && first === mean) || (lastZ !== 0 && last === mean)) return null;
  if (firstZ !== lastZ && first === last) return null;
  return [first, last] as const;
}

export function shadedIntervals(region: NormalRegion, z: number, endZ = z): StandardInterval[] {
  if (!Number.isFinite(z)) return [];
  if (region === "left") return [[-Infinity, z]];
  if (region === "right") return [[z, Infinity]];
  if (region === "tails") return [[-Infinity, -Math.abs(z)], [Math.abs(z), Infinity]];
  if (!Number.isFinite(endZ) || z > endZ) return [];
  return [[z, endZ]];
}

export function buildMiniZTable(z: number): MiniZTable {
  const rawScore = Number.isFinite(z) ? tableScore(z) : 0;
  const clamped = rawScore > MAX_TABLE_Z;
  const score = Math.min(MAX_TABLE_Z, rawScore);
  const totalHundredths = Math.round(score * 100);
  const tenthInt = Math.floor(totalHundredths / 10);
  const hundredthInt = totalHundredths % 10;

  const startRowInt = Math.max(0, Math.min(37, tenthInt - 1));
  const startColInt = Math.max(0, Math.min(7, hundredthInt - 1));

  const rows = [startRowInt, startRowInt + 1, startRowInt + 2].map((r) => r / 10);
  const cols = [startColInt, startColInt + 1, startColInt + 2];
  const cells = rows.map((rowVal) =>
    cols.map((colInt) => tableArea(rowVal + colInt / 100)),
  );

  return {
    rows,
    cols,
    cells,
    activeRowIndex: tenthInt - startRowInt,
    activeColIndex: hundredthInt - startColInt,
    clamped,
  };
}
