"""Verification and editorial chart generation for MSP 10.2 — Uji t dua rataan (ragam tidak diketahui)."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah): Chapter 10.pdf hlm. 16-18 — NYSE vs NASDAQ
    # Pooled-variance two-sample t-test, two-tailed, alpha = 0.05
    # ------------------------------------------------------------------
    n1_1, xb1_1, s1_1 = 21, 3.27, 1.30
    n2_1, xb2_1, s2_1 = 25, 2.53, 1.16
    df1 = n1_1 + n2_1 - 2  # 44
    sp2_1 = ((n1_1 - 1) * (s1_1 ** 2) + (n2_1 - 1) * (s2_1 ** 2)) / df1
    sp_1 = math.sqrt(sp2_1)
    se1 = math.sqrt(sp2_1 * (1.0 / n1_1 + 1.0 / n2_1))
    t1 = (xb1_1 - xb2_1) / se1
    tcrit1 = float(stats.t.ppf(0.975, df1))
    pval1 = float(2.0 * stats.t.sf(abs(t1), df1))
    ci1_lo = (xb1_1 - xb2_1) - tcrit1 * se1
    ci1_hi = (xb1_1 - xb2_1) + tcrit1 * se1
    assert df1 == 44
    assert abs(sp2_1 - 1.5021454545) < 1e-6
    assert abs(t1 - 2.03975) < 1e-4
    assert abs(t1) > tcrit1
    assert ci1_lo > 0 and ci1_hi > 0
    results["ex-msp-10-02-001"] = f"{t1:.3f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang): Pengujian Hipotesis.pptx slide 24 — Contoh Kasus 2 UNPAD
    # Kratingdaeng (Pop 1: n=12, xbar=44, s^2=16) vs Extra Joss (Pop 2: n=15, xbar=40, s^2=9)
    # Right-tailed H1: mu_KD > mu_EJ, alpha = 0.05
    # ------------------------------------------------------------------
    n1_2, xb1_2, v1_2 = 12, 44.0, 16.0
    n2_2, xb2_2, v2_2 = 15, 40.0, 9.0
    f2 = v1_2 / v2_2
    fcrit2 = float(stats.f.ppf(0.975, n1_2 - 1, n2_2 - 1))
    assert f2 < fcrit2  # gagal tolak kesamaan ragam -> asumsi ragam sama wajar
    df2 = n1_2 + n2_2 - 2  # 25
    sp2_2 = ((n1_2 - 1) * v1_2 + (n2_2 - 1) * v2_2) / df2  # (176 + 126)/25 = 12.08
    sp_2 = math.sqrt(sp2_2)
    se2 = math.sqrt(sp2_2 * (1.0 / n1_2 + 1.0 / n2_2))
    t2 = (xb1_2 - xb2_2) / se2
    tcrit2 = float(stats.t.ppf(0.95, df2))
    pval2 = float(stats.t.sf(t2, df2))
    # Welch cross-check
    se2_w = math.sqrt(v1_2 / n1_2 + v2_2 / n2_2)
    t2_w = (xb1_2 - xb2_2) / se2_w
    df2_w = (v1_2 / n1_2 + v2_2 / n2_2) ** 2 / (
        (v1_2 / n1_2) ** 2 / (n1_2 - 1) + (v2_2 / n2_2) ** 2 / (n2_2 - 1)
    )
    assert abs(sp2_2 - 12.08) < 1e-12
    assert t2 > tcrit2
    results["ex-msp-10-02-002"] = f"{t2:.4f}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang): Pendugaan parameter.ppt slide 21-22 — Contoh 3 UNPAD
    # Kekuatan kertas karton Persh. A vs Persh. B (asumsi ragam berbeda / Welch)
    # ------------------------------------------------------------------
    karton_a = np.array([30, 35, 50, 45, 60, 25, 45, 45, 50, 40], dtype=float)
    karton_b = np.array([50, 60, 55, 40, 65, 60, 65, 65, 50, 55], dtype=float)
    nA, nB = len(karton_a), len(karton_b)
    mA, mB = float(np.mean(karton_a)), float(np.mean(karton_b))
    vA, vB = float(np.var(karton_a, ddof=1)), float(np.var(karton_b, ddof=1))
    sA, sB = math.sqrt(vA), math.sqrt(vB)
    diff3 = mB - mA  # 14.0
    a3, b3 = vB / nB, vA / nA
    se3 = math.sqrt(a3 + b3)
    df3_exact = (a3 + b3) ** 2 / ((a3 ** 2) / (nB - 1) + (b3 ** 2) / (nA - 1))
    df3_floor = math.floor(df3_exact)  # 17
    tcrit3 = float(stats.t.ppf(0.975, df3_floor))  # 2.1098 -> slide 2.11
    me3 = tcrit3 * se3
    ci3_lo, ci3_hi = diff3 - me3, diff3 + me3
    t3 = diff3 / se3
    pval3 = float(2.0 * stats.t.sf(abs(t3), df3_floor))
    assert abs(mA - 42.5) < 1e-12 and abs(mB - 56.5) < 1e-12
    assert df3_floor == 17
    assert t3 > tcrit3 and ci3_lo > 0
    results["ex-msp-10-02-003"] = f"{t3:.4f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian): UAS MSP 2025.xlsx — Soal 1d
    # Peningkatan BMI 6 tahun: Perokok Berat (Pop 1, n=10) vs Bukan Perokok (Pop 2, n=10)
    # Right-tailed H1: mu_D1 > mu_D2, alpha = 0.05
    # ------------------------------------------------------------------
    bp_awal = np.array([26.5, 33.8, 27.6, 24.4, 25.6, 32.3, 31.9, 27.0, 31.2, 36.3])
    bp_akhir = np.array([29.3, 32.9, 25.5, 28.3, 27.3, 37.1, 35.4, 28.8, 30.4, 37.1])
    pb_awal = np.array([25.6, 24.4, 31.0, 20.4, 22.3, 22.2, 20.8, 23.5, 26.6, 23.0])
    pb_akhir = np.array([31.1, 27.6, 36.6, 20.8, 23.2, 23.8, 26.1, 31.0, 29.2, 24.0])
    d_pb = pb_akhir - pb_awal  # Pop 1: perokok berat
    d_bp = bp_akhir - bp_awal  # Pop 2: bukan perokok
    n1_4, n2_4 = len(d_pb), len(d_bp)
    m1_4, m2_4 = float(np.mean(d_pb)), float(np.mean(d_bp))
    v1_4, v2_4 = float(np.var(d_pb, ddof=1)), float(np.var(d_bp, ddof=1))
    s1_4, s2_4 = math.sqrt(v1_4), math.sqrt(v2_4)
    f4 = max(v1_4, v2_4) / min(v1_4, v2_4)
    fcrit4 = float(stats.f.ppf(0.975, n1_4 - 1, n2_4 - 1))
    assert f4 < fcrit4  # asumsi ragam sama terpenuhi!
    df4 = n1_4 + n2_4 - 2  # 18
    sp2_4 = ((n1_4 - 1) * v1_4 + (n2_4 - 1) * v2_4) / df4
    sp_4 = math.sqrt(sp2_4)
    se4 = math.sqrt(sp2_4 * (1.0 / n1_4 + 1.0 / n2_4))
    t4 = (m1_4 - m2_4) / se4
    tcrit4 = float(stats.t.ppf(0.95, df4))
    pval4 = float(stats.t.sf(t4, df4))
    # Welch cross-check
    se4_w = math.sqrt(v1_4 / n1_4 + v2_4 / n2_4)
    t4_w = (m1_4 - m2_4) / se4_w
    df4_w = (v1_4 / n1_4 + v2_4 / n2_4) ** 2 / (
        (v1_4 / n1_4) ** 2 / (n1_4 - 1) + (v2_4 / n2_4) ** 2 / (n2_4 - 1)
    )
    results["ex-msp-10-02-004"] = f"{t4:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 10.2 (auto-verifiable)
    # ------------------------------------------------------------------
    # msp-10-02-003 (isian): hitung ragam gabungan S_p^2 dari n1=11, S1=4; n2=16, S2=6
    q3_sp2 = ((11 - 1) * (4.0 ** 2) + (16 - 1) * (6.0 ** 2)) / (11 + 16 - 2)
    assert abs(q3_sp2 - 28.0) < 1e-12
    results["msp-10-02-003"] = f"{q3_sp2:.2f}"

    # msp-10-02-004 (pg): uji t pooled dua sisi alpha=0.05
    # n1=10, xbar1=84.0, s1^2=18; n2=10, xbar2=78.0, s2^2=14
    q4_sp2 = (9 * 18.0 + 9 * 14.0) / 18
    q4_se = math.sqrt(q4_sp2 * (1.0 / 10 + 1.0 / 10))
    q4_t = (84.0 - 78.0) / q4_se
    q4_tcrit = float(stats.t.ppf(0.975, 18))
    assert abs(q4_sp2 - 16.0) < 1e-12 and q4_t > q4_tcrit
    results["msp-10-02-004"] = f"{q4_t:.2f}"

    # msp-10-02-005 (isian): hitung db_eff Welch-Satterthwaite
    # n1=10, s1^2=30 (s1^2/n1 = 3); n2=10, s2^2=40 (s2^2/n2 = 4)
    q5_a, q5_b = 30.0 / 10, 40.0 / 10
    q5_df = ((q5_a + q5_b) ** 2) / ((q5_a ** 2) / 9 + (q5_b ** 2) / 9)
    assert abs(q5_df - 17.64) < 1e-12
    results["msp-10-02-005"] = f"{q5_df:.2f}"

    # ------------------------------------------------------------------
    # Bagian II (retrofit B-13): dua kelas — uji t pooled dua sisi
    # n1 = n2 = 16, xbar1 = 74, S1 = 8; xbar2 = 70, S2 = 8; alpha = 0.05
    # ------------------------------------------------------------------
    sp2_b2 = ((16 - 1) * (8.0 ** 2) + (16 - 1) * (8.0 ** 2)) / (16 + 16 - 2)
    se_b2 = math.sqrt(sp2_b2 * (1.0 / 16 + 1.0 / 16))
    t_b2 = (74.0 - 70.0) / se_b2
    tcrit_b2 = float(stats.t.ppf(0.975, 30))
    pval_b2 = float(2.0 * stats.t.sf(abs(t_b2), 30))
    assert abs(sp2_b2 - 64.0) < 1e-12 and abs(tcrit_b2 - 2.0423) < 1e-4
    assert abs(t_b2) < tcrit_b2  # gagal menolak H0
    results["ex-msp-10-02-006"] = f"{t_b2:.4f}"

    return {
        "verify_map": results,
        "details": {
            "ex1_nyse_nasdaq": {
                "df": df1, "sp2": sp2_1, "sp": sp_1, "se": se1,
                "t": t1, "tcrit": tcrit1, "pval": pval1, "ci95": [ci1_lo, ci1_hi],
            },
            "ex2_kafein": {
                "F": f2, "Fcrit_025": fcrit2, "df": df2, "sp2": sp2_2, "sp": sp_2,
                "se": se2, "t": t2, "tcrit": tcrit2, "pval": pval2,
                "welch_se": se2_w, "welch_t": t2_w, "welch_df": df2_w,
            },
            "ex3_karton": {
                "mA": mA, "vA": vA, "sA": sA, "mB": mB, "vB": vB, "sB": sB,
                "diff": diff3, "se": se3, "df_exact": df3_exact, "df_floor": df3_floor,
                "tcrit_17": tcrit3, "me": me3, "ci95": [ci3_lo, ci3_hi],
                "t": t3, "pval": pval3,
            },
            "ex4_uas_1d": {
                "d_pb": [round(float(v), 2) for v in d_pb],
                "d_bp": [round(float(v), 2) for v in d_bp],
                "m1_pb": m1_4, "v1_pb": v1_4, "s1_pb": s1_4,
                "m2_bp": m2_4, "v2_bp": v2_4, "s2_bp": s2_4,
                "diff": m1_4 - m2_4, "F": f4, "Fcrit_025": fcrit4,
                "df": df4, "sp2": sp2_4, "sp": sp_4, "se": se4,
                "t": t4, "tcrit": tcrit4, "pval": pval4,
                "welch_se": se4_w, "welch_t": t4_w, "welch_df": df4_w,
            },
            "q3": {"sp2": q3_sp2},
            "q4": {"sp2": q4_sp2, "se": q4_se, "t": q4_t, "tcrit_18": q4_tcrit},
            "q5": {"a": q5_a, "b": q5_b, "df_eff": q5_df},
        },
    }


def render_charts(details: dict[str, Any]) -> None:
    root = Path(__file__).resolve().parents[3]
    out_dir = root / "content" / "statistika" / "aset-berbayar" / "msp"
    out_dir.mkdir(parents=True, exist_ok=True)

    paper = "#faf8f4"
    ink = "#1e293b"
    emerald = "#0f766e"
    crimson = "#be123c"
    blue = "#2563eb"
    amber = "#b45309"
    muted = "#64748b"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })

    # ------------------------------------------------------------------
    # Chart 1: Contoh 1 (NYSE vs NASDAQ, two-tailed) & Contoh 2 (Kafein, right-tailed)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.14}, constrained_layout=True
    )

    # Panel A: Contoh 1 NYSE vs NASDAQ (t, df=44, two-tailed alpha=0.05)
    ex1 = details["ex1_nyse_nasdaq"]
    df1 = ex1["df"]
    tc1 = ex1["tcrit"]
    th1 = ex1["t"]
    th1_s = f"{th1:.3f}".replace(".", "{,}")
    tc1_s = f"{tc1:.3f}".replace(".", "{,}")

    x1 = np.linspace(-4.0, 4.0, 700)
    y1 = stats.t.pdf(x1, df1)
    yc1 = float(stats.t.pdf(tc1, df1))
    ax1.set_facecolor(paper)
    ax1.plot(x1, y1, color=ink, lw=2.0)
    ax1.fill_between(x1[x1 <= -tc1], 0, y1[x1 <= -tc1], color=crimson, alpha=0.28)
    ax1.fill_between(x1[x1 >= tc1], 0, y1[x1 >= tc1], color=crimson, alpha=0.28)
    ax1.plot([-tc1, -tc1], [0, yc1], color=muted, lw=1.25, ls="--", zorder=3)
    ax1.plot([tc1, tc1], [0, yc1], color=muted, lw=1.25, ls="--", zorder=3)
    ax1.plot([th1, th1], [0, 0.155], color=crimson, lw=2.0, zorder=4)
    ax1.scatter([th1], [0], color=crimson, s=22, clip_on=False, zorder=5)

    ax1.text(0, 0.16, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.3, color=ink)
    ax1.annotate(
        f"$t_{{\\mathrm{{hit}}}} = +{th1_s}$\n(melewati $+{tc1_s}$)",
        xy=(th1 + 0.02, 0.16),
        xytext=(2.55, 0.31),
        ha="center",
        fontsize=8.1,
        fontweight="bold",
        color=crimson,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#fff1f2", "ec": crimson, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2, "connectionstyle": "arc3,rad=-0.16"},
    )
    ax1.text(-3.00, 0.085, "Tolak $H_0$\n($\\alpha/2=0{,}025$)", ha="center", fontsize=7.5, color=crimson, fontweight="bold")
    ax1.text(3.05, 0.085, "Tolak $H_0$\n($\\alpha/2=0{,}025$)", ha="center", fontsize=7.5, color=crimson, fontweight="bold")
    # Omit th1 from x-ticks because it is within 0.025 units of tc1
    ax1.set_xticks([-tc1, 0, tc1])
    ax1.set_xticklabels([f"$-{tc1_s}$", "$0$", f"$+{tc1_s}$"], fontsize=8.1)
    ax1.set_title("Contoh 1: NYSE vs. NASDAQ (Dua Sisi, $\\mathrm{db}=44$)\nKeputusan: Tolak $H_0$ ($\\alpha=0{,}05$)", fontsize=9.5, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji $t$", color=ink, labelpad=4)
    ax1.set_xlim(-4.2, 4.2)
    ax1.set_ylim(0, 0.445)
    ax1.set_yticks([])
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)

    # Panel B: Contoh 2 UNPAD Kafein (t, df=25, right-tailed alpha=0.05)
    ex2 = details["ex2_kafein"]
    df2 = ex2["df"]
    tc2 = ex2["tcrit"]
    th2 = ex2["t"]
    th2_s = f"{th2:.3f}".replace(".", "{,}")
    tc2_s = f"{tc2:.3f}".replace(".", "{,}")

    x2 = np.linspace(-4.2, 4.5, 800)
    y2 = stats.t.pdf(x2, df2)
    yc2 = float(stats.t.pdf(tc2, df2))
    ax2.set_facecolor(paper)
    ax2.plot(x2, y2, color=ink, lw=2.0)
    ax2.fill_between(x2[x2 >= tc2], 0, y2[x2 >= tc2], color=crimson, alpha=0.28)
    ax2.plot([tc2, tc2], [0, yc2], color=muted, lw=1.25, ls="--", zorder=3)
    ax2.plot([th2, th2], [0, 0.145], color=crimson, lw=2.0, zorder=4)
    ax2.scatter([th2], [0], color=crimson, s=22, clip_on=False, zorder=5)

    ax2.text(-0.15, 0.16, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.3, color=ink)
    ax2.annotate(
        f"$t_{{\\mathrm{{hit}}}} = +{th2_s}$\n(jauh di daerah tolak)",
        xy=(th2, 0.15),
        xytext=(2.65, 0.31),
        ha="center",
        fontsize=8.1,
        fontweight="bold",
        color=crimson,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#fff1f2", "ec": crimson, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2, "connectionstyle": "arc3,rad=-0.12"},
    )
    ax2.text(3.80, 0.085, "Tolak $H_0$\n($\\alpha=0{,}05$)", ha="center", fontsize=7.6, color=crimson, fontweight="bold")
    ax2.set_xticks([0, tc2, th2])
    ax2.set_xticklabels(["$0$", f"$+{tc2_s}$", f"$+{th2_s}$"], fontsize=8.0)
    ax2.set_title("Contoh 2: Kafein UNPAD (Ekor Kanan, $\\mathrm{db}=25$)\nKeputusan: Tolak $H_0$ ($\\alpha=0{,}05$)", fontsize=9.5, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $t$", color=ink, labelpad=4)
    ax2.set_xlim(-3.85, 4.55)
    ax2.set_ylim(0, 0.445)
    ax2.set_yticks([])
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.savefig(out_dir / "uji-t-dua-rataan-nyse-kafein.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: Contoh 3 (Welch CI 95% Kertas Karton) & Contoh 4 (UAS 2025 Soal 1d)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.16}, constrained_layout=True
    )

    # Panel A: Contoh 3 Kertas Karton — Selang Kepercayaan 95% Welch (db_eff = 17)
    ex3 = details["ex3_karton"]
    ci_lo, ci_hi = ex3["ci95"]
    diff3 = ex3["diff"]
    lo_s = f"{ci_lo:.2f}".replace(".", "{,}")
    hi_s = f"{ci_hi:.2f}".replace(".", "{,}")

    ax1.set_facecolor(paper)
    # Vertical reference line at 0 (H0: mu_B - mu_A = 0)
    ax1.axvline(0, color=crimson, lw=1.6, ls="--", zorder=2)
    ax1.axvspan(-4.0, 0, color="#fff1f2", alpha=0.55, zorder=1)
    # CI bar
    y_bar = 0.46
    ax1.hlines(y_bar, ci_lo, ci_hi, color=emerald, lw=4.5, zorder=3)
    ax1.vlines([ci_lo, ci_hi], y_bar - 0.06, y_bar + 0.06, color=emerald, lw=2.2, zorder=4)
    ax1.scatter([diff3], [y_bar], color=amber, edgecolor=ink, s=95, zorder=5)

    ax1.annotate(
        "Titik duga\n$\\bar{x}_B - \\bar{x}_A = +14{,}0$",
        xy=(diff3, y_bar + 0.04),
        xytext=(diff3, 0.84),
        ha="center",
        va="center",
        fontsize=8.2,
        fontweight="bold",
        color=ink,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#fef3c7", "ec": amber, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": amber, "lw": 1.2},
    )
    ax1.text(ci_lo, y_bar + 0.11, f"Batas bawah\n${lo_s}$", ha="center", va="bottom", fontsize=7.9, color=emerald, fontweight="bold")
    ax1.text(ci_hi, y_bar + 0.11, f"Batas atas\n${hi_s}$", ha="center", va="bottom", fontsize=7.9, color=emerald, fontweight="bold")
    ax1.annotate(
        "Patokan $H_0$: $0$\n(di luar selang!)",
        xy=(0.2, 0.25),
        xytext=(7.8, 0.18),
        ha="center",
        va="center",
        fontsize=7.9,
        fontweight="bold",
        color=crimson,
        bbox={"boxstyle": "round,pad=0.28", "fc": "#fff1f2", "ec": crimson, "lw": 0.85},
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.15, "connectionstyle": "arc3,rad=-0.10"},
    )
    ax1.set_xticks([0, 5, 10, 15, 20, 25])
    ax1.set_xticklabels(["$0$", "$5$", "$10$", "$15$", "$20$", "$25$"], fontsize=8.2)
    ax1.set_xlim(-4.0, 27.5)
    ax1.set_ylim(0, 1.0)
    ax1.set_yticks([])
    ax1.set_xlabel("Selisih kekuatan karton $\\mu_B - \\mu_A$ (beban)", color=ink, labelpad=4)
    ax1.set_title("Contoh 3: Karton A vs. B (Welch SK 95%, $\\mathrm{db}_{\\mathrm{eff}}=17$)\nAngka $0$ di luar selang $\\Rightarrow$ Tolak $H_0$", fontsize=9.3, fontweight="bold", color=ink, pad=8)
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)

    # Panel B: Contoh 4 UAS MSP 2025 Soal 1d (t, df=18, right-tailed alpha=0.05)
    ex4 = details["ex4_uas_1d"]
    df4 = ex4["df"]
    tc4 = ex4["tcrit"]
    th4 = ex4["t"]
    th4_s = f"{th4:.3f}".replace(".", "{,}")
    tc4_s = f"{tc4:.3f}".replace(".", "{,}")
    reject4 = th4 > tc4

    x4 = np.linspace(-4.0, 4.2, 750)
    y4 = stats.t.pdf(x4, df4)
    yc4 = float(stats.t.pdf(tc4, df4))
    ax2.set_facecolor(paper)
    ax2.plot(x4, y4, color=ink, lw=2.0)
    ax2.fill_between(x4[x4 >= tc4], 0, y4[x4 >= tc4], color=crimson, alpha=0.28)
    ax2.plot([tc4, tc4], [0, yc4], color=crimson, lw=1.2, ls="--", zorder=3)
    stat_color = crimson if reject4 else blue
    ax2.plot([th4, th4], [0, 0.165], color=stat_color, lw=1.9, zorder=4)
    ax2.scatter([th4], [0], color=stat_color, s=16, clip_on=False, zorder=5)

    ax2.text(-0.15, 0.16, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    box_fc = "#fff1f2" if reject4 else "#eff6ff"
    note_sub = f"(melewati $+{tc4_s}$)" if reject4 else f"(belum melewati $+{tc4_s}$)"
    ax2.annotate(
        f"$t_{{\\mathrm{{hit}}}} = +{th4_s}$\n{note_sub}",
        xy=(th4, 0.17),
        xytext=(2.10, 0.315),
        ha="center",
        fontsize=8.1,
        fontweight="bold",
        color=stat_color,
        bbox={"boxstyle": "round,pad=0.3", "fc": box_fc, "ec": stat_color, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": stat_color, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax2.text(2.90, 0.085, "Tolak $H_0$\n($\\alpha=0{,}05$)", ha="center", fontsize=7.6, color=crimson, fontweight="bold")
    if abs(th4 - tc4) < 0.45:
        ax2.set_xticks([0, tc4])
        ax2.set_xticklabels(["$0$", f"$+{tc4_s}$"], fontsize=8.1)
    else:
        ax2.set_xticks([0, th4, tc4] if th4 < tc4 else [0, tc4, th4])
        labels4 = ["$0$", f"$+{th4_s}$", f"$+{tc4_s}$"] if th4 < tc4 else ["$0$", f"$+{tc4_s}$", f"$+{th4_s}$"]
        ax2.set_xticklabels(labels4, fontsize=8.0)
    dec_label = "Tolak $H_0$" if reject4 else "Gagal Tolak $H_0$"
    ax2.set_title(f"Contoh 4: UAS MSP 2025 Soal 1d (Ekor Kanan, $\\mathrm{{db}}=18$)\nKeputusan: {dec_label} ($\\alpha=0{{,}}05$)", fontsize=9.3, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $t$", color=ink, labelpad=4)
    ax2.set_xlim(-3.85, 4.10)
    ax2.set_ylim(0, 0.445)
    ax2.set_yticks([])
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.savefig(out_dir / "uji-t-dua-rataan-welch-uas.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 10.2 two-sample t-test (unknown variances) and render charts.")
    parser.add_argument("--render-charts", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    out = verify()
    if args.details:
        print(json.dumps(out, indent=2))
    else:
        print(json.dumps(out["verify_map"]))
    if args.render_charts:
        render_charts(out["details"])
