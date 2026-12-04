import Image from "next/image";
import { Children, isValidElement, type ComponentType, type ReactNode } from "react";
import {
  AlertTriangle, ArrowRight, BookMarked, CheckCircle2, Compass, Flame,
  GitBranch, Info, Lightbulb, ListTree, Sigma, Sparkles, Target, XCircle,
} from "lucide-react";
import { CekPaham, Contoh, Langkah, SalinRumus } from "./Interaksi";
import styles from "./materi.module.css";

type Konten = { children: ReactNode };
type Berjudul = Konten & { judul?: string };
type IconType = ComponentType<{ size?: number; "aria-hidden"?: boolean }>;

function Kotak({ children, label, judul, Icon, className = "", open = false }: Berjudul & {
  label: string;
  Icon?: IconType;
  className?: string;
  open?: boolean;
}) {
  return (
    <section className={`${styles.box} ${open ? styles.boxOpen : ''} ${className}`} aria-label={judul || label}>
      <div className={styles.boxHeader}>
        <span className={styles.pillHeader}>
          {Icon && <Icon size={15} aria-hidden />}
          <span>{label}</span>
        </span>
        {judul && <p className={styles.boxTitle}>{judul}</p>}
      </div>
      <div className={styles.boxBody}>{children}</div>
    </section>
  );
}

export const TujuanBelajar = ({ children }: Konten) => (
  <section className={`${styles.box} ${styles.goals} ${styles.boxOpen}`} aria-label="Tujuan belajar">
    <div className={styles.boxHeader}>
      <span className={styles.pillHeader}>
        <Target size={15} aria-hidden />
        <span>Target capaian subbab</span>
      </span>
    </div>
    <div className={styles.boxBody}>{children}</div>
  </section>
);

export const Definisi = (props: Berjudul) => (
  <Kotak {...props} label="Definisi" Icon={BookMarked} className={styles.definition} />
);

export const Teorema = (props: Berjudul) => (
  <Kotak {...props} label="Teorema / Sifat" Icon={Sparkles} className={styles.theorem} />
);

export const Rumus = ({ latex, judul, children }: Berjudul & { latex: string }) => (
  <section className={`${styles.box} ${styles.formula}`} aria-label={judul || "Rumus"}>
    <div className={styles.formulaTopBand}>
      <div className={styles.formulaHeader}>
        <div className={styles.boxHeader}>
          <span className={styles.pillHeader}>
            <Sigma size={15} aria-hidden />
            <span>Rumus Utama</span>
          </span>
          {judul && <p className={styles.boxTitle}>{judul}</p>}
        </div>
        <SalinRumus latex={latex} compact />
      </div>
    </div>
    <div className={styles.formulaBody}>{children}</div>
  </section>
);

export const Bukti = ({ judul = "Bukti atau penurunan", children }: Berjudul) => (
  <details className={`${styles.box} ${styles.proofBox}`}>
    <summary>
      <span className={styles.pillHeader}>
        <BookMarked size={14} aria-hidden />
        <span>Bukti / Penurunan</span>
      </span>
      <span className={styles.proofTitle}>{judul}</span>
    </summary>
    <div className={styles.proofBody}>{children}</div>
  </details>
);

export const BahasaGampang = (props: Berjudul) => (
  <Kotak {...props} label="Bahasa Gampang" Icon={Lightbulb} className={styles.plain} open />
);

export const KapanDipakai = (props: Berjudul) => (
  <Kotak {...props} label="Kapan Dipakai?" Icon={Compass} className={styles.whenUsed} open />
);

export const KamusSimbol = (props: Berjudul) => (
  <Kotak {...props} label="Kamus Simbol" Icon={ListTree} className={styles.symbolDict} open />
);

export const FokusUAS = (props: Berjudul) => (
  <Kotak {...props} label="Fokus UAS" Icon={Flame} className={styles.uasBox} />
);

export const Catatan = (props: Berjudul) => (
  <Kotak {...props} label="Catatan" Icon={Info} className={styles.note} open />
);

export const Tips = (props: Berjudul) => (
  <Kotak {...props} label="Tips Cepat" Icon={CheckCircle2} className={styles.tip} open />
);

export const Peringatan = (props: Berjudul) => (
  <Kotak {...props} label="Peringatan" Icon={AlertTriangle} className={styles.warning} open />
);

export type AlurItem = {
  label: string;
  judul: string;
  ringkas: string;
  warna?: "teal" | "sky" | "emerald" | "amber";
};

