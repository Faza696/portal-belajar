"use client";

import { useEffect, useId, useMemo, useState } from "react";
import {
  BookOpenCheck, CheckCircle2, ChevronDown, ChevronUp,
  Filter, Flame, Lightbulb, RotateCcw, Sparkles, XCircle,
} from "lucide-react";
import ReactMarkdown, { type Components } from "react-markdown";
import remarkMath from "remark-math";
import remarkGfm from "remark-gfm";
import rehypeKatex from "rehype-katex";
import { examScopeLabels, type ExamScope } from "@/config/curriculum";
import type { Soal } from "../../../scripts/soal-schema";
import { isCorrectAnswer } from "@/lib/grade-answer";
import styles from "./latihan.module.css";
import { awardLearning } from "@/lib/learning-client";
import { normalizeMathText } from "./math-text";

export type SoalBab = Omit<Soal, "ujian"> & { bab?: string; judulBab?: string; ujian?: ExamScope };
type Status = "benar" | "salah";
type Progres = Record<string, Status>;
export type DaftarSoalProps = {
  soal: readonly SoalBab[];
  site: string;
  licenseId?: string;
  defaultFokus?: string;
};

const PILIHAN = "ABCDE";
const LEVEL = { 1: "Mudah", 2: "Sedang", 3: "Setara Ujian" } as const;
const LEVEL_CLASS = { 1: "levelEasy", 2: "levelMedium", 3: "levelExam" } as const;
const TIPES = { pg: "Pilihan ganda", isian: "Isian", uraian: "Uraian", "benar-salah": "Benar/salah" };

const markdownComponents: Components = {
  table: ({ node: _node, ...props }) => (
    <div className={styles.tableScroll} tabIndex={0} role="region" aria-label="Tabel soal">
      <table {...props} />
    </div>
  ),
};

