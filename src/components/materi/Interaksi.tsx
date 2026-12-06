"use client";

import { Children, isValidElement, useEffect, useRef, useState, type ReactNode } from "react";
import {
  BookOpenCheck, Check, ChevronDown, ChevronUp,
  Copy, Eye, EyeOff, HelpCircle, Layers, ListOrdered,
} from "lucide-react";
import styles from "./materi.module.css";

export function Langkah({ judul, children }: { judul?: string; children: ReactNode }) {
  return (
    <section className={styles.step}>
      {judul && <p className={styles.stepLabel}>{judul}</p>}
      <div className={styles.stepBody}>{children}</div>
    </section>
  );
}
Langkah.displayName = "Langkah";

function isLangkahNode(node: ReactNode): boolean {
  if (!isValidElement(node)) return false;
  if (node.type === Langkah) return true;
  if (typeof node.type === "function") {
    const fn = node.type as { displayName?: string; name?: string };
    if (fn.displayName === "Langkah" || fn.name === "Langkah") return true;
  }
  // When MDX (Server Component) passes <Langkah> into client <Contoh>,
  // Next.js serializes it as a lazy/client-reference element whose type is an object.
  if (typeof node.type !== "string" && node.props && typeof node.props === "object") {
    const props = node.props as Record<string, unknown>;
    if (typeof props.judul === "string") return true;
  }
  return false;
}

export function Contoh({ children, judul, tingkat, id }: {
  children: ReactNode;
  judul: string;
  tingkat: "mudah" | "sedang" | "ujian" | 1 | 2 | 3;
  id?: string;
  hasil?: string | number;
  hitungan?: string;
}) {
  const [shown, setShown] = useState(0);
  const rawChildren = Children.toArray(children);
  const langkahNodes = rawChildren.filter(isLangkahNode);
  const hasLangkahStructure = langkahNodes.length > 0;

  const levelKey = ({ mudah: "easy", sedang: "medium", ujian: "exam", 1: "easy", 2: "medium", 3: "exam" } as const)[tingkat];
  const level = { mudah: "Mudah", sedang: "Sedang", ujian: "Setara Ujian", 1: "Mudah", 2: "Sedang", 3: "Setara Ujian" }[tingkat];

  const promptNode = hasLangkahStructure ? langkahNodes[0] : null;
  const solutionSteps = hasLangkahStructure ? langkahNodes.slice(1) : [];
  const solutionCount = solutionSteps.length;
  const isAllOpen = hasLangkahStructure ? shown >= solutionCount && solutionCount > 0 : shown > 0;
  const isPartiallyOpen = hasLangkahStructure && shown > 0 && shown < solutionCount;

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
        {hasLangkahStructure && solutionCount > 0 && (
          <span className={styles.stepCounter}>
            <Layers size={13} aria-hidden />
            <span>
              {shown === 0
                ? `${solutionCount} langkah ringkas`
                : isAllOpen
                  ? `Semua ${solutionCount} langkah terbuka`
                  : `${shown} / ${solutionCount} langkah dibuka`}
            </span>
          </span>
        )}
      </div>

      <h3 className={styles.exampleTitle}>{judul}</h3>

      {hasLangkahStructure ? (
        <>
          {promptNode && <div className={styles.examplePrompt}>{promptNode}</div>}

          {solutionCount > 0 && (
            <div className={styles.solutionControls}>
              {shown === 0 ? (
                <>
                  <button
                    type="button"
                    className={styles.primaryButton}
                    aria-expanded={false}
                    onClick={() => setShown(solutionCount)}
                  >
                    <Eye size={16} aria-hidden />
                    <span>Lihat pembahasan lengkap ({solutionCount} langkah)</span>
                  </button>
                  {solutionCount > 1 && (
                    <button
                      type="button"
                      className={styles.secondaryButton}
                      onClick={() => setShown(1)}
                    >
                      <ListOrdered size={15} aria-hidden />
                      <span>Buka bertahap</span>
                    </button>
                  )}
                </>
              ) : (
                <>
                  {isPartiallyOpen && (
                    <>
                      <button
                        type="button"
                        className={styles.primaryButton}
                        onClick={() => setShown(shown + 1)}
                      >
                        <ChevronDown size={16} aria-hidden />
                        <span>Langkah berikutnya ({shown + 1}/{solutionCount})</span>
                      </button>
                      <button
                        type="button"
                        className={styles.secondaryButton}
                        onClick={() => setShown(solutionCount)}
                      >
                        <Eye size={15} aria-hidden />
                        <span>Tampilkan semua</span>
                      </button>
                    </>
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
              {solutionSteps.map((step, index) => (
                <div
                  key={index}
                  hidden={index + 1 > shown}
                  className={styles.solutionStepItem}
                >
                  <span className={styles.stepNumBadge} aria-hidden>{index + 1}</span>
                  <div className={styles.solutionStepWrap}>{step}</div>
                </div>
              ))}
              {isAllOpen && solutionCount >= 3 && (
                <div className={styles.solutionFooterToggle}>
                  <button
                    type="button"
                    className={styles.ghostButton}
                    onClick={() => setShown(0)}
                  >
                    <ChevronUp size={15} aria-hidden />
                    <span>Ringkas kembali pembahasan</span>
                  </button>
                </div>
              )}
            </div>
          )}
        </>
      ) : (
        <div className={styles.legacyExampleBody}>{rawChildren}</div>
      )}
    </section>
  );
}

export function SalinRumus({ latex, compact = false }: { latex: string; compact?: boolean }) {
  const [status, setStatus] = useState("");
  const [copied, setCopied] = useState(false);
  const timerRef = useRef<number | undefined>(undefined);

  useEffect(() => {
    return () => {
      if (timerRef.current !== undefined) window.clearTimeout(timerRef.current);
    };
  }, []);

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
            if (timerRef.current !== undefined) window.clearTimeout(timerRef.current);
            timerRef.current = window.setTimeout(() => setCopied(false), 1800);
          } catch {
            setStatus("Gagal menyalin LaTeX.");
          }
        }}
      >
        {copied ? <Check size={14} aria-hidden /> : <Copy size={14} aria-hidden />}
        <span>{copied ? "Tersalin" : "Salin LaTeX"}</span>
      </button>
      <span className={compact ? "sr-only" : styles.statusText} role="status" aria-live="polite">{status}</span>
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