export function AlurVisual({ judul = "Alur konsep cepat", langkah }: {
  judul?: string;
  langkah: readonly AlurItem[];
}) {
  return (
    <section className={`${styles.box} ${styles.flowCard}`} aria-label={judul}>
      <div className={styles.boxHeader}>
        <span className={styles.pillHeader}>
          <GitBranch size={15} aria-hidden />
          <span>Peta Visual</span>
        </span>
        <p className={styles.boxTitle}>{judul}</p>
      </div>
      <ol className={styles.flowGrid}>
        {langkah.map((item, idx) => (
          <li key={`${item.label}-${idx}`} className={styles.flowStepWrap}>
            <div className={styles.flowNode} data-tone={item.warna ?? "teal"}>
              <span className={styles.flowBadge}>{item.label}</span>
              <strong className={styles.flowNodeTitle}>{item.judul}</strong>
              <span className={styles.flowNodeDesc}>{item.ringkas}</span>
            </div>
            {idx < langkah.length - 1 && (
              <span className={styles.flowArrow} aria-hidden>
                <ArrowRight size={16} />
              </span>
            )}
          </li>
        ))}
      </ol>
    </section>
  );
}

export const Salah = ({ children }: Konten) => (
  <Kotak label="Keliru / Jebakan" Icon={XCircle} className={styles.incorrect}>{children}</Kotak>
);
Salah.displayName = "Salah";

export const Benar = ({ children }: Konten) => (
  <Kotak label="Yang Tepat" Icon={CheckCircle2} className={styles.correctCard}>{children}</Kotak>
);
Benar.displayName = "Benar";

function isNamedComponent(node: ReactNode, target: unknown, name: string): boolean {
  if (!isValidElement(node)) return false;
  if (node.type === target) return true;
  if (typeof node.type === "function") {
    const fn = node.type as { displayName?: string; name?: string };
    return fn.displayName === name || fn.name === name;
  }
  return false;
}

export const KesalahanUmum = ({ children }: Konten) => {
  const items = Children.toArray(children);
  const rows: Array<
    | { kind: "pair"; num: number; salah: ReactNode; benar: ReactNode }
    | { kind: "single"; node: ReactNode }
  > = [];

  let pairNum = 0;
  for (let i = 0; i < items.length; i++) {
    const current = items[i];
    const next = items[i + 1];
    if (isNamedComponent(current, Salah, "Salah") && isNamedComponent(next, Benar, "Benar")) {
      pairNum += 1;
      rows.push({ kind: "pair", num: pairNum, salah: current, benar: next });
      i += 1;
    } else {
      rows.push({ kind: "single", node: current });
    }
  }

  return (
    <section className={`${styles.box} ${styles.mistakesWrap}`} aria-label="Kesalahan umum">
      <div className={styles.boxHeader}>
        <span className={styles.pillHeader}>
          <AlertTriangle size={15} aria-hidden />
          <span>Jebakan &amp; Kesalahan Umum</span>
        </span>
        <p className={styles.boxTitle}>Kenali pola yang keliru, lalu ikuti langkah yang tepat</p>
      </div>
      <div className={styles.mistakeList}>
        {rows.map((row, index) =>
          row.kind === "pair" ? (
            <div key={`pair-${row.num}`} className={styles.mistakeRow}>
              <div className={styles.mistakeRowHead}>
                <span className={styles.mistakeIndex}>Jebakan #{row.num}</span>
              </div>
              <div className={styles.mistakeColumns}>
                {row.salah}
                {row.benar}
              </div>
            </div>
          ) : (
            <div key={`single-${index}`} className={styles.mistakeSingle}>
              {row.node}
            </div>
          ),
        )}
      </div>
    </section>
  );
};

export const Ringkasan = ({ children }: Konten) => (
  <section className={`${styles.box} ${styles.summaryBox}`} aria-label="Ringkasan">
    <div className={styles.boxHeader}>
      <span className={styles.pillHeader}>
        <Sparkles size={15} aria-hidden />
        <span>Inti Materi Subbab Ini</span>
      </span>
    </div>
    <div className={styles.boxBody}>{children}</div>
  </section>
);

export const TabelGeser = ({ children, judul = "Tabel yang dapat digeser" }: Berjudul) => (
  <div className={styles.scroll} role="region" aria-label={judul} tabIndex={0}>{children}</div>
);

export function Gambar({ src, alt, caption, width = 720, height = 400 }: {
  src: string; alt: string; caption?: string; width?: number; height?: number;
}) {
  const unoptimized = src.startsWith("/materi-berbayar/");
  return (
    <figure className={styles.figure}>
      <a href={src} target="_blank" rel="noopener" aria-label={`Perbesar gambar: ${alt}`}>
        <Image src={src} alt={alt} width={width} height={height} unoptimized={unoptimized} />
      </a>
      {caption && <figcaption>{caption}</figcaption>}
    </figure>
  );
}

export { CekPaham, Contoh, Langkah };

export const materiComponents = {
  TujuanBelajar, Definisi, Teorema, Rumus, Bukti, Contoh, Langkah,
  BahasaGampang, KapanDipakai, KamusSimbol, FokusUAS, CekPaham, AlurVisual,
  Catatan, Tips, Peringatan, KesalahanUmum, Salah, Benar, Ringkasan, Gambar, TabelGeser,
};