function Markdown({ children }: { children: string }) {
  return (
    <div className={styles.markdown}>
      <ReactMarkdown
        components={markdownComponents}
        remarkPlugins={[remarkGfm, remarkMath]}
        rehypePlugins={[rehypeKatex]}
      >
        {normalizeMathText(children)}
      </ReactMarkdown>
    </div>
  );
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
  soal: SoalBab; nomor: number; status?: Status; simpan: (status: Status, answer?: string) => void;
}) {
  const id = useId();
  const [isi, setIsi] = useState("");
  const [petunjuk, setPetunjuk] = useState(false);
  const [siap, setSiap] = useState(false);
  const [langkah, setLangkah] = useState(0);
  const opsi = soal.tipe === "benar-salah" ? ["Benar", "Salah"] : soal.pilihan ?? [];
  const pembahasan = soal.pembahasan.trim().split(/\n\s*\n(?=\*\*(?:Langkah|Cek|Jawaban|Kesimpulan)\b)/i);
  const isPastUas = /\buas\b/i.test(soal.sumber);
  const cardStatusClass = status === "benar" ? styles.cardBenar : status === "salah" ? styles.cardSalah : "";

  return <article className={`${styles.card} ${cardStatusClass}`} aria-labelledby={id}>
    <div className={styles.cardHeader}>
      <div className={styles.numberRow}>
        <span className={`${styles.numberBadge} ${status === "benar" ? styles.badgeBenar : status === "salah" ? styles.badgeSalah : ""}`}>
          {status === "benar" && <CheckCircle2 size={14} aria-hidden />}
          {status === "salah" && <XCircle size={14} aria-hidden />}
          <span>No. {nomor}</span>
        </span>
        <h3 id={id} className={styles.cardTitle}>Soal {nomor}</h3>
      </div>
      <div className={styles.badges}>
        {soal.ujian && soal.ujian !== "uas" && <span className={soal.ujian + "-pill"}>{examScopeLabels[soal.ujian]}</span>}
        {soal.ujian === "uas" && <span className="uas-pill"><Flame size={12} aria-hidden /> Fokus UAS</span>}
        {isPastUas && <span className="uas-pill">Arsip UAS</span>}
        <span className={`${styles.pill} ${styles[LEVEL_CLASS[soal.tingkat]]}`}>{LEVEL[soal.tingkat]}</span>
        <span className={styles.pill}>{TIPES[soal.tipe]}</span>
      </div>
    </div>

    <p className={styles.metaSource}>{soal.judulBab ? `${soal.judulBab} · ` : ""}Sumber: {soal.sumber}</p>

    <div className={styles.questionPrompt}>
      <Markdown>{soal.soal}</Markdown>
    </div>

    <form onSubmit={(event) => {
      event.preventDefault();
      if (soal.tipe === "uraian" || !isi.trim()) return;
      if (isCorrectAnswer(soal, isi)) simpan("benar", isi.trim());
      else simpan("salah");
    }}>
      {(soal.tipe === "pg" || soal.tipe === "benar-salah") && <fieldset className={styles.options}>
        <legend>Pilih jawaban yang tepat</legend>
        <div className={soal.tipe === "benar-salah" ? styles.optionGridTwo : styles.optionStack}>
          {opsi.map((opsiTeks, index) => {
            const nilai = soal.tipe === "pg" ? PILIHAN[index] : opsiTeks;
            const selected = isi === nilai;
            const optionStateClass = selected
              ? status === "benar"
                ? styles.optionCorrect
                : status === "salah"
                  ? styles.optionWrong
                  : styles.optionSelected
              : "";
            return <label className={`${styles.option} ${optionStateClass}`} key={nilai}>
              <input
                className={styles.optionRadio}
                type="radio"
                name={id}
                value={nilai}
                checked={selected}
                onChange={() => setIsi(nilai)}
                required
              />
              <span className={styles.optionKey} aria-hidden>
                {soal.tipe === "pg" ? nilai : (opsiTeks === "Benar" ? "B" : "S")}
              </span>
              <div className={styles.optionContent}>
                <Markdown>{opsiTeks}</Markdown>
              </div>
            </label>;
          })}
        </div>
      </fieldset>}

      {soal.tipe === "isian" && <label className={styles.answer}>
        <span>Jawaban kamu</span>
        <input
          type="text"
          value={isi}
          placeholder="Ketik angka atau jawaban di sini..."
          onChange={(event) => setIsi(event.target.value)}
          required
        />
      </label>}

      {soal.tipe === "uraian" && <label className={styles.answer}>
        <span>Ruang jawab (opsional, untuk latihan coretan)</span>
        <textarea rows={3} value={isi} placeholder="Tulis coretan langkahmu di sini..." onChange={(event) => setIsi(event.target.value)} />
      </label>}

      <div className={styles.actions}>
        {soal.tipe === "uraian"
          ? <button type="button" className={styles.primaryBtn} onClick={() => { setSiap(true); setLangkah(pembahasan.length); }}>
              <CheckCircle2 size={16} aria-hidden /> Saya sudah mengerjakan
            </button>
          : <button type="submit" className={styles.primaryBtn} disabled={!isi.trim()}>
              <Sparkles size={16} aria-hidden /> Periksa jawaban
            </button>}
        {soal.petunjuk && (
          <button type="button" className={styles.hintBtn} aria-expanded={petunjuk} aria-controls={id + "-petunjuk"} onClick={() => setPetunjuk(!petunjuk)}>
            <Lightbulb size={15} aria-hidden /> {petunjuk ? "Tutup petunjuk" : "Petunjuk"}
          </button>
        )}
        <button type="button" className={styles.solutionBtn} aria-expanded={langkah > 0} aria-controls={id + "-pembahasan"} onClick={() => setLangkah(langkah > 0 ? 0 : 1)}>
          <BookOpenCheck size={15} aria-hidden />
          <span>{langkah > 0 ? "Tutup pembahasan" : "Lihat pembahasan"}</span>
          {langkah > 0 ? <ChevronUp size={15} aria-hidden /> : <ChevronDown size={15} aria-hidden />}
        </button>
      </div>

      {status && (
        <div role="status" className={styles[status]}>
          {status === "benar" ? <CheckCircle2 size={19} aria-hidden /> : <XCircle size={19} aria-hidden />}
          <div>
            <strong>{status === "benar" ? "Jawaban benar!" : "Belum tepat."}</strong>
            <span>{status === "benar" ? " Mantap, langkah dan hasilmu sudah sesuai." : " Kamu bisa mencoba lagi atau buka petunjuk/pembahasan."}</span>
          </div>
        </div>
      )}
    </form>

    <div id={id + "-petunjuk"} className={styles.petunjukBox} hidden={!petunjuk}>
      {petunjuk && soal.petunjuk && (
        <>
          <span className={styles.petunjukPill}><Lightbulb size={13} aria-hidden /> Petunjuk</span>
          <Markdown>{soal.petunjuk}</Markdown>
        </>
      )}
    </div>

    <div id={id + "-pembahasan"} className={styles.pembahasanBox} hidden={langkah === 0}>
      {langkah > 0 && (
        <>
          <div className={styles.pembahasanHead}>
            <span className={styles.pembahasanPill}><BookOpenCheck size={13} aria-hidden /> Pembahasan langkah demi langkah</span>
            {pembahasan.length > 1 && (
              <span className={styles.stepCounter}>{Math.min(langkah, pembahasan.length)} / {pembahasan.length} bagian</span>
            )}
          </div>
          <div className={styles.pembahasanSteps}>
            {pembahasan.slice(0, langkah).map((bagian, index) => (
              <div key={index} className={styles.pembahasanStep}>
                <Markdown>{bagian}</Markdown>
              </div>
            ))}
          </div>
        </>
      )}
      {langkah > 0 && langkah < pembahasan.length && <div className={styles.actions}>
        <button type="button" className={styles.primaryBtn} onClick={() => setLangkah(langkah + 1)}>
          <ChevronDown size={15} aria-hidden /> Tampilkan langkah berikutnya
        </button>
        {langkah + 1 < pembahasan.length && (
          <button type="button" className={styles.solutionBtn} onClick={() => setLangkah(pembahasan.length)}>
            Tampilkan semua
          </button>
        )}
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
  const [fokus, setFokus] = useState(Object.hasOwn(examScopeLabels, defaultFokus) ? defaultFokus : "");
  const [bab, setBab] = useState("");
  const [tingkat, setTingkat] = useState("");
  const [sumber, setSumber] = useState("");
  const [status, setStatus] = useState("");
  const [ulangan, setUlangan] = useState<string[] | null>(null);
  const [sesi, setSesi] = useState(0);

  useEffect(() => {
    setFokus(Object.hasOwn(examScopeLabels, defaultFokus) ? defaultFokus : "");
  }, [defaultFokus]);

  const questionIndexMap = useMemo(
    () => new Map(soal.map((item, idx) => [item.id, idx + 1])),
    [soal],
  );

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

  function simpan(id: string, nilai: Status, answer?: string) {
    if (nilai === "benar" && answer !== undefined) {
      awardLearning(site, { source: "correct", target: id, answer });
    }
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
  const pct = soal.length > 0 ? Math.round((benar / soal.length) * 100) : 0;

  return <div className={styles.bank}>
    {filter && <section className={styles.filterPanel} aria-label="Filter soal">
      <div className={styles.filterTop}>
        <span className={styles.filterTitle}><Filter size={15} aria-hidden /> Saring soal latihan</span>
        <button
          type="button"
          className={styles.retryBtn}
          disabled={!ulangan && salah.length === 0}
          onClick={() => {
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
          }}
        >
          <RotateCcw size={14} aria-hidden />
          <span>{ulangan ? "Akhiri pengerjaan ulang" : `Kerjakan ulang yang salah${salah.length ? ` (${salah.length})` : ""}`}</span>
        </button>
      </div>
      <div className={styles.filters}>
        <label>Fokus ujian
          <select value={fokus} onChange={(event) => setFokus(event.target.value)}>
            <option value="">Semua fokus</option>
            {Object.entries(examScopeLabels).map(([value, label]) => <option key={value} value={value}>{label}</option>)}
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
      </div>
    </section>}

    <div className={styles.progressBarCard} role="status">
      <div className={styles.progressBarRow}>
        <span className={styles.progressSummary}>
          <strong>{benar}</strong> dari <strong>{soal.length}</strong> soal benar ({pct}%)
        </span>
        <span className={styles.progressShown}>Menampilkan {aktif.length} soal</span>
      </div>
      <div className={styles.progressTrack} aria-hidden>
        <div className={styles.progressFill} style={{ width: `${pct}%` }} />
      </div>
    </div>

    {aktif.map((item) => <KartuSoal key={item.id + "-" + sesi} soal={item} nomor={questionIndexMap.get(item.id) ?? 1} status={progres[item.id]} simpan={(nilai, answer) => simpan(item.id, nilai, answer)} />)}
    {!aktif.length && <p className={styles.emptyNote}>{soal.length ? "Tidak ada soal dengan filter ini." : "Belum ada soal yang tersedia."}</p>}
  </div>;
}

export function BankSoal(props: DaftarSoalProps) {
  return <KumpulanSoal {...props} filter />;
}

export function Latihan({ bab, subbab, jumlah, soal, ...akses }: DaftarSoalProps & { bab: string; subbab: string; jumlah?: number }) {
  const dipilih = soal.filter((item) => item.bab === bab && item.subbab === subbab);
  return <KumpulanSoal {...akses} soal={dipilih.slice(0, jumlah ?? dipilih.length)} filter={false} />;
}
