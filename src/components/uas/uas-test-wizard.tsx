"use client";

import Link from "next/link";
import { useId, useState } from "react";
import { AlertTriangle, ArrowRight, CheckCircle2, Compass, ListChecks, RotateCcw } from "lucide-react";
import {
  resolveRecommendation,
  WIZARD_GOALS,
  type SampleSizeBand,
  type WizardGoalId,
} from "./uas-test-wizard-data";
import styles from "./uas-test-wizard.module.css";

export function UasTestWizard({
  embedded = false,
  onOpenNormalTool,
}: {
  embedded?: boolean;
  onOpenNormalTool?: () => void;
}) {
  const headingId = useId();
  const resultHeadingId = useId();
  const [goalId, setGoalId] = useState<WizardGoalId>("mean-1");
  const [conditionId, setConditionId] = useState<string>("sigma-known");
  const [sampleSize, setSampleSize] = useState<SampleSizeBand>("large");

  const activeGoal = WIZARD_GOALS.find((g) => g.id === goalId) ?? WIZARD_GOALS[0];
  const validCondition = activeGoal.conditions.some((c) => c.id === conditionId)
    ? conditionId
    : activeGoal.conditions[0].id;
  const recommendation = resolveRecommendation(activeGoal.id, validCondition);

  const Heading = embedded ? "h2" : "h1";
  const ResultHeading = embedded ? "h3" : "h2";

  function handleGoalChange(nextGoalId: WizardGoalId) {
    const nextGoal = WIZARD_GOALS.find((g) => g.id === nextGoalId) ?? WIZARD_GOALS[0];
    setGoalId(nextGoal.id);
    setConditionId(nextGoal.conditions[0].id);
  }

  function handleReset() {
    setGoalId("mean-1");
    setConditionId("sigma-known");
    setSampleSize("large");
  }

  return (
    <section className={styles.wizard} aria-labelledby={headingId}>
      <header className={styles.header}>
        <div className={styles.headerTop}>
          <div>
            <span className={styles.kicker}>
              <Compass size={14} aria-hidden /> Peta Pilih Uji Statistik
            </span>
            <Heading id={headingId} className={styles.title}>
              Bingung Soal Ini Pakai Uji Apa?
            </Heading>
          </div>
          <button type="button" className={styles.resetBtn} onClick={handleReset} aria-label="Reset pilihan peta pilih uji">
            <RotateCcw size={14} aria-hidden />
            <span>Reset</span>
          </button>
        </div>
        <p className={styles.subtitle}>
          Pilih tujuan analisis dan informasi yang ada di soal. Kamu langsung mendapat nama uji, rumus statistik uji, asumsi kunci, dan jebakan yang sering muncul di UAS MSP.
        </p>
      </header>

      <div className={styles.stepsLayout}>
        <div className={styles.stepColumn}>
          <div className={styles.stepBlock}>
            <div className={styles.stepHeader}>
              <span className={styles.stepBadge}>1</span>
              <span className={styles.stepTitle}>Apa tujuan analisis di soal?</span>
            </div>
            <div className={styles.goalGrid} role="group" aria-label="Pilih tujuan analisis statistik">
              {WIZARD_GOALS.map((goal) => {
                const isSelected = goal.id === activeGoal.id;
                return (
                  <button
                    key={goal.id}
                    type="button"
                    aria-pressed={isSelected}
                    className={`${styles.choiceBtn} ${isSelected ? styles.choiceBtnActive : ""}`}
                    onClick={() => handleGoalChange(goal.id)}
                  >
                    <strong>{goal.label}</strong>
                    <span>{goal.hint}</span>
                  </button>
                );
              })}
            </div>
          </div>

          <div className={styles.stepBlock}>
            <div className={styles.stepHeader}>
              <span className={styles.stepBadge}>2</span>
              <span className={styles.stepTitle}>Kondisi data yang diketahui</span>
            </div>
            <div className={styles.conditionStack} role="group" aria-label="Pilih kondisi data">
              {activeGoal.conditions.map((cond) => {
                const isSelected = cond.id === validCondition;
                return (
                  <button
                    key={cond.id}
                    type="button"
                    aria-pressed={isSelected}
                    className={`${styles.choiceBtn} ${isSelected ? styles.choiceBtnActive : ""}`}
                    onClick={() => setConditionId(cond.id)}
                  >
                    <strong>{cond.label}</strong>
                    <span>{cond.detail}</span>
                  </button>
                );
              })}
            </div>
          </div>

          {activeGoal.needsSampleSize && (
            <div className={styles.stepBlock}>
              <div className={styles.stepHeader}>
                <span className={styles.stepBadge}>3</span>
                <span className={styles.stepTitle}>Ukuran sampel (opsional, cek CLT)</span>
              </div>
              <div className={styles.sampleRow} role="group" aria-label="Pilih ukuran sampel">
                <button
                  type="button"
                  aria-pressed={sampleSize === "large"}
                  className={`${styles.sampleBtn} ${sampleSize === "large" ? styles.sampleBtnActive : ""}`}
                  onClick={() => setSampleSize("large")}
                >
                  n ≥ 30 (Sampel besar)
                </button>
                <button
                  type="button"
                  aria-pressed={sampleSize === "small"}
                  className={`${styles.sampleBtn} ${sampleSize === "small" ? styles.sampleBtnActive : ""}`}
                  onClick={() => setSampleSize("small")}
                >
                  n &lt; 30 (Sampel kecil)
                </button>
              </div>
            </div>
          )}
        </div>

        {recommendation && (
          <article className={styles.resultCard} aria-labelledby={resultHeadingId} aria-live="polite">
            <div className={styles.resultTop}>
              <div className={styles.resultTitleWrap}>
                <span className={styles.chapterTag}>{recommendation.chapterLabel}</span>
                <ResultHeading id={resultHeadingId} className={styles.resultTitle}>
                  {recommendation.testName}
                </ResultHeading>
              </div>
              <span className={styles.distBadge} aria-label={`Distribusi uji ${recommendation.distributionBadge}`}>
                Uji {recommendation.distributionBadge}
              </span>
            </div>

            <div className={styles.formulaCard}>
              <span className={styles.formulaLabel}>Rumus Statistik Uji</span>
              <div className={styles.formulaScroll} tabIndex={0} role="region" aria-label="Rumus statistik uji">
                <code>{recommendation.formula}</code>
              </div>
              <p className={styles.formulaLegend}>{recommendation.formulaLegend}</p>
            </div>

            <div className={styles.assumptionsBox}>
              <span className={styles.boxHeading}>
                <CheckCircle2 size={15} aria-hidden /> Syarat &amp; Asumsi Utama
              </span>
              <ul>
                {recommendation.assumptions.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
              {activeGoal.needsSampleSize && (
                <p className={styles.sampleGuidance}>
                  <strong>Catatan ukuran sampel ({sampleSize === "small" ? "n < 30" : "n ≥ 30"}):</strong>{" "}
                  {sampleSize === "small" ? recommendation.smallSampleNote : recommendation.largeSampleNote}
                </p>
              )}
            </div>

            <div className={styles.pitfallBox}>
              <span className={styles.boxHeading}>
                <AlertTriangle size={15} aria-hidden /> Jebakan yang Sering Terjadi
              </span>
              <p>{recommendation.commonPitfall}</p>
            </div>

            <div className={styles.resultActions}>
              <Link className={styles.primaryAction} href={recommendation.practiceHref}>
                <ListChecks size={15} aria-hidden />
                <span>Latihan Soal Bab Ini</span>
                <ArrowRight size={15} aria-hidden />
              </Link>
              {recommendation.usesNormalCurve && (
                onOpenNormalTool ? (
                  <button type="button" className={styles.secondaryAction} onClick={onOpenNormalTool}>
                    <span>Hitung di Simulator Kurva Normal</span>
                    <ArrowRight size={14} aria-hidden />
                  </button>
                ) : (
                  <Link className={styles.secondaryAction} href="/uas/tabel-z">
                    <span>Hitung di Simulator Kurva Normal</span>
                    <ArrowRight size={14} aria-hidden />
                  </Link>
                )
              )}
            </div>
          </article>
        )}
      </div>
    </section>
  );
}
