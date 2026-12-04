"use client";

import { Children, useState, type ReactNode } from "react";
import { Check, Copy, HelpCircle } from "lucide-react";
import styles from "./materi.module.css";

export function Contoh({ children, judul, tingkat, id }: {
  children: ReactNode;
  judul: string;
  tingkat: "mudah" | "sedang" | "ujian" | 1 | 2 | 3;
  id?: string;
  hasil?: string | number;
  hitungan?: string;
}) {
  const [shown, setShown] = useState(0);
  const steps = Children.toArray(children);
  const level = { mudah: "Mudah", sedang: "Sedang", ujian: "Setara Ujian", 1: "Mudah", 2: "Sedang", 3: "Setara Ujian" }[tingkat];

  return (
    <section id={id} className={`${styles.box} ${styles.example}`} aria-label={judul}>
      <div className={styles.exampleHead}>
        <span className={styles.levelBadge}>{level}</span>
        {steps.length > 1 && (
          <span className={styles.stepCounter}>
            Bagian {Math.min(shown + 1, steps.length)} / {steps.length}
          </span>
        )}
      </div>
      <h3>{judul}</h3>
      {steps.map((step, index) => <div key={index} hidden={index > shown}>{step}</div>)}
      {steps.length > 1 && (
        <div className={styles.actions}>
          {shown < steps.length - 1 && (
            <button type="button" className={styles.primaryButton} onClick={() => setShown(shown + 1)}>
              Tampilkan langkah berikutnya
            </button>
          )}
          {shown + 1 < steps.length - 1 && (
            <button type="button" onClick={() => setShown(steps.length - 1)}>
              Tampilkan semua
            </button>
          )}
          {shown > 0 && shown >= steps.length - 1 && (
            <button type="button" onClick={() => setShown(0)}>
              Ringkas langkah
            </button>
          )}
        </div>
      )}
    </section>
  );
}

export function SalinRumus({ latex, compact = false }: { latex: string; compact?: boolean }) {
  const [status, setStatus] = useState("");
  const [copied, setCopied] = useState(false);

  return (
    <div className={compact ? undefined : styles.actions}>
      <button
        type="button"
        className={compact ? styles.copyButton : undefined}
        onClick={async () => {
          try {
            await navigator.clipboard.writeText(latex);
            setCopied(true);
            setStatus("LaTeX disalin");
            setTimeout(() => setCopied(false), 1800);
          } catch {
            setStatus("Gagal menyalin LaTeX.");
          }
        }}
      >
        {copied ? <Check size={14} aria-hidden /> : <Copy size={14} aria-hidden />}
        <span>{copied ? "Tersalin" : "Salin LaTeX"}</span>
      </button>
      {!compact && <span className={styles.statusText} role="status" aria-live="polite">{status}</span>}
    </div>
  );
}

export function CekPaham({ pertanyaan, jawaban, judul = "Cek: sudah masuk akal?" }: {
  pertanyaan: string;
  jawaban: string;
  judul?: string;
}) {
  const [open, setOpen] = useState(false);
  return (
    <section className={`${styles.box} ${styles.checkCard}`} aria-label={judul}>
      <p className={styles.label}><HelpCircle size={17} aria-hidden /> {judul}</p>
      <p>{pertanyaan}</p>
      <div className={styles.actions}>
        <button type="button" aria-expanded={open} onClick={() => setOpen(!open)}>
          {open ? "Tutup penjelasan" : "Lihat penjelasannya"}
        </button>
      </div>
      {open && <div className={styles.checkAnswer}>{jawaban}</div>}
    </section>
  );
}
