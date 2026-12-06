"use client";

import { useId, useMemo, useState } from "react";
import { inverseBoundary, inverseCutoffs, MAX_Z, normalArea, shadedIntervals, tableArea, tableScore } from "./uas-normal-math";
import type { NormalRegion } from "./uas-normal-math";
import styles from "./uas-normal-tool.module.css";

const regions = {
  left: "Ekor kiri",
  right: "Ekor kanan",
  between: "Di antara dua batas",
  tails: "Dua ekor simetris",
} satisfies Record<NormalRegion, string>;

const numberFormat = new Intl.NumberFormat("id-ID", { maximumSignificantDigits: 6 });
const fixedTwo = new Intl.NumberFormat("id-ID", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const fixedFour = new Intl.NumberFormat("id-ID", { minimumFractionDigits: 4, maximumFractionDigits: 4 });

function format(value: number) {
  if (value === 0) return "0";
  const absolute = Math.abs(value);
  if (absolute !== 0 && (absolute < 0.000001 || absolute >= 1e12)) {
    return value.toExponential(5).replace(".", ",");
  }
  return numberFormat.format(value);
}

function formatCutoffs(mean: number, first: number, last: number) {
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

function readDecimal(text: string) {
  const value = text.trim().replace(",", ".");
  return /^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$/.test(value) ? Number(value) : NaN;
}

function standardize(value: number, mean: number, deviation: number) {
  const difference = value - mean;
  return Number.isFinite(difference) ? difference / deviation : value / deviation - mean / deviation;
}

function TableLookup({ z }: { z: number }) {
  const score = fixedTwo.format(tableScore(z));
  const [row, hundredths] = score.split(",");
  const area = tableArea(z);
  if (area === 0.5) {
    return <>Untuk |z| ≈ {score}, luas 0 sampai |z| dibulatkan menjadi 0,5000. Pembulatan ini menutupi luas ekor yang sangat kecil.</>;
  }
  return (
    <>
      Pada model tabel dua desimal, |z| ≈ {score} memakai baris {row},{hundredths[0]} dan kolom
      {" 0,0"}{hundredths[1]}. Luas dari 0 sampai |z| dibulatkan menjadi {fixedFour.format(area)}.
    </>
  );
}

function NormalCurve({ region, z, endZ }: { region: NormalRegion; z: number; endZ: number }) {
  const patternId = useId();
  const bounds = region === "tails" ? [-Math.abs(z), Math.abs(z)] :
    region === "between" ? [z, endZ] : [z];
  const extent = Math.max(4, ...bounds.map((bound) => Math.abs(bound) + 0.3));
  const axisY = 101;
  const x = (value: number) => 24 + (value + extent) / (2 * extent) * 312;
  const y = (value: number) => axisY - 82 * Math.exp(-value * value / 2);
  const trace = (from: number, to: number) => Array.from({ length: 97 }, (_, index) => {
    const point = from + (to - from) * index / 96;
    return x(point).toFixed(2) + " " + y(point).toFixed(2);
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
      <svg viewBox="0 0 360 132" role="img" aria-label={regions[region] + " pada kurva normal baku. Batas z: " + bounds.map(format).join(" dan ")}>
        <defs>
          <pattern id={patternId} width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
            <rect width="6" height="6" className={styles.shade} />
            <path d="M 0 0 V 6" className={styles.hatch} />
          </pattern>
        </defs>
        {intervals.map(([start, end]) => {
          const from = Math.max(-extent, start);
          const to = Math.min(extent, end);
          return (
            <path key={start} fill={"url(#" + patternId + ")"}
              d={"M " + x(from) + " " + axisY + " L " + trace(from, to) + " L " + x(to) + " " + axisY + " Z"} />
          );
        })}
        <path d={"M " + trace(-extent, extent)} className={styles.curve} />
        <path d={"M 14 " + axisY + " H 346"} className={styles.axis} />
        {uniqueBounds.map((bound) => (
          <line key={bound} x1={x(bound)} y1={y(bound)} x2={x(bound)} y2={axisY + 4} className={styles.bound} />
        ))}
        {markers.map(({ value, cutoff }) => (
          <g key={value}>
            <path d={"M " + x(value) + " " + axisY + " v 5"} className={styles.axis} />
            <text x={x(value)} y="123" textAnchor="middle">
              {cutoff && value !== 0 ? fixedTwo.format(value) : value}
            </text>
          </g>
        ))}
        <text x="355" y="123" textAnchor="end">z</text>
      </svg>
      <figcaption>Arsir menunjukkan {regions[region].toLowerCase()}. Garis putus-putus menandai z = {bounds.map(format).join(" dan ")}.</figcaption>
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
    return <>
      Kurangi luas tabel dari 0,5000 untuk mendapatkan satu ekor. Kalikan dua karena kedua ekor sama luas.
      <span className={styles.equation}>0,5000 − {a} = {fixedFour.format(tail)}</span>
      <span className={styles.equation}>2 × {fixedFour.format(tail)} = {fixedFour.format(2 * tail)}</span>
    </>;
  }
  if (region === "between") {
    if (z < 0 && endZ > 0) return <>
      Kedua batas mengapit 0. Jumlahkan luas dari tiap batas ke tengah.
      <span className={styles.equation}>{a} + {b} = {fixedFour.format(from + to)}</span>
    </>;
    const [larger, smaller] = z < 0 ? [a, b] : [b, a];
    return <>
      Interval tidak melintasi 0. Kurangi luas tabel yang lebih besar dengan yang lebih kecil.
      <span className={styles.equation}>{larger} − {smaller} = {fixedFour.format(Math.abs(from - to))}</span>
    </>;
  }
  const add = region === "left" ? z >= 0 : z < 0;
  return <>
    {add
      ? "Daerah yang ditanya mencakup satu sisi penuh kurva dan potongan di sisi lain."
      : "Ambil setengah luas kurva lalu keluarkan potongan dari 0 sampai batas."}
    <span className={styles.equation}>0,5000 {add ? "+" : "−"} {a} = {fixedFour.format(add ? 0.5 + from : 0.5 - from)}</span>
  </>;
}

export function UasNormalTool() {
  const headingId = useId();
  const [mode, setMode] = useState<"forward" | "inverse">("forward");
  const [region, setRegion] = useState<NormalRegion>("between");
  const [mean, setMean] = useState("0");
  const [deviation, setDeviation] = useState("1");
  const [first, setFirst] = useState("-1");
  const [last, setLast] = useState("1,5");
  const [percent, setPercent] = useState("5");
  const [lampPreset, setLampPreset] = useState(false);

  const inverse = mode === "inverse";
  const mu = readDecimal(mean);
  const sigma = readDecimal(deviation);
  const a = readDecimal(first);
  const b = readDecimal(last);
  const percentValue = readDecimal(percent);
  const inputArea = percentValue / 100;
  const validPercent = percentValue >= 0.0001 && percentValue <= 99.9999;
  const inverseZ = useMemo(() => inverse && validPercent ? inverseBoundary(region, inputArea) : 0,
    [inverse, validPercent, region, inputArea]);
  const lampCase = lampPreset && inverse && region === "left" && mu === 1200 &&
    sigma === 100 && percentValue === 5;
  let error = "";

  if (!Number.isFinite(mu) || !Number.isFinite(sigma) || sigma <= 0) {
    error = "Masukkan rataan berupa angka dan simpangan baku yang lebih besar dari 0.";
  } else if (inverse) {
    if (!validPercent) error = "Masukkan luas antara 0,0001% dan 99,9999%.";
  } else if (!Number.isFinite(a) || (region === "between" && !Number.isFinite(b))) {
    error = "Masukkan angka untuk setiap batas X.";
  } else if (region === "between" && a > b) {
    error = "Batas bawah tidak boleh lebih besar dari batas atas.";
  } else if (region === "tails" && a < mu) {
    error = "Untuk dua ekor, batas kanan harus sama dengan atau lebih besar dari rataan.";
  }

  let z = 0;
  let endZ = 0;
  if (!error) {
    z = inverse ? inverseZ : standardize(a, mu, sigma);
    endZ = region === "between" ? (inverse ? z : standardize(b, mu, sigma)) : z;
    if (inverse && region === "between") z = -z;
    if (Math.max(Math.abs(z), Math.abs(endZ)) > MAX_Z) {
      error = "Gunakan batas dalam jarak 8 simpangan baku dari rataan.";
    } else if (!inverse && region === "between" && a !== b && z === endZ) {
      error = "Kedua batas terlalu dekat untuk dibedakan setelah standardisasi.";
    }
  }
  const twoBoundaries = region === "between" || region === "tails";
  const leftZ = region === "tails" ? -Math.abs(z) : z;
  const cutoffs = !error && inverse ? inverseCutoffs(mu, sigma, leftZ, endZ) : null;
  if (!error && inverse && cutoffs === null) {
    error = "Ketelitian angka alat ini tidak cukup untuk menampilkan batas X dari rataan dan simpangan baku tersebut.";
  }
  const [displayMean, lowX, highX] = cutoffs ? formatCutoffs(mu, ...cutoffs) : ["", "", ""];

  const exactArea = error || inverse ? 0 : normalArea(region, z, endZ);
  const lookupArea = region === "tails" ? 0.5 - inputArea / 2 :
    region === "between" ? inputArea / 2 : Math.abs(0.5 - inputArea);
  const upperLimit = region === "between" ? endZ : Math.abs(z);
  const signedZ = twoBoundaries ? "−" + format(Math.abs(z)) + " dan " + format(upperLimit) : format(z);

  return (
    <section className={styles.tool} aria-labelledby={headingId}>
      <header>
        <h1 id={headingId}>Kurva normal dan Tabel Z</h1>
        <p>Berapa luas di antara dua batas? Ubah batas X untuk melihat daerahnya. Untuk mencari nilai kritis uji Z, mulai dari luas ekor yang kamu ketahui.</p>
      </header>
      <div className={styles.layout}>
        <div className={styles.controls}>
          <label>
            Yang dicari
            <select value={mode} aria-describedby="uas-normal-result" aria-invalid={Boolean(error)} onChange={(event) => setMode(event.target.value === "inverse" ? "inverse" : "forward")}>
              <option value="forward">Peluang dari batas X</option>
              <option value="inverse">Batas X dari peluang</option>
            </select>
          </label>
          <label>
            Daerah kurva
            <select value={region} aria-describedby="uas-normal-result" aria-invalid={Boolean(error)} onChange={(event) => setRegion(event.target.value as NormalRegion)}>
              {Object.entries(regions).map(([value, label]) => (
                <option value={value} key={value}>{inverse && value === "between" ? "Tengah simetris" : label}</option>
              ))}
            </select>
          </label>
          <div className={styles.pair}>
            <label>Rataan μ<input type="text" inputMode="decimal" value={mean} aria-describedby="uas-normal-result" aria-invalid={Boolean(error)} onChange={(event) => setMean(event.target.value)} /></label>
            <label>Simpangan baku σ<input type="text" inputMode="decimal" value={deviation} aria-describedby="uas-normal-result" aria-invalid={Boolean(error)} onChange={(event) => setDeviation(event.target.value)} /></label>
          </div>
          {inverse ? (
            <label>Luas seluruh daerah arsir (%)<input type="text" inputMode="decimal" value={percent} aria-describedby="uas-normal-result" aria-invalid={Boolean(error)} onChange={(event) => setPercent(event.target.value)} /></label>
          ) : (
            <div className={styles.pair}>
              <label>
                {region === "between" ? "Batas bawah X" : region === "tails" ? "Batas kanan X" : "Batas X"}
                <input type="text" inputMode="decimal" value={first} aria-describedby="uas-normal-result" aria-invalid={Boolean(error)} onChange={(event) => setFirst(event.target.value)} />
              </label>
              {region === "between" ? (
                <label>Batas atas X<input type="text" inputMode="decimal" value={last} aria-describedby="uas-normal-result" aria-invalid={Boolean(error)} onChange={(event) => setLast(event.target.value)} /></label>
              ) : null}
            </div>
          )}
          <button type="button" className="action" onClick={() => {
            setMode("inverse");
            setRegion("left");
            setMean("1200");
            setDeviation("100");
            setPercent("5");
            setLampPreset(true);
          }}>Coba latihan umur lampu</button>
        </div>
        <div className={styles.reading}>
          {lampCase ? (
            <p className={styles.scenario}>Umur lampu mengikuti distribusi normal dengan rataan 1.200 jam dan simpangan baku 100 jam. Pada umur berapa batas kelompok 5% lampu yang paling cepat padam?</p>
          ) : null}
          <p className={styles.result} role="status" id="uas-normal-result">
            {error || (inverse
              ? "Batas X ≈ " + lowX + (twoBoundaries ? " dan " + highX : "") + (lampCase ? " jam" : "")
              : "Luas arsir ≈ " + format(exactArea) + " (" + format(100 * exactArea) + "%)")}
          </p>
          {lampCase ? (
            <p className={styles.scenario}>Menurut model, sekitar 5 dari 100 lampu padam sebelum mencapai umur tersebut.</p>
          ) : null}
          {!error ? (
            <>
              <NormalCurve region={region} z={z} endZ={endZ} />
              <h2>Langkah membaca Tabel Z</h2>
              {inverse ? (
                <ol>
                  <li>Ubah persen yang diarsir menjadi proporsi, {format(percentValue)}% = {format(inputArea)}.</li>
                  <li>
                    {region === "between" ? "Bagi luas tengah merata ke kiri dan kanan dari 0. " + format(inputArea) + " ÷ 2" :
                      region === "tails" ? "Bagi luas ke dua ekor yang sama besar, lalu kurangi satu ekor dari setengah kurva. 0,5 − (" + format(inputArea) + " ÷ 2)" :
                      "Ambil selisih luas yang diketahui dengan setengah kurva. |0,5 − " + format(inputArea) + "|"}
                    {" = "}{format(lookupArea)}. Itulah luas antara 0 dan |z| yang dicari di tabel.
                  </li>
                  <li>
                    Jika tabel yang kamu pegang memuat luas yang mendekati {format(lookupArea)}, baca |z| dari baris dan kolomnya. <TableLookup z={z} />
                    {" "}{twoBoundaries
                      ? "Pakai batas negatif di kiri dan batas positif di kanan karena kurva simetris."
                      : "Batas " + (z < 0 ? "ada di kiri 0, jadi z negatif." : z > 0 ? "ada di kanan 0, jadi z positif." : "berada tepat di tengah, sehingga z = 0.")}
                    {" "}Nilai z dari perhitungan numerik ≈ {signedZ}.
                  </li>
                  <li>
                    Kembalikan ke satuan X dengan X = μ + z × σ. Kalikan z dengan σ untuk mendapatkan jarak bertanda dari rataan, lalu tambahkan μ.
                    <span className={styles.equation}>X ≈ {displayMean} + ({format(leftZ)} × {format(sigma)}) ≈ {lowX}</span>
                    {twoBoundaries ? <span className={styles.equation}>X ≈ {displayMean} + ({format(upperLimit)} × {format(sigma)}) ≈ {highX}</span> : null}
                  </li>
                </ol>
              ) : (
                <ol>
                  <li>
                    Kurangi batas X dengan rataan, lalu bagi dengan simpangan baku. Hasilnya menyatakan jarak bertanda dari rataan dalam satuan simpangan baku.
                    <span className={styles.equation}>z = ({format(a)} − {format(mu)}) ÷ {format(sigma)} ≈ {format(z)}</span>
                    {region === "between" ? <span className={styles.equation}>z = ({format(b)} − {format(mu)}) ÷ {format(sigma)} ≈ {format(endZ)}</span> : null}
                  </li>
                  <li>
                    <TableLookup z={z} />
                    {region === "between" && endZ !== z ? <><br /><TableLookup z={endZ} /></> : null}
                    {" "}Untuk z negatif, gunakan |z| karena luas cerminnya sama.
                  </li>
                  <li><TableArithmetic region={region} z={z} endZ={endZ} /></li>
                </ol>
              )}
              <p className={styles.note}>Model Tabel Z membulatkan |z| ke dua desimal dan luas ke empat desimal. Cek baris dan kolom yang tersedia di lembar dosen. Untuk daerah yang sangat kecil, luas hasil pembulatan tabel bisa menjadi 0.</p>
            </>
          ) : null}
        </div>
      </div>
    </section>
  );
}

