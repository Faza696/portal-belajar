import Image from "next/image";
import type { ComponentType, ReactNode } from "react";
import {
  AlertTriangle, BookMarked, CheckCircle2, Compass, Flame,
  Info, Lightbulb, ListTree, Sigma, Sparkles, Target, XCircle,
} from "lucide-react";
import { CekPaham, Contoh, SalinRumus } from "./Interaksi";
import styles from "./materi.module.css";

type Konten = { children: ReactNode };
type Berjudul = Konten & { judul?: string };
type IconType = ComponentType<{ size?: number; "aria-hidden"?: boolean }>;

function Kotak({ children, label, judul, Icon, className = "" }: Berjudul & {
  label: string;
  Icon?: IconType;
  className?: string;
}) {
  return (
    <section className={`${styles.box} ${className}`} aria-label={judul || label}>
      <p className={styles.label}>
        {Icon && <Icon size={17} aria-hidden />}
        <span>{label}{judul ? ` · ${judul}` : ""}</span>
      </p>
      {children}
    </section>
  );
}

export const TujuanBelajar = ({ children }: Konten) => (
  <div className={`${styles.box} ${styles.goals}`}>
    <span className={styles.icon} aria-hidden><Target size={18} aria-hidden /></span>
    <div>{children}</div>
  </div>
);

export const Definisi = (props: Berjudul) => (
  <Kotak {...props} label="Definisi" Icon={BookMarked} className={styles.definition} />
);

export const Teorema = (props: Berjudul) => (
  <Kotak {...props} label="Teorema / Sifat" Icon={Sparkles} className={styles.theorem} />
);

export const Rumus = ({ latex, judul, children }: Berjudul & { latex: string }) => (
  <section className={`${styles.box} ${styles.formula}`} aria-label={judul || "Rumus"}>
    <div className={styles.formulaHeader}>
      <p className={styles.label}>
        <Sigma size={17} aria-hidden />
        <span>Rumus{judul ? ` · ${judul}` : ""}</span>
      </p>
      <SalinRumus latex={latex} compact />
    </div>
    <div className={styles.formulaBody}>{children}</div>
  </section>
);

export const Bukti = ({ judul = "Bukti atau penurunan", children }: Berjudul) => (
  <details className={styles.box}><summary>{judul}</summary>{children}</details>
);

export const Langkah = ({ judul, children }: Berjudul) => (
  <section className={styles.step}>
    {judul && <p className={styles.stepLabel}>{judul}</p>}
    {children}
  </section>
);

export const BahasaGampang = (props: Berjudul) => (
  <Kotak {...props} label="Intinya gini (bahasa gampang)" Icon={Lightbulb} className={styles.plain} />
);

export const KapanDipakai = (props: Berjudul) => (
  <Kotak {...props} label="Kapan pakai ini di soal?" Icon={Compass} className={styles.whenUsed} />
);

export const KamusSimbol = (props: Berjudul) => (
  <Kotak {...props} label="Kenali simbolnya dulu" Icon={ListTree} className={styles.symbolDict} />
);

export const FokusUAS = (props: Berjudul) => (
  <Kotak {...props} label="Fokus UAS" Icon={Flame} className={styles.uasBox} />
);

export const Catatan = (props: Berjudul) => (
  <Kotak {...props} label="Catatan" Icon={Info} className={styles.note} />
);

export const Tips = (props: Berjudul) => (
  <Kotak {...props} label="Tips" Icon={CheckCircle2} className={styles.tip} />
);

export const Peringatan = (props: Berjudul) => (
  <Kotak {...props} label="Peringatan" Icon={AlertTriangle} className={styles.warning} />
);

export const KesalahanUmum = ({ children }: Konten) => (
  <div className={styles.mistakes}>{children}</div>
);

export const Salah = ({ children }: Konten) => (
  <Kotak label="Salah" Icon={XCircle} className={styles.incorrect}>{children}</Kotak>
);

export const Benar = ({ children }: Konten) => (
  <Kotak label="Benar" Icon={CheckCircle2} className={styles.tip}>{children}</Kotak>
);

export const Ringkasan = ({ children }: Konten) => (
  <div className={`${styles.box} ${styles.summaryBox}`}>{children}</div>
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

export { CekPaham, Contoh };

export const materiComponents = {
  TujuanBelajar, Definisi, Teorema, Rumus, Bukti, Contoh, Langkah,
  BahasaGampang, KapanDipakai, KamusSimbol, FokusUAS, CekPaham,
  Catatan, Tips, Peringatan, KesalahanUmum, Salah, Benar, Ringkasan, Gambar, TabelGeser,
};
