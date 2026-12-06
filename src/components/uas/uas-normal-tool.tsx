"use client";

import Link from "next/link";
import { useId, useMemo, useState } from "react";
import { ArrowRight, Calculator, Compass, Sparkles } from "lucide-react";
import {
  buildMiniZTable,
  inverseBoundary,
  inverseCutoffs,
  MAX_Z,
  normalArea,
  shadedIntervals,
  tableArea,
  tableScore,
} from "./uas-normal-math";
import type { NormalRegion } from "./uas-normal-math";
import styles from "./uas-normal-tool.module.css";

const regions = {
  left: "Ekor kiri",
  right: "Ekor kanan",
  between: "Di antara",
  tails: "Dua ekor",
} satisfies Record<NormalRegion, string>;

const regionDescriptions = {
  left: "P(Z ≤ z)",
  right: "P(Z ≥ z)",
  between: "P(z₁ ≤ Z ≤ z₂)",
  tails: "P(|Z| ≥ |z|)",
} satisfies Record<NormalRegion, string>;

type Preset = {
  id: string;
  label: string;
  mode: "forward" | "inverse";
  scale: "z" | "x";
  region: NormalRegion;
  mean: string;
  deviation: string;
  first: string;
  last: string;
  percent: string;
  note: string;
};

const PRESETS: readonly Preset[] = [
  {
    id: "led-garansi",
    label: "LED Garansi 5%",
    mode: "inverse",
    scale: "x",
    region: "left",
    mean: "2000",
    deviation: "200",
    first: "-1",
    last: "1,5",
    percent: "5",
    note: "Pola UTS/UAS Lampu LED (μ = 2.000 jam, σ = 200 jam): batas 5% terpendek memberi Z ≈ −1,645 dan X ≈ 1.671 jam.",
  },
  {
    id: "led-rentang",
    label: "LED 1800–2300 jam",
    mode: "forward",
    scale: "x",
    region: "between",
    mean: "2000",
    deviation: "200",
    first: "1800",
    last: "2300",
    percent: "77,45",
    note: "Pola soal terapan Lampu LED: standardisasi batas 1.800 dan 2.300 menjadi z₁ = −1 dan z₂ = 1,5, lalu jumlahkan luas simetri kiri-kanan.",
  },
  {
    id: "uji-z-2arah-5",
    label: "Uji Z 2 Arah α=5%",
    mode: "inverse",
    scale: "z",
    region: "tails",
    mean: "0",
    deviation: "1",
    first: "-1,96",
    last: "1,96",
    percent: "5",
    note: "Uji hipotesis dua arah dengan α = 5%: masing-masing ekor mendapat 2,5% (0,0250), sehingga luas 0 sampai z_kritis adalah 0,4750 → z = ±1,96.",
  },
  {
    id: "uji-z-1arah-5",
    label: "Uji Z 1 Arah α=5%",
    mode: "inverse",
    scale: "z",
    region: "right",
    mean: "0",
    deviation: "1",
    first: "1,645",
    last: "1,645",
    percent: "5",
    note: "Uji hipotesis satu arah kanan dengan α = 5%: seluruh 5% ada di ekor kanan, sehingga luas 0 sampai z_kritis adalah 0,4500 → z = +1,645.",
  },
  {
    id: "uji-z-2arah-1",
    label: "Uji Z 2 Arah α=1%",
    mode: "inverse",
    scale: "z",
    region: "tails",
    mean: "0",
    deviation: "1",
    first: "-2,576",
    last: "2,576",
    percent: "1",
    note: "Uji hipotesis dua arah dengan α = 1%: tiap ekor mendapat 0,5% (0,0050), sehingga luas 0 sampai z_kritis adalah 0,4950 → z = ±2,576.",
  },
];

