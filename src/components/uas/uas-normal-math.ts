export type NormalRegion = "left" | "right" | "between" | "tails";
export type StandardInterval = readonly [number, number];

export const MAX_Z = 8;

function normalDensity(z: number) {
  return Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI);
}

function integrateDensity(from: number, to: number) {
  // Composite Simpson quadrature keeps short intervals meaningful without
  // subtracting two nearly equal cumulative probabilities.
  const segments = 512;
  const step = (to - from) / segments;
  let sum = normalDensity(from) + normalDensity(to);
  for (let i = 1; i < segments; i += 1) {
    sum += (i % 2 === 0 ? 2 : 4) * normalDensity(from + i * step);
  }
  return (sum / (3 * segments)) * (to - from);
}

function upperTail(absZ: number) {
  if (absZ === 0) return 0.5;
  // Beyond 10, less than 8 × 10⁻²⁴ of the distribution remains.
  return Math.min(0.5, integrateDensity(absZ, 10));
}

export function tableScore(z: number) {
  const [mantissa, exponent = "0"] = Math.abs(z).toString().split("e");
  const hundredths = Number(mantissa + "e" + (Number(exponent) + 2));
  return Math.round(hundredths) / 100;
}

export function tableArea(z: number) {
  return Number((0.5 - upperTail(tableScore(z))).toFixed(4));
}

export function normalArea(region: NormalRegion, z: number, endZ = z) {
  if (region === "between") return Math.min(1, integrateDensity(z, endZ));

  const tail = upperTail(Math.abs(z));
  if (region === "left") return z < 0 ? tail : 1 - tail;
  if (region === "right") return z < 0 ? 1 - tail : tail;
  return 2 * tail;
}

export function inverseBoundary(region: NormalRegion, area: number) {
  const tail = region === "tails" ? area / 2 :
    region === "between" ? (1 - area) / 2 : Math.min(area, 1 - area);
  if (tail === 0.5) return 0;

  let low = 0;
  let high = MAX_Z;
  for (let i = 0; i < 52; i += 1) {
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
  const first = mean + firstZ * deviation;
  const last = mean + lastZ * deviation;
  if (!Number.isFinite(first) || !Number.isFinite(last)) return null;
  if ((firstZ !== 0 && first === mean) || (lastZ !== 0 && last === mean)) return null;
  if (firstZ !== lastZ && first === last) return null;
  return [first, last] as const;
}

export function shadedIntervals(region: NormalRegion, z: number, endZ = z): StandardInterval[] {
  if (region === "left") return [[-Infinity, z]];
  if (region === "right") return [[z, Infinity]];
  if (region === "tails") return [[-Infinity, -Math.abs(z)], [Math.abs(z), Infinity]];
  return [[z, endZ]];
}

