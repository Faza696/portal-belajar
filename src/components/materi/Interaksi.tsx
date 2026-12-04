"use client";

import { Children, useState, type ReactNode } from "react";
import { BookOpenCheck, Check, ChevronDown, ChevronUp, Copy, Eye, EyeOff, HelpCircle, Layers } from "lucide-react";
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
  const levelKey = ({ mudah: "easy", sedang: "medium", ujian: "exam", 1: "easy", 2: "medium", 3: "exam" } as const)[tingkat];
  const level = { mudah: "Mudah", sedang: "Sedang", ujian: "Setara Ujian", 1: "Mudah", 2: "Sedang", 3: "Setara Ujian" }[tingkat];
  const solutionCount = Math.max(0, steps.length - 1);
  const openedSolutions = Math.min(shown, solutionCount);

  return (
    <section id={id} className={`${styles.box} ${styles.example}`} aria-label={judul}>
      <div className={styles.exampleHead}>
        <div className={styles.exampleBadges}>
          <span className={styles.examplePill}>
            <BookOpenCheck size={14} aria-hidden />
            <span>Contoh Soal</span>
          </span>
          <span className={`${styles.levelBadge} ${styles[`level_${levelKey}`]}`}>{level}</span>
        </div>
        {solutionCount > 0 && (
          <span className={styles.stepCounter}>
            <Layers size={13} aria-hidden />
            <span>
              {openedSolutions === 0
                ? `${solutionCount} langkah pembahasan`
                : `${openedSolutions} / ${solutionCount} langkah dibuka`}
            </span>
          </span>
        )}
      </div>

      <h3 className={styles.exampleTitle}>{judul}</h3>

      {steps.length > 0 && (
        <div className={styles.examplePrompt}>{steps[0]}</div>
      )}

      {solutionCount > 0 && (
        <div className={styles.solutionControls}>
          {shown === 0 ? (
            <>
              <button
                type="button"
                className={styles.primaryButton}
                aria-expanded={false}
                onClick={() => setShown(1)}
              >
                <ChevronDown size={16} aria-hidden />
                <span>Buka pembahasan (Langkah 1/{solutionCount})</span>
              </button>
              {solutionCount > 1 && (
                <button
                  type="button"
                  className={styles.secondaryButton}
                  onClick={() => setShown(steps.length - 1)}
                >
                  <Eye size={15} aria-hidden />
                  <span>Buka semua ({solutionCount} langkah)</span>
                </button>
              )}
            </>
          ) : (
            <>
              {shown < steps.length - 1 && (
                <button
                  type="button"
                  className={styles.primaryButton}
                  onClick={() => setShown(shown + 1)}
                >
                  <ChevronDown size={16} aria-hidden />
                  <span>Langkah berikutnya ({openedSolutions + 1}/{solutionCount})</span>
                </button>
              )}
              {shown + 1 < steps.length - 1 && (
                <button
                  type="button"
                  className={styles.secondaryButton}
                  onClick={() => setShown(steps.length - 1)}
                >
                  <Eye size={15} aria-hidden />
                  <span>Buka semua</span>
                </button>
              )}
              <button
                type="button"
                className={styles.ghostButton}
                aria-expanded={true}
                onClick={() => setShown(0)}
              >
                <ChevronUp size={16} aria-hidden />
                <span>Tutup pembahasan</span>
              </button>
            </>
          )}
        </div>
      )}

      {shown > 0 && solutionCount > 0 && (
        <div className={styles.solutionSteps}>
          {steps.slice(1).map((step, index) => (
            <div key={index} hidden={index + 1 > shown} className={styles.solutionStepWrap}>
              {step}
            </div>
          ))}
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
        className={compact ? styles.copyButton : styles.secondaryButton}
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
      <div className={styles.boxHeader}>
        <span className={styles.pillHeader}>
          <HelpCircle size={15} aria-hidden />
          <span>Cek Pemahaman</span>
        </span>
        <p className={styles.boxTitle}>{judul}</p>
      </div>
      <p className={styles.checkQuestion}>{pertanyaan}</p>
      <div className={styles.actions}>
        <button
          type="button"
          className={open ? styles.ghostButton : styles.checkToggleBtn}
          aria-expanded={open}
          onClick={() => setOpen(!open)}
        >
          {open ? <EyeOff size={15} aria-hidden /> : <Eye size={15} aria-hidden />}
          <span>{open ? "Tutup jawaban & penjelasan" : "Lihat jawaban & penjelasan"}</span>
          {open ? <ChevronUp size={15} aria-hidden /> : <ChevronDown size={15} aria-hidden />}
        </button>
      </div>
      {open && (
        <div className={styles.checkAnswer}>
          <span className={styles.checkAnswerTag}>Penjelasan</span>
          <p>{jawaban}</p>
        </div>
      )}
    </section>
  );
}