const numberFormat = new Intl.NumberFormat("id-ID", { maximumSignificantDigits: 6 });
const fixedOne = new Intl.NumberFormat("id-ID", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
const fixedTwo = new Intl.NumberFormat("id-ID", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const fixedThree = new Intl.NumberFormat("id-ID", { minimumFractionDigits: 3, maximumFractionDigits: 3 });
const fixedFour = new Intl.NumberFormat("id-ID", { minimumFractionDigits: 4, maximumFractionDigits: 4 });

function format(value: number): string {
  if (!Number.isFinite(value)) return "0";
  if (value === 0) return "0";
  const absolute = Math.abs(value);
  if (absolute !== 0 && (absolute < 0.000001 || absolute >= 1e12)) {
    return value.toExponential(5).replace(".", ",");
  }
  return numberFormat.format(value);
}

function formatInputDecimal(value: number, decimals = 2): string {
  if (!Number.isFinite(value)) return "0";
  return Number(value.toFixed(decimals)).toString().replace(".", ",");
}

function formatCutoffs(mean: number, first: number, last: number): string[] {
  const values = [mean, first, last];
  let labels = values.map(format);
  const count = new Set(values).size;
  for (let digits = 7; new Set(labels).size < count && digits <= 17; digits += 1) {
    const formatter = new Intl.NumberFormat("id-ID", {
      maximumSignificantDigits: digits,
      notation: Math.abs(mean) >= 1e12 || (mean !== 0 && Math.abs(mean) < 0.000001) ? "scientific" : "standard",
    });
    labels = values.map((value) => formatter.format(value === 0 ? 0 : value));
  }
  return labels;
}

function readDecimal(text: string): number {
  const value = text.trim().replace(",", ".");
  return /^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$/.test(value) ? Number(value) : NaN;
}

function standardize(value: number, mean: number, deviation: number): number {
  const difference = value - mean;
  return Number.isFinite(difference) ? difference / deviation : value / deviation - mean / deviation;
}

function TableLookup({ z }: { z: number }) {
  const score = fixedTwo.format(tableScore(z));
  const [row, hundredths] = score.split(",");
  const area = tableArea(z);
  if (tableScore(z) > 3.99 || area >= 0.5) {
    return <>Untuk |z| ≈ {score}, luas 0 sampai |z| dibulatkan menjadi 0,5000. Pembulatan ini menutupi luas ekor yang sangat kecil.</>;
  }
  return (
    <>
      Pada tabel dua desimal, |z| ≈ {score} dibaca pada baris <strong>{row},{hundredths[0]}</strong> dan kolom{" "}
      <strong>0,0{hundredths[1]}</strong>. Luas dari 0 sampai |z| adalah <strong>{fixedFour.format(area)}</strong>.
    </>
  );
}

function NormalCurve({ region, z, endZ }: { region: NormalRegion; z: number; endZ: number }) {
  const patternId = useId();
  const bounds = region === "tails"
    ? [-Math.abs(z), Math.abs(z)]
    : region === "between"
      ? [z, endZ]
      : [z];
  const extent = Math.max(4, ...bounds.map((bound) => Math.min(MAX_Z + 0.5, Math.abs(bound) + 0.3)));
  const axisY = 101;
  const x = (value: number) => 24 + ((value + extent) / (2 * extent)) * 312;
  const y = (value: number) => axisY - 82 * Math.exp((-value * value) / 2);
  const trace = (from: number, to: number) =>
    Array.from({ length: 97 }, (_, index) => {
      const point = from + ((to - from) * index) / 96;
      return `${x(point).toFixed(2)} ${y(point).toFixed(2)}`;
    }).join(" L ");
  const intervals = shadedIntervals(region, z, endZ);
  const uniqueBounds = Array.from(new Set(bounds));
  const markers = [{ value: 0, cutoff: uniqueBounds.includes(0) }];
  for (const value of uniqueBounds) {
    if (markers.every((marker) => Math.abs(x(marker.value) - x(value)) >= 36)) {
      markers.push({ value, cutoff: true });
    }
  }
  for (const value of [-2, 2]) {
    if (markers.every((marker) => Math.abs(x(marker.value) - x(value)) >= 43)) {
      markers.push({ value, cutoff: false });
    }
  }

  return (
    <figure className={styles.figure}>
      <svg
        viewBox="0 0 360 134"
        role="img"
        aria-label={`${regions[region]} pada kurva normal baku. Batas z: ${bounds.map(format).join(" dan ")}`}
      >
        <defs>
          <pattern id={patternId} width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
            <rect width="6" height="6" className={styles.shade} />
            <path d="M 0 0 V 6" className={styles.hatch} />
          </pattern>
        </defs>
        {intervals.map(([start, end], index) => {
          const from = Math.max(-extent, start);
          const to = Math.min(extent, end);
          if (to <= from) return null;
          return (
            <path
              key={`${start}-${index}`}
              fill={`url(#${patternId})`}
              d={`M ${x(from)} ${axisY} L ${trace(from, to)} L ${x(to)} ${axisY} Z`}
            />
          );
        })}
        <path d={`M ${trace(-extent, extent)}`} className={styles.curve} />
        <path d={`M 14 ${axisY} H 346`} className={styles.axis} />
        {uniqueBounds.map((bound) => (
          <line key={bound} x1={x(bound)} y1={y(bound)} x2={x(bound)} y2={axisY + 4} className={styles.bound} />
        ))}
        {markers.map(({ value, cutoff }) => (
          <g key={value}>
            <path d={`M ${x(value)} ${axisY} v 5`} className={styles.axis} />
            <text x={x(value)} y="123" textAnchor="middle">
              {cutoff && value !== 0 ? fixedTwo.format(value) : value}
            </text>
          </g>
        ))}
        <text x="355" y="123" textAnchor="end">z</text>
      </svg>
      <figcaption>
        Arsir menunjukkan {regions[region].toLowerCase()}. Garis putus-putus menandai z = {bounds.map(format).join(" dan ")}.
      </figcaption>
    </figure>
  );
}

function TableArithmetic({ region, z, endZ }: { region: NormalRegion; z: number; endZ: number }) {
  const from = tableArea(z);
  const to = tableArea(endZ);
  const a = fixedFour.format(from);
  const b = fixedFour.format(to);

  if (region === "tails") {
    const tail = 0.5 - from;
    return (
      <>
        Kurangi luas tabel dari 0,5000 untuk mendapatkan satu ekor, lalu kalikan dua karena kurva simetris.
        <span className={styles.equation}>0,5000 − {a} = {fixedFour.format(tail)}</span>
        <span className={styles.equation}>2 × {fixedFour.format(tail)} = {fixedFour.format(2 * tail)}</span>
      </>
    );
  }
  if (region === "between") {
    if (z < 0 && endZ > 0) {
      return (
        <>
          Kedua batas mengapit 0, jadi jumlahkan luas dari tiap batas ke tengah.
          <span className={styles.equation}>{a} + {b} = {fixedFour.format(from + to)}</span>
        </>
      );
    }
    const [larger, smaller] = z < 0 ? [a, b] : [b, a];
    return (
      <>
        Interval berada di satu sisi yang sama terhadap 0. Kurangi luas tabel terbesar dengan yang terkecil.
        <span className={styles.equation}>{larger} − {smaller} = {fixedFour.format(Math.abs(from - to))}</span>
      </>
    );
  }
  const add = region === "left" ? z >= 0 : z < 0;
  return (
    <>
      {add
        ? "Daerah arsir mencakup satu sisi penuh (0,5000) ditambah potongan dari 0 sampai batas."
        : "Ambil setengah kurva (0,5000) lalu keluarkan potongan dari 0 sampai batas."}
      <span className={styles.equation}>
        0,5000 {add ? "+" : "−"} {a} = {fixedFour.format(add ? 0.5 + from : 0.5 - from)}
      </span>
    </>
  );
}

function MiniZTableView({ z }: { z: number }) {
  const table = buildMiniZTable(z);
  const absRounded = tableScore(z);

  return (
    <div className={styles.miniTableWrap}>
      <div className={styles.miniTableHead}>
        <span>Cuplikan Tabel Z (Luas 0 s.d. |z|)</span>
        <span className={styles.miniTablePill}>
          {table.clamped ? `|z| ≥ 3,99 (maks. tabel)` : `Sorot |z| = ${fixedTwo.format(absRounded)}`}
        </span>
      </div>
      <div className={styles.miniTableScroll} role="region" aria-label="Cuplikan Tabel Z sekitar nilai z" tabIndex={0}>
        <table className={styles.miniTable}>
          <thead>
            <tr>
              <th scope="col">z</th>
              {table.cols.map((col, colIdx) => (
                <th
                  key={col}
                  scope="col"
                  className={colIdx === table.activeColIndex ? styles.miniColActive : undefined}
                >
                  0,0{col}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {table.rows.map((rowVal, rowIdx) => (
              <tr key={rowVal}>
                <th scope="row" className={rowIdx === table.activeRowIndex ? styles.miniRowActive : undefined}>
                  {fixedOne.format(rowVal)}
                </th>
                {table.cells[rowIdx].map((cellVal, colIdx) => {
                  const isActive = rowIdx === table.activeRowIndex && colIdx === table.activeColIndex;
                  return (
                    <td key={colIdx} className={isActive ? styles.miniCellActive : undefined}>
                      {fixedFour.format(cellVal)}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export function UasNormalTool({ embedded = false }: { embedded?: boolean }) {
  const headingId = useId();
  const resultId = useId();
  const [mode, setMode] = useState<"forward" | "inverse">("forward");
  const [scale, setScale] = useState<"z" | "x">("z");
  const [region, setRegion] = useState<NormalRegion>("between");
  const [mean, setMean] = useState("0");
  const [deviation, setDeviation] = useState("1");
  const [first, setFirst] = useState("-1");
  const [last, setLast] = useState("1,5");
  const [percent, setPercent] = useState("5");
  const [activePresetId, setActivePresetId] = useState<string>("");

  const Heading = embedded ? "h2" : "h1";
  const SubHeading = embedded ? "h3" : "h2";

  const inverse = mode === "inverse";
  const isZScale = scale === "z";
  const mu = isZScale ? 0 : readDecimal(mean);
  const sigma = isZScale ? 1 : readDecimal(deviation);
  const a = readDecimal(first);
  const b = readDecimal(last);
  const percentValue = readDecimal(percent);
  const inputArea = percentValue / 100;
  const validPercent = Number.isFinite(percentValue) && percentValue >= 0.0001 && percentValue <= 99.9999;

  const inverseZ = useMemo(
    () => (inverse && validPercent ? inverseBoundary(region, inputArea) : 0),
    [inverse, validPercent, region, inputArea],
  );

  const activePreset = PRESETS.find((preset) => preset.id === activePresetId);

  let error = "";
  if (!Number.isFinite(mu) || !Number.isFinite(sigma) || sigma <= 0) {
    error = "Masukkan rataan (μ) berupa angka dan simpangan baku (σ) lebih besar dari 0.";
  } else if (inverse) {
    if (!validPercent) error = "Masukkan luas daerah arsir antara 0,0001% sampai 99,9999%.";
  } else if (!Number.isFinite(a) || (region === "between" && !Number.isFinite(b))) {
    error = `Masukkan angka yang valid untuk setiap batas ${isZScale ? "Z" : "X"}.`;
  } else if (region === "between" && a > b) {
    error = "Batas bawah tidak boleh lebih besar dari batas atas.";
  } else if (region === "tails" && a < mu) {
    error = `Untuk dua ekor simetris, batas kanan harus ≥ ${isZScale ? "0" : "rataan (μ)"}.`;
  }

  let z = 0;
  let endZ = 0;
  if (!error) {
    z = inverse ? inverseZ : standardize(a, mu, sigma);
    endZ = region === "between" ? (inverse ? z : standardize(b, mu, sigma)) : z;
    if (inverse && region === "between") z = -z;
    if (!Number.isFinite(z) || !Number.isFinite(endZ)) {
      error = "Nilai batas menghasilkan angka di luar jangkauan numerik.";
    } else if (Math.max(Math.abs(z), Math.abs(endZ)) > MAX_Z) {
      error = "Gunakan batas dalam rentang ±8 simpangan baku dari rataan.";
    } else if (!inverse && region === "between" && a !== b && z === endZ) {
      error = "Kedua batas terlalu dekat untuk dibedakan setelah standardisasi.";
    }
  }

  const twoBoundaries = region === "between" || region === "tails";
  const leftZ = region === "tails" ? -Math.abs(z) : z;
  const cutoffs = !error && inverse ? inverseCutoffs(mu, sigma, leftZ, endZ) : null;
  if (!error && inverse && cutoffs === null) {
    error = "Ketelitian angka tidak cukup untuk menampilkan batas X dari μ dan σ tersebut.";
  }
  const [displayMean, lowX, highX] = cutoffs ? formatCutoffs(mu, ...cutoffs) : ["", "", ""];

  const exactArea = error || inverse ? 0 : normalArea(region, z, endZ);
  const shownArea = inverse ? inputArea : exactArea;
  const lookupArea = region === "tails"
    ? 0.5 - inputArea / 2
    : region === "between"
      ? inputArea / 2
      : Math.abs(0.5 - inputArea);
  const upperLimit = region === "between" ? endZ : Math.abs(z);
  const signedZ = twoBoundaries
    ? `−${format(Math.abs(z))} dan ${format(upperLimit)}`
    : format(z);

  const sliderMin = isZScale ? -3.5 : (Number.isFinite(mu) && Number.isFinite(sigma) && sigma > 0 ? mu - 3.5 * sigma : -3.5);
  const sliderMax = isZScale ? 3.5 : (Number.isFinite(mu) && Number.isFinite(sigma) && sigma > 0 ? mu + 3.5 * sigma : 3.5);
  const sliderStep = isZScale ? 0.05 : (Number.isFinite(sigma) && sigma > 0 ? Math.max(sigma / 40, 0.01) : 0.05);
  const firstSliderValue = Number.isFinite(a) ? Math.min(sliderMax, Math.max(sliderMin, a)) : (isZScale ? 0 : mu);
  const percentSliderValue = Number.isFinite(percentValue) ? Math.min(99.5, Math.max(0.5, percentValue)) : 5;

  function applyScale(nextScale: "z" | "x") {
    setActivePresetId("");
    setScale(nextScale);
    if (nextScale === "z") {
      if (!error && !inverse) {
        setFirst(formatInputDecimal(z, 3));
        if (region === "between") setLast(formatInputDecimal(endZ, 3));
      } else {
        setFirst(region === "tails" ? "1,96" : region === "between" ? "-1" : "0");
        setLast("1,5");
      }
      setMean("0");
      setDeviation("1");
    } else if (mean === "0" && deviation === "1") {
      setMean("2000");
      setDeviation("200");
      if (!inverse) {
        setFirst(region === "tails" ? "2392" : "1800");
        setLast("2300");
      }
    }
  }

  function applyPreset(preset: Preset) {
    setActivePresetId(preset.id);
    setMode(preset.mode);
    setScale(preset.scale);
    setRegion(preset.region);
    setMean(preset.mean);
    setDeviation(preset.deviation);
    setFirst(preset.first);
    setLast(preset.last);
    setPercent(preset.percent);
  }

  return (
    <section className={styles.tool} aria-labelledby={headingId}>
      <header className={styles.header}>
        <div className={styles.headerTop}>
          <div>
            <span className={styles.kicker}>
              <Compass size={14} aria-hidden /> Simulator UAS MSP
            </span>
            <Heading id={headingId} className={styles.title}>
              Kurva Normal &amp; Cara Baca Tabel Z
            </Heading>
          </div>
          {embedded && (
            <Link className={styles.expandLink} href="/uas/tabel-z">
              Buka layar penuh <ArrowRight size={15} aria-hidden />
            </Link>
          )}
        </div>
        <p className={styles.subtitle}>
          Simulasikan soal peluang normal, invers persentil, dan daerah kritis uji Z lengkap dengan arsir kurva serta cuplikan Tabel Z terbatas.
        </p>

        <div className={styles.presetSection}>
          <span className={styles.presetLabel}>
            <Sparkles size={13} aria-hidden /> Preset DNA Soal Dosen:
          </span>
          <div className={styles.presetRow}>
            {PRESETS.map((preset) => (
              <button
                key={preset.id}
                type="button"
                aria-pressed={activePresetId === preset.id}
                className={`${styles.presetBtn} ${activePresetId === preset.id ? styles.presetBtnActive : ""}`}
                onClick={() => applyPreset(preset)}
              >
                {preset.label}
              </button>
            ))}
          </div>
        </div>
      </header>

      <div className={styles.layout}>
        <div className={styles.controls}>
          <div className={styles.controlGroup}>
            <span className={styles.groupLabel}>Yang dicari</span>
            <div className={styles.segmented} role="group" aria-label="Mode perhitungan">
              <button
                type="button"
                aria-pressed={!inverse}
                className={`${styles.segBtn} ${!inverse ? styles.segBtnActive : ""}`}
                onClick={() => { setActivePresetId(""); setMode("forward"); }}
              >
                Cari Peluang (Luas)
              </button>
              <button
                type="button"
                aria-pressed={inverse}
                className={`${styles.segBtn} ${inverse ? styles.segBtnActive : ""}`}
                onClick={() => { setActivePresetId(""); setMode("inverse"); }}
              >
                Invers (Nilai Kritis)
              </button>
            </div>
          </div>

          <div className={styles.controlGroup}>
            <span className={styles.groupLabel}>Skala input</span>
            <div className={styles.segmented} role="group" aria-label="Skala variabel">
              <button
                type="button"
                aria-pressed={isZScale}
                className={`${styles.segBtn} ${isZScale ? styles.segBtnActive : ""}`}
                onClick={() => applyScale("z")}
              >
                Z Baku (μ=0, σ=1)
              </button>
              <button
                type="button"
                aria-pressed={!isZScale}
                className={`${styles.segBtn} ${!isZScale ? styles.segBtnActive : ""}`}
                onClick={() => applyScale("x")}
              >
                Nilai X (μ, σ bebas)
              </button>
            </div>
          </div>

          <div className={styles.controlGroup}>
            <span className={styles.groupLabel}>Daerah kurva</span>
            <div className={styles.regionGrid} role="group" aria-label="Pilih daerah kurva normal">
              {(Object.keys(regions) as NormalRegion[]).map((key) => {
                const isSelected = region === key;
                const label = inverse && key === "between" ? "Tengah simetris" : regions[key];
                return (
                  <button
                    key={key}
                    type="button"
                    aria-pressed={isSelected}
                    className={`${styles.regionBtn} ${isSelected ? styles.regionBtnActive : ""}`}
                    onClick={() => {
                      setActivePresetId("");
                      setRegion(key);
                      if (!inverse && key === "tails" && Number.isFinite(mu) && a < mu) {
                        setFirst(formatInputDecimal(isZScale ? Math.abs(z) : mu + sigma, 2));
                      }
                    }}
                  >
                    <strong>{label}</strong>
                    <span>{regionDescriptions[key]}</span>
                  </button>
                );
              })}
            </div>
          </div>

          {!isZScale && (
            <div className={styles.pair}>
              <label>
                Rataan (μ)
                <input
                  type="text"
                  inputMode="decimal"
                  value={mean}
                  aria-describedby={resultId}
                  aria-invalid={Boolean(error)}
                  onChange={(event) => { setActivePresetId(""); setMean(event.target.value); }}
                />
              </label>
              <label>
                Simpangan baku (σ)
                <input
                  type="text"
                  inputMode="decimal"
                  value={deviation}
                  aria-describedby={resultId}
                  aria-invalid={Boolean(error)}
                  onChange={(event) => { setActivePresetId(""); setDeviation(event.target.value); }}
                />
              </label>
            </div>
          )}

          {inverse ? (
            <div className={styles.controlGroup}>
              <label>
                Luas daerah arsir / α (%)
                <input
                  type="text"
                  inputMode="decimal"
                  value={percent}
                  aria-describedby={resultId}
                  aria-invalid={Boolean(error)}
                  onChange={(event) => { setActivePresetId(""); setPercent(event.target.value); }}
                />
              </label>
              <div className={styles.sliderRow}>
                <input
                  type="range"
                  min={0.5}
                  max={99.5}
                  step={0.5}
                  value={percentSliderValue}
                  aria-label="Geser persentase luas daerah arsir"
                  onChange={(event) => {
                    setActivePresetId("");
                    setPercent(event.target.value.replace(".", ","));
                  }}
                />
                <span className={styles.sliderValue}>{fixedOne.format(percentSliderValue)}%</span>
              </div>
            </div>
          ) : (
            <div className={styles.controlGroup}>
              <div className={styles.pair}>
                <label>
                  {region === "between"
                    ? `Batas bawah ${isZScale ? "Z₁" : "X₁"}`
                    : region === "tails"
                      ? `Batas kanan ${isZScale ? "Z" : "X"}`
                      : `Batas ${isZScale ? "Z" : "X"}`}
                  <input
                    type="text"
                    inputMode="decimal"
                    value={first}
                    aria-describedby={resultId}
                    aria-invalid={Boolean(error)}
                    onChange={(event) => { setActivePresetId(""); setFirst(event.target.value); }}
                  />
                </label>
                {region === "between" ? (
                  <label>
                    Batas atas {isZScale ? "Z₂" : "X₂"}
                    <input
                      type="text"
                      inputMode="decimal"
                      value={last}
                      aria-describedby={resultId}
                      aria-invalid={Boolean(error)}
                      onChange={(event) => { setActivePresetId(""); setLast(event.target.value); }}
                    />
                  </label>
                ) : null}
              </div>
              {region !== "between" && Number.isFinite(sliderMin) && Number.isFinite(sliderMax) && (
                <div className={styles.sliderRow}>
                  <input
                    type="range"
                    min={region === "tails" ? (isZScale ? 0 : mu) : sliderMin}
                    max={sliderMax}
                    step={sliderStep}
                    value={region === "tails" ? Math.max(isZScale ? 0 : mu, firstSliderValue) : firstSliderValue}
                    aria-label={`Geser nilai ${isZScale ? "Z" : "X"}`}
                    onChange={(event) => {
                      setActivePresetId("");
                      setFirst(formatInputDecimal(Number(event.target.value), isZScale ? 2 : 1));
                    }}
                  />
                  <span className={styles.sliderValue}>
                    {isZScale ? "z" : "X"} = {format(firstSliderValue)}
                  </span>
                </div>
              )}
            </div>
          )}
        </div>

        <div className={styles.reading}>
          {activePreset ? <p className={styles.scenario}>{activePreset.note}</p> : null}

          <div className={styles.resultBox} role="status" id={resultId}>
            {error ? (
              <p className={styles.errorText}>{error}</p>
            ) : (
              <div className={styles.summaryGrid}>
                <div className={styles.summaryPrimary}>
                  <span className={styles.summaryLabel}>
                    {inverse ? (isZScale ? "Nilai kritis Z" : "Batas X") : "Luas daerah arsir"}
                  </span>
                  <strong className={styles.summaryValue}>
                    {inverse
                      ? (isZScale
                        ? signedZ
                        : `${lowX}${twoBoundaries ? ` dan ${highX}` : ""}${activePresetId === "led-garansi" ? " jam" : ""}`)
                      : `${fixedFour.format(exactArea)} (${format(100 * exactArea)}%)`}
                  </strong>
                </div>
                <div className={styles.summaryMeta}>
                  <span>
                    <Calculator size={13} aria-hidden />{" "}
                    {inverse
                      ? `Luas ${format(100 * shownArea)}% · z ≈ ${signedZ}`
                      : `Skor Z ≈ ${signedZ}`}
                  </span>
                  {region === "tails" && (
                    <span className={styles.criticalHint}>
                      Daerah tolak H₀ (2 arah): |Z| ≥ {fixedThree.format(Math.abs(z))}
                    </span>
                  )}
                </div>
              </div>
            )}
          </div>

          {!error ? (
            <>
              <NormalCurve region={region} z={z} endZ={endZ} />
              <MiniZTableView z={z} />

              <SubHeading className={styles.stepsHeading}>Langkah membaca Tabel Z (aturan simetri)</SubHeading>
              {inverse ? (
                <ol>
                  <li>Ubah persen yang diarsir menjadi proporsi: {format(percentValue)}% = {format(inputArea)}.</li>
                  <li>
                    {region === "between"
                      ? `Bagi luas tengah merata ke kiri dan kanan dari 0: ${format(inputArea)} ÷ 2`
                      : region === "tails"
                        ? `Bagi luas ke dua ekor sama besar, lalu kurangi dari setengah kurva: 0,5 − (${format(inputArea)} ÷ 2)`
                        : `Ambil selisih luas dengan setengah kurva: |0,5 − ${format(inputArea)}|`}
                    {" = "}<strong>{fixedFour.format(lookupArea)}</strong>. Itulah luas antara 0 dan |z| yang dicari di tabel.
                  </li>
                  <li>
                    Jika tabel memuat luas mendekati {fixedFour.format(lookupArea)}, baca |z| dari baris dan kolomnya.{" "}
                    <TableLookup z={z} />{" "}
                    {twoBoundaries
                      ? "Ambil nilai negatif di kiri dan positif di kanan karena kurva simetris."
                      : z < 0
                        ? "Karena daerah ada di kiri 0, nilai z bertanda negatif."
                        : z > 0
                          ? "Karena daerah ada di kanan 0, nilai z bertanda positif."
                          : "Batas tepat di tengah, sehingga z = 0."}{" "}
                    Hasil numerik z ≈ <strong>{signedZ}</strong>.
                  </li>
                  {!isZScale && (
                    <li>
                      Kembalikan ke satuan X dengan rumus X = μ + z · σ:
                      <span className={styles.equation}>
                        X ≈ {displayMean} + ({format(leftZ)} × {format(sigma)}) ≈ {lowX}
                      </span>
                      {twoBoundaries ? (
                        <span className={styles.equation}>
                          X ≈ {displayMean} + ({format(upperLimit)} × {format(sigma)}) ≈ {highX}
                        </span>
                      ) : null}
                    </li>
                  )}
                </ol>
              ) : (
                <ol>
                  {!isZScale && (
                    <li>
                      Standardisasi batas ke skor Z dengan z = (X − μ) ÷ σ:
                      <span className={styles.equation}>
                        z = ({format(a)} − {format(mu)}) ÷ {format(sigma)} ≈ {format(z)}
                      </span>
                      {region === "between" ? (
                        <span className={styles.equation}>
                          z₂ = ({format(b)} − {format(mu)}) ÷ {format(sigma)} ≈ {format(endZ)}
                        </span>
                      ) : null}
                    </li>
                  )}
                  <li>
                    <TableLookup z={z} />
                    {region === "between" && endZ !== z ? (
                      <>
                        <br />
                        <TableLookup z={endZ} />
                      </>
                    ) : null}{" "}
                    Untuk z negatif, gunakan |z| karena kurva normal simetris terhadap 0.
                  </li>
                  <li>
                    <TableArithmetic region={region} z={z} endZ={endZ} />
                  </li>
                </ol>
              )}
              <p className={styles.note}>
                Model Tabel Z membulatkan |z| ke dua desimal dan luas ke empat desimal; nilai presisi di kotak hasil memakai kuadratur langsung sehingga bisa sedikit berbeda di digit ke-4.
              </p>
            </>
          ) : null}
        </div>
      </div>
    </section>
  );
}
