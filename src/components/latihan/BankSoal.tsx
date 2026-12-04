"use client";

import { useEffect, useId, useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkMath from "remark-math";
import remarkGfm from "remark-gfm";
import rehypeKatex from "rehype-katex";
import type { ExamScope } from "@/config/curriculum";
import type { Soal } from "../../../scripts/soal-schema";
import { normalizeAnswer, parseAnswerNumber } from "@/lib/answer-number";
import styles from "./latihan.module.css";

export type SoalBab = Soal & { bab?: string; judulBab?: string; ujian?: ExamScope };
type Status = "benar" | "salah";
type Progres = Record<string, Status>;
export type DaftarSoalProps = {
  soal: readonly SoalBab[];
  site: string;
  licenseId?: string;
  defaultFokus?: string;
};

const PILIHAN = "ABCDE";
const LEVEL = { 1: "Mudah", 2: "Sedang", 3: "Setara Ujian" };
const TIPES = { pg: "Pilihan ganda", isian: "Isian", uraian: "Uraian", "benar-salah": "Benar/salah" };

function Markdown({ children }: { children: string }) {
  return <div className={styles.markdown}><ReactMarkdown remarkPlugins={[remarkGfm, remarkMath]} rehypePlugins={[rehypeKatex]}>{children}</ReactMarkdown></div>;
}

function periksa(soal: SoalBab, masukan: string) {
  if (soal.tipe === "isian") {
    const target = parseAnswerNumber(soal.jawaban);
    const isi = parseAnswerNumber(masukan);
    if (target !== null && isi !== null) return Math.abs(isi - target) <= (soal.toleransi ?? 0) + Number.EPSILON * Math.max(Math.abs(target), Math.abs(isi));
  }
  return normalizeAnswer(masukan) === normalizeAnswer(soal.jawaban);
}

function bacaPenyimpanan(key: string): Record<string, unknown> {
  try {
    const tersimpan: unknown = JSON.parse(localStorage.getItem(key) ?? "{}");
    if (tersimpan && typeof tersimpan === "object" && !Array.isArray(tersimpan)) return tersimpan as Record<string, unknown>;
  } catch {
    // Progres tetap tersedia selama halaman ini dibuka.
  }
  return {};
}

function bacaStatus(key: string): Progres {
  const nilai = bacaPenyimpanan(key).soal;
  if (!nilai || typeof nilai !== "object" || Array.isArray(nilai)) return {};
  return Object.fromEntries(Object.entries(nilai).filter((item): item is [string, Status] => item[1] === "benar" || item[1] === "salah"));
}

function KartuSoal({ soal, nomor, status, simpan }: {
  soal: SoalBab; nomor: number; status?: Status; simpan: (status: Status) => void;
}) {
  const id = useId();
  const [isi, setIsi] = useState("");
  const [petunjuk, setPetunjuk] = useState(false);
  const [siap, setSiap] = useState(false);
  const [langkah, setLangkah] = useState(0);
  const opsi = soal.tipe === "benar-salah" ? ["Benar", "Salah"] : soal.pilihan ?? [];
  const pembahasan = soal.pembahasan.trim().split(/\n\s*\n(?=\*\*(?:Langkah|Cek|Jawaban|Kesimpulan)\b)/i);
  const isPastUas = /\buas\b/i.test(soal.sumber);

  return <article className={styles.card} aria-labelledby={id}>
    <div className={styles.cardHeader}>
      <h3 id={id}>Soal {nomor}</h3>
      <div className={styles.badges}>
        {soal.ujian === "uas" && <span className="uas-pill">Fokus UAS</span>}
        {isPastUas && <span className="uas-pill">Arsip UAS</span>}
        <span className={styles.pill}>{LEVEL[soal.tingkat]}</span>
        <span className={styles.pill}>{TIPES[soal.tipe]}</span>
      </div>
    </div>
    <p className={styles.metaSource}>{soal.judulBab ? `${soal.judulBab} · ` : ""}Sumber: {soal.sumber}</p>
    <Markdown>{soal.soal}</Markdown>
    <form onSubmit={(event) => {
      event.preventDefault();
      if (isi.trim()) simpan(periksa(soal, isi) ? "benar" : "salah");
    }}>
      {(soal.tipe === "pg" || soal.tipe === "benar-salah") && <fieldset className={styles.options}>
        <legend>Pilih jawaban</legend>
        {opsi.map((opsiTeks, index) => {
          const nilai = soal.tipe === "pg" ? PILIHAN[index] : opsiTeks;
          return <label className={styles.option} key={nilai}>
            <input type="radio" name={id} value={nilai} checked={isi === nilai} onChange={() => setIsi(nilai)} required />
            {soal.tipe === "pg" && <strong>{nilai}.</strong>}
            <Markdown>{opsiTeks}</Markdown>
          </label>;
        })}
      </fieldset>}
      {soal.tipe === "isian" && <label className={styles.answer}>Jawaban
        <input type="text" value={isi} onChange={(event) => setIsi(event.target.value)} required />
      </label>}
      {soal.tipe === "uraian" && <label className={styles.answer}>Ruang jawab (opsional, untuk latihan coretan)
        <textarea rows={3} value={isi} onChange={(event) => setIsi(event.target.value)} />
      </label>}
      <div className={styles.actions}>
        {soal.tipe === "uraian"
          ? <button type="button" className={styles.primaryBtn} onClick={() => { setSiap(true); setLangkah(pembahasan.length); }}>Saya sudah mengerjakan</button>
          : <button type="submit" className={styles.primaryBtn} disabled={!isi.trim()}>Periksa</button>}
        {soal.petunjuk && <button type="button" aria-expanded={petunjuk} aria-controls={id + "-petunjuk"} onClick={() => setPetunjuk(!petunjuk)}>Petunjuk</button>}
        <button type="button" aria-expanded={langkah > 0} aria-controls={id + "-pembahasan"} onClick={() => setLangkah(langkah > 0 ? 0 : 1)}>{langkah > 0 ? "Tutup pembahasan" : "Lihat pembahasan"}</button>
      </div>
      {status && (
        <p role="status" className={styles[status]}>
          {status === "benar" ? "Jawaban benar." : "Jawaban salah. Kamu bisa mencoba lagi."}
        </p>
      )}
    </form>
    <div id={id + "-petunjuk"} className={styles.petunjukBox} hidden={!petunjuk}>{petunjuk && soal.petunjuk && <Markdown>{soal.petunjuk}</Markdown>}</div>
    <div id={id + "-pembahasan"} className={styles.pembahasanBox} hidden={langkah === 0}>
      {langkah > 0 && pembahasan.slice(0, langkah).map((bagian, index) => <Markdown key={index}>{bagian}</Markdown>)}
      {langkah > 0 && langkah < pembahasan.length && <div className={styles.actions}>
        <button type="button" className={styles.primaryBtn} onClick={() => setLangkah(langkah + 1)}>Tampilkan langkah berikutnya</button>
        {langkah + 1 < pembahasan.length && <button type="button" onClick={() => setLangkah(pembahasan.length)}>Tampilkan semua</button>}
      </div>}
    </div>
    {siap && <div className={styles.actions} aria-label="Nilai sendiri">
      <button type="button" aria-pressed={status === "benar"} onClick={() => simpan("benar")}>Tandai benar</button>
      <button type="button" aria-pressed={status === "salah"} onClick={() => simpan("salah")}>Tandai salah</button>
    </div>}
  </article>;
}

function KumpulanSoal({ soal, site, licenseId = "gratis", filter, defaultFokus = "" }: DaftarSoalProps & { filter: boolean }) {
  const key = "progres:" + site + ":" + licenseId;
  const [progres, setProgres] = useState<Progres>({});
  const [fokus, setFokus] = useState(defaultFokus === "uas" || defaultFokus === "pra-uts" ? defaultFokus : "");
  const [bab, setBab] = useState("");
  const [tingkat, setTingkat] = useState("");
  const [sumber, setSumber] = useState("");
  const [status, setStatus] = useState("");
  const [ulangan, setUlangan] = useState<string[] | null>(null);
  const [sesi, setSesi] = useState(0);

  useEffect(() => {
    const muat = () => setProgres(bacaStatus(key));
    muat();
    window.addEventListener("storage", muat);
    window.addEventListener("progres:ubah", muat);
    return () => {
      window.removeEventListener("storage", muat);
      window.removeEventListener("progres:ubah", muat);
    };
  }, [key]);

  function simpan(id: string, nilai: Status) {
    try {
      const gabungan = { ...bacaStatus(key), ...progres, [id]: nilai };
      localStorage.setItem(key, JSON.stringify({ ...bacaPenyimpanan(key), soal: gabungan }));
      window.dispatchEvent(new Event("progres:ubah"));
    } catch {
      setProgres((sebelumnya) => ({ ...sebelumnya, [id]: nilai }));
    }
  }

  const daftarBab = new Map(soal.flatMap((item) => item.bab ? [[item.bab, item.judulBab ?? item.bab] as const] : []));
  const daftarSumber = [...new Set(soal.map((item) => item.sumber))];
  const aktif = soal.filter((item) => (
    (!ulangan || ulangan.includes(item.id)) &&
    (!fokus || item.ujian === fokus) &&
    (!bab || item.bab === bab) &&
    (!tingkat || String(item.tingkat) === tingkat) &&
    (!sumber || item.sumber === sumber) &&
    (!status || (progres[item.id] ?? "belum") === status)
  ));
  const salah = soal.filter((item) => progres[item.id] === "salah").map((item) => item.id);
  const benar = soal.filter((item) => progres[item.id] === "benar").length;

  return <div className={styles.bank}>
    {filter && <div className={styles.filters}>
      <label>Fokus ujian
        <select value={fokus} onChange={(event) => setFokus(event.target.value)}>
          <option value="">Semua fokus</option>
          <option value="uas">Fokus UAS</option>
          <option value="pra-uts">Materi Pra-UTS</option>
        </select>
      </label>
      <label>Bab
        <select value={bab} onChange={(event) => setBab(event.target.value)}>
          <option value="">Semua bab</option>
          {[...daftarBab].map(([value, label]) => <option key={value} value={value}>{label}</option>)}
        </select>
      </label>
      <label>Tingkat
        <select value={tingkat} onChange={(event) => setTingkat(event.target.value)}>
          <option value="">Semua tingkat</option>
          {Object.entries(LEVEL).map(([value, label]) => <option key={value} value={value}>{label}</option>)}
        </select>
      </label>
      <label>Sumber
        <select value={sumber} onChange={(event) => setSumber(event.target.value)}>
          <option value="">Semua sumber</option>
          {daftarSumber.map((opsi) => <option key={opsi}>{opsi}</option>)}
        </select>
      </label>
      <label>Status
        <select value={status} onChange={(event) => setStatus(event.target.value)}>
          <option value="">Semua status</option>
          <option value="belum">Belum dikerjakan</option>
          <option value="salah">Salah</option>
          <option value="benar">Benar</option>
        </select>
      </label>
    </div>}
    {filter && <div className={styles.actions}>
      <button type="button" disabled={!ulangan && salah.length === 0} onClick={() => {
        if (ulangan) {
          setUlangan(null);
          return;
        }
        setFokus("");
        setBab("");
        setTingkat("");
        setSumber("");
        setStatus("");
        setUlangan(salah);
        setSesi(sesi + 1);
      }}>{ulangan ? "Akhiri pengerjaan ulang" : "Kerjakan ulang yang salah"}</button>
    </div>}
    <p role="status" className={styles.progressSummary}>{benar} dari {soal.length} soal benar · Menampilkan {aktif.length} soal</p>
    {aktif.map((item) => <KartuSoal key={item.id + "-" + sesi} soal={item} nomor={soal.indexOf(item) + 1} status={progres[item.id]} simpan={(nilai) => simpan(item.id, nilai)} />)}
    {!aktif.length && <p>{soal.length ? "Tidak ada soal dengan filter ini." : "Belum ada soal yang tersedia."}</p>}
  </div>;
}

export function BankSoal(props: DaftarSoalProps) {
  return <KumpulanSoal {...props} filter />;
}

export function Latihan({ bab, subbab, jumlah, soal, ...akses }: DaftarSoalProps & { bab: string; subbab: string; jumlah?: number }) {
  const dipilih = soal.filter((item) => item.bab === bab && item.subbab === subbab);
  return <KumpulanSoal {...akses} soal={dipilih.slice(0, jumlah ?? dipilih.length)} filter={false} />;
}
