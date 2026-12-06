"""Verification and editorial chart generation for MSP 10.3 — Uji t dan selang kepercayaan data berpasangan."""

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
    # Contoh 1 (mudah): Chapter 10.pdf hlm. 28-31 — Customer Service Training
    # D = After (2) - Before (1), n = 5, two-tailed, alpha = 0.01
    # ------------------------------------------------------------------
    before1 = np.array([6, 20, 3, 0, 4], dtype=float)
    after1 = np.array([4, 6, 2, 0, 0], dtype=float)
    d1 = after1 - before1  # [-2, -14, -1, 0, -4]
    n1 = len(d1)
    df1 = n1 - 1  # 4
    dbar1 = float(np.mean(d1))  # -4.2
    sd1 = float(np.std(d1, ddof=1))  # sqrt(32.2) = 5.674504...
    se1 = sd1 / math.sqrt(n1)
    t1_exact = dbar1 / se1  # -1.655029...
    t1_slide_sd = dbar1 / (5.67 / math.sqrt(n1))  # -1.65634... -> -1.66
    tcrit1 = float(stats.t.ppf(0.995, df1))  # 4.60409487
    pval1 = float(2.0 * stats.t.sf(abs(t1_exact), df1))
    ci1_lo = dbar1 - tcrit1 * se1
    ci1_hi = dbar1 + tcrit1 * se1
    assert n1 == 5 and df1 == 4
    assert abs(dbar1 - (-4.2)) < 1e-12
    assert abs(sd1 - math.sqrt(32.2)) < 1e-12
    assert abs(t1_exact) < tcrit1
    results["ex-msp-10-03-001"] = f"{t1_exact:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang): Pengujian Hipotesis.pptx slide 25-26 — Contoh Kasus 3 UNPAD
    # Curah hujan (mm) pada 10 lokasi: d = Lama - Baru, two-tailed, alpha = 0.05
    # ------------------------------------------------------------------
    lama2 = np.array([110, 120, 135, 101, 80, 95, 70, 130, 115, 120], dtype=float)
    baru2 = np.array([105, 115, 140, 110, 90, 80, 75, 125, 110, 125], dtype=float)
    d2 = lama2 - baru2  # [5, 5, -5, -9, -10, 15, -5, 5, 5, -5]
    n2 = len(d2)
    df2 = n2 - 1  # 9
    dbar2 = float(np.mean(d2))  # 0.1
    sd2 = float(np.std(d2, ddof=1))  # sqrt(580.9 / 9) = 8.0339557...
    se2 = sd2 / math.sqrt(n2)
    t2 = dbar2 / se2  # 0.03936...
    tcrit2 = float(stats.t.ppf(0.975, df2))  # 2.262157
    pval2 = float(2.0 * stats.t.sf(abs(t2), df2))
    assert n2 == 10 and df2 == 9
    assert abs(dbar2 - 0.1) < 1e-12
    assert abs(sd2 - 8.033955715862793) < 1e-9
    assert abs(t2) < tcrit2
    results["ex-msp-10-03-002"] = f"{t2:.3f}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang): Pendugaan parameter.ppt slide 27-28
    # Program diet 3 bulan (n = 10): D = Sebelum (X1) - Sesudah (X2), SK 95%
    # ------------------------------------------------------------------
    sebelum3 = np.array([90, 89, 92, 90, 91, 92, 91, 93, 92, 91], dtype=float)
    sesudah3 = np.array([85, 86, 87, 86, 87, 85, 85, 87, 86, 86], dtype=float)
    d3 = sebelum3 - sesudah3  # [5, 3, 5, 4, 4, 7, 6, 6, 6, 5]
    n3 = len(d3)
    df3 = n3 - 1  # 9
    dbar3 = float(np.mean(d3))  # 5.1
    sd3 = float(np.std(d3, ddof=1))  # sqrt(12.9 / 9) = 1.197218999...
    se3 = sd3 / math.sqrt(n3)
    tcrit3 = float(stats.t.ppf(0.975, df3))  # 2.262157
    me3 = tcrit3 * se3  # 0.856436...
    ci3_lo = dbar3 - me3  # 4.24356...
    ci3_hi = dbar3 + me3  # 5.95644...
    t3 = dbar3 / se3  # 13.4709...
    pval3 = float(2.0 * stats.t.sf(abs(t3), df3))
    assert n3 == 10 and df3 == 9
    assert abs(dbar3 - 5.1) < 1e-12
    assert abs(ci3_lo - 4.2436) < 1e-3 and abs(ci3_hi - 5.9564) < 1e-3
    results["ex-msp-10-03-003"] = f"{dbar3:.1f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian): UAS MSP 2025.xlsx Sheet Soal 1 — Soal 1b & 1c
    # Wanita Bukan Perokok (ID 1-10, n = 10), D = Akhir - Awal
    # 1b: right-tailed H1: mu_D > 0 at alpha = 0.05
    # 1c: 95% two-sided CI for mu_D
    # ------------------------------------------------------------------
    bp_awal = np.array([26.5, 33.8, 27.6, 24.4, 25.6, 32.3, 31.9, 27.0, 31.2, 36.3])
    bp_akhir = np.array([29.3, 32.9, 25.5, 28.3, 27.3, 37.1, 35.4, 28.8, 30.4, 37.1])
    d4 = bp_akhir - bp_awal  # [2.8, -0.9, -2.1, 3.9, 1.7, 4.8, 3.5, 1.8, -0.8, 0.8]
    n4 = len(d4)
    df4 = n4 - 1  # 9
    dbar4 = float(np.mean(d4))  # 1.55
    vd4 = float(np.var(d4, ddof=1))  # 46.945 / 9 = 5.216111...
    sd4 = math.sqrt(vd4)  # 2.2838807...
    se4 = sd4 / math.sqrt(n4)  # 0.7222265...
    t4 = dbar4 / se4  # 2.146141...
    tcrit4_1s = float(stats.t.ppf(0.95, df4))  # 1.833113
    tcrit4_2s = float(stats.t.ppf(0.975, df4))  # 2.262157
    pval4_1s = float(stats.t.sf(t4, df4))  # 0.03022...
    pval4_2s = float(2.0 * stats.t.sf(abs(t4), df4))  # 0.06043...
    me4 = tcrit4_2s * se4  # 1.63379...
    ci4_lo = dbar4 - me4  # -0.08379...
    ci4_hi = dbar4 + me4  # 3.18379...
    assert n4 == 10 and df4 == 9
    assert abs(dbar4 - 1.55) < 1e-12
    assert tcrit4_1s < t4 < tcrit4_2s  # Reject in 1b (one-sided), 0 inside 1c (95% two-sided CI)!
    assert ci4_lo < 0 < ci4_hi
    results["ex-msp-10-03-004"] = f"{t4:.4f}"

    # ------------------------------------------------------------------
    # Bagian II (latihan blueprint): kalibrasi mesin pengisi
    # n = 16 pasang, Dbar = 1.2, SD = 2.0, dua sisi alpha = 0.05, db = 15
    # ------------------------------------------------------------------
    b2_se = 2.0 / math.sqrt(16)  # 0.5
    b2_t = 1.2 / b2_se  # 2.40
    b2_tcrit = float(stats.t.ppf(0.975, 15))  # 2.1314495
    b2_pval = float(2.0 * stats.t.sf(abs(b2_t), 15))  # 0.02982...
    b2_lo = 1.2 - b2_tcrit * b2_se  # 0.13427...
    b2_hi = 1.2 + b2_tcrit * b2_se  # 2.26572...
    assert abs(b2_t - 2.40) < 1e-12 and b2_t > b2_tcrit
    assert abs(b2_lo - 0.13427522722033847) < 1e-9
    results["ex-msp-10-03-006"] = f"{b2_t:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 10.3 (auto-verifiable)
    # ------------------------------------------------------------------
    # msp-10-03-003 (isian): n = 16 pasang, dbar = 4.5, sd = 6.0 -> t_hit = 3.00
    q3_se = 6.0 / math.sqrt(16)
    q3_t = 4.5 / q3_se
    assert abs(q3_t - 3.0) < 1e-12
    results["msp-10-03-003"] = f"{q3_t:.2f}"

    # msp-10-03-004 (pg): uji t berpasangan ekor kiri alpha = 0.05
    # n = 9 pasang, dbar = -3.6, sd = 4.5, db = 8, t_0.05;8 = 1.8595
    q4_se = 4.5 / math.sqrt(9)
    q4_t = -3.6 / q4_se  # -2.40
    q4_tcrit = float(stats.t.ppf(0.95, 8))
    assert abs(q4_t - (-2.40)) < 1e-12 and q4_t < -q4_tcrit
    results["msp-10-03-004"] = f"{q4_t:.2f}"

    # msp-10-03-005 (isian): batas bawah SK 95% bagi mu_D
    # n = 25 pasang, dbar = 8.40, sd = 5.00, db = 24, t_0.025;24 = 2.0639
    q5_se = 5.0 / math.sqrt(25)  # 1.00
    q5_tcrit = float(stats.t.ppf(0.975, 24))  # 2.06389856
    q5_lo = 8.40 - q5_tcrit * q5_se  # 6.3361 -> 6.34
    q5_hi = 8.40 + q5_tcrit * q5_se  # 10.4639
    assert abs(q5_lo - 6.33610144) < 1e-6
    results["msp-10-03-005"] = f"{q5_lo:.2f}"

    return {
        "verify_map": results,
        "details": {
            "ex1_komplain": {
                "d": [int(x) for x in d1],
                "n": n1, "df": df1, "dbar": dbar1, "ss": float(np.sum((d1 - dbar1) ** 2)),
                "var": float(np.var(d1, ddof=1)), "sd": sd1, "se": se1,
                "t_exact": t1_exact, "t_slide_sd": t1_slide_sd,
                "tcrit": tcrit1, "pval": pval1, "ci99": [ci1_lo, ci1_hi],
            },
            "ex2_curah_hujan": {
                "d": [int(x) for x in d2],
                "n": n2, "df": df2, "dbar": dbar2, "ss": float(np.sum((d2 - dbar2) ** 2)),
                "var": float(np.var(d2, ddof=1)), "sd": sd2, "se": se2,
                "t": t2, "tcrit": tcrit2, "pval": pval2,
            },
            "ex3_diet": {
                "d": [int(x) for x in d3],
                "n": n3, "df": df3, "dbar": dbar3, "ss": float(np.sum((d3 - dbar3) ** 2)),
                "var": float(np.var(d3, ddof=1)), "sd": sd3, "se": se3,
                "tcrit": tcrit3, "me": me3, "ci95": [ci3_lo, ci3_hi],
                "t": t3, "pval": pval3,
            },
            "ex4_uas_1bc": {
                "d": [round(float(x), 2) for x in d4],
                "n": n4, "df": df4, "dbar": dbar4, "ss": float(np.sum((d4 - dbar4) ** 2)),
                "var": vd4, "sd": sd4, "se": se4,
                "t": t4, "tcrit_1s": tcrit4_1s, "tcrit_2s": tcrit4_2s,
                "pval_1s": pval4_1s, "pval_2s": pval4_2s,
                "me": me4, "ci95": [ci4_lo, ci4_hi],
            },
            "q3": {"se": q3_se, "t": q3_t},
            "q4": {"se": q4_se, "t": q4_t, "tcrit_8": q4_tcrit},
            "q5": {"se": q5_se, "tcrit_24": q5_tcrit, "ci95": [q5_lo, q5_hi]},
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
    # Chart 1: Contoh 1 (Komplain, two-tailed df=4 alpha=0.01) &
    #          Contoh 2 (Curah Hujan UNPAD, two-tailed df=9 alpha=0.05)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.14}, constrained_layout=True
    )

    # Panel A: Contoh 1 Pelatihan Customer Service
    ex1 = details["ex1_komplain"]
    df1 = ex1["df"]
    tc1 = ex1["tcrit"]
    th1 = ex1["t_exact"]
    th1_s = f"{abs(th1):.2f}".replace(".", "{,}")
    tc1_s = f"{tc1:.3f}".replace(".", "{,}")

    x1 = np.linspace(-6.5, 6.5, 900)
    y1 = stats.t.pdf(x1, df1)
    yc1 = float(stats.t.pdf(tc1, df1))
    yh1 = float(stats.t.pdf(th1, df1))
    ax1.set_facecolor(paper)
    ax1.plot(x1, y1, color=ink, lw=2.0)
    ax1.fill_between(x1[x1 <= -tc1], 0, y1[x1 <= -tc1], color=crimson, alpha=0.30)
    ax1.fill_between(x1[x1 >= tc1], 0, y1[x1 >= tc1], color=crimson, alpha=0.30)
    ax1.plot([-tc1, -tc1], [0, yc1 + 0.035], color=crimson, lw=1.25, ls="--", zorder=3)
    ax1.plot([tc1, tc1], [0, yc1 + 0.035], color=crimson, lw=1.25, ls="--", zorder=3)
    ax1.plot([th1, th1], [0, yh1], color=blue, lw=2.1, zorder=4)
    ax1.scatter([th1], [0], color=blue, s=22, clip_on=False, zorder=5)

    ax1.text(0.65, 0.16, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}99)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax1.annotate(
        f"$t_{{\\mathrm{{hit}}}} = -{th1_s}$\n(jauh di dalam daerah terima)",
        xy=(th1, yh1 + 0.008),
        xytext=(-3.30, 0.32),
        ha="center",
        fontsize=8.0,
        fontweight="bold",
        color=blue,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#eff6ff", "ec": blue, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax1.text(-5.55, 0.075, "Tolak $H_0$\n($\\alpha/2=0{,}005$)", ha="center", fontsize=7.3, color=crimson, fontweight="bold")
    ax1.text(5.55, 0.075, "Tolak $H_0$\n($\\alpha/2=0{,}005$)", ha="center", fontsize=7.3, color=crimson, fontweight="bold")
    ax1.set_xticks([-tc1, th1, 0, tc1])
    ax1.set_xticklabels([f"$-{tc1_s}$", f"$-{th1_s}$", "$0$", f"$+{tc1_s}$"], fontsize=8.0)
    ax1.set_title("Contoh 1: Komplain Pelatihan (Dua Sisi, $\\mathrm{db}=4$)\nKeputusan: Gagal Tolak $H_0$ ($\\alpha=0{,}01$)", fontsize=9.4, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji $t$", color=ink, labelpad=4)
    ax1.set_xlim(-6.75, 6.75)
    ax1.set_ylim(0, 0.43)
    ax1.set_yticks([])
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)

    # Panel B: Contoh 2 UNPAD Curah Hujan (df=9, two-tailed alpha=0.05)
    ex2 = details["ex2_curah_hujan"]
    df2 = ex2["df"]
    tc2 = ex2["tcrit"]
    th2 = ex2["t"]
    th2_s = f"{th2:.3f}".replace(".", "{,}")
    tc2_s = f"{tc2:.3f}".replace(".", "{,}")

    x2 = np.linspace(-4.2, 4.2, 800)
    y2 = stats.t.pdf(x2, df2)
    yc2 = float(stats.t.pdf(tc2, df2))
    ax2.set_facecolor(paper)
    ax2.plot(x2, y2, color=ink, lw=2.0)
    ax2.fill_between(x2[x2 <= -tc2], 0, y2[x2 <= -tc2], color=crimson, alpha=0.28)
    ax2.fill_between(x2[x2 >= tc2], 0, y2[x2 >= tc2], color=crimson, alpha=0.28)
    ax2.plot([-tc2, -tc2], [0, yc2], color=crimson, lw=1.25, ls="--", zorder=3)
    ax2.plot([tc2, tc2], [0, yc2], color=crimson, lw=1.25, ls="--", zorder=3)
    ax2.plot([th2, th2], [0, 0.25], color=blue, lw=2.1, zorder=4)
    ax2.scatter([th2], [0], color=blue, s=22, clip_on=False, zorder=5)

    ax2.text(0.0, 0.135, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax2.annotate(
        f"$t_{{\\mathrm{{hit}}}} = +{th2_s}$\n(hampir tepat di $0$)",
        xy=(th2 + 0.03, 0.255),
        xytext=(2.15, 0.34),
        ha="center",
        fontsize=8.0,
        fontweight="bold",
        color=blue,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#eff6ff", "ec": blue, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax2.text(-3.25, 0.085, "Tolak $H_0$\n($\\alpha/2=0{,}025$)", ha="center", fontsize=7.5, color=crimson, fontweight="bold")
    ax2.text(3.25, 0.085, "Tolak $H_0$\n($\\alpha/2=0{,}025$)", ha="center", fontsize=7.5, color=crimson, fontweight="bold")
    # Omit th2 from x-ticks because +0.039 is within 0.04 of 0
    ax2.set_xticks([-tc2, 0, tc2])
    ax2.set_xticklabels([f"$-{tc2_s}$", "$0$", f"$+{tc2_s}$"], fontsize=8.1)
    ax2.set_title("Contoh 2: Alat Curah Hujan UNPAD (Dua Sisi, $\\mathrm{db}=9$)\nKeputusan: Gagal Tolak $H_0$ ($\\alpha=0{,}05$)", fontsize=9.4, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $t$", color=ink, labelpad=4)
    ax2.set_xlim(-4.35, 4.35)
    ax2.set_ylim(0, 0.43)
    ax2.set_yticks([])
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.savefig(out_dir / "uji-t-berpasangan-komplain-curah-hujan.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: Contoh 3 (SK 95% Program Diet) & Contoh 4 (UAS MSP 2025 Soal 1b vs 1c)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.16}, constrained_layout=True
    )

    # Panel A: Contoh 3 Program Diet — SK 95% bagi mu_D (db = 9)
    ex3 = details["ex3_diet"]
    lo3, hi3 = ex3["ci95"]
    dbar3 = ex3["dbar"]
    lo3_s = f"{lo3:.3f}".replace(".", "{,}")
    hi3_s = f"{hi3:.3f}".replace(".", "{,}")
    dbar3_s = f"{dbar3:.1f}".replace(".", "{,}")

    ax1.set_facecolor(paper)
    ax1.axvline(0, color=crimson, lw=1.6, ls="--", zorder=2)
    ax1.axvspan(-1.2, 0, color="#fff1f2", alpha=0.55, zorder=1)
    y_bar = 0.46
    ax1.hlines(y_bar, lo3, hi3, color=emerald, lw=4.5, zorder=3)
    ax1.vlines([lo3, hi3], y_bar - 0.06, y_bar + 0.06, color=emerald, lw=2.2, zorder=4)
    ax1.scatter([dbar3], [y_bar], color=amber, edgecolor=ink, s=95, zorder=5)

    ax1.annotate(
        f"Titik duga\n$\\bar{{D}} = +{dbar3_s}$",
        xy=(dbar3, y_bar + 0.045),
        xytext=(dbar3, 0.84),
        ha="center",
        va="center",
        fontsize=8.2,
        fontweight="bold",
        color=ink,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#fef3c7", "ec": amber, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": amber, "lw": 1.2},
    )
    ax1.text(lo3 - 0.12, y_bar + 0.11, f"Batas bawah\n${lo3_s}$", ha="center", va="bottom", fontsize=7.9, color=emerald, fontweight="bold")
    ax1.text(hi3 + 0.15, y_bar + 0.11, f"Batas atas\n${hi3_s}$", ha="center", va="bottom", fontsize=7.9, color=emerald, fontweight="bold")
    ax1.annotate(
        "Patokan $H_0$: $0$\n(jauh di luar selang!)",
        xy=(0.06, 0.24),
        xytext=(2.35, 0.17),
        ha="center",
        va="center",
        fontsize=7.9,
        fontweight="bold",
        color=crimson,
        bbox={"boxstyle": "round,pad=0.28", "fc": "#fff1f2", "ec": crimson, "lw": 0.85},
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.15, "connectionstyle": "arc3,rad=-0.10"},
    )
    ax1.set_xticks([0, 1, 2, 3, 4, 5, 6, 7])
    ax1.set_xticklabels(["$0$", "$1$", "$2$", "$3$", "$4$", "$5$", "$6$", "$7$"], fontsize=8.2)
    ax1.set_xlim(-1.2, 7.2)
    ax1.set_ylim(0, 1.0)
    ax1.set_yticks([])
    ax1.set_xlabel("Rata-rata penurunan berat badan $\\mu_D = \\mu_{\\mathrm{Seb}} - \\mu_{\\mathrm{Ses}}$", color=ink, labelpad=4)
    ax1.set_title("Contoh 3: Program Diet 3 Bulan (SK 95%, $\\mathrm{db}=9$)\nSelang seluruhnya positif $\\Rightarrow$ Penurunan signifikan", fontsize=9.2, fontweight="bold", color=ink, pad=8)
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)

    # Panel B: Contoh 4 UAS MSP 2025 Soal 1b (ekor kanan) & 1c (SK 95% dua sisi)
    ex4 = details["ex4_uas_1bc"]
    df4 = ex4["df"]
    tc1s = ex4["tcrit_1s"]  # 1.8331
    tc2s = ex4["tcrit_2s"]  # 2.2622
    th4 = ex4["t"]          # 2.1461
    tc1s_s = f"{tc1s:.3f}".replace(".", "{,}")
    tc2s_s = f"{tc2s:.3f}".replace(".", "{,}")
    th4_s = f"{th4:.3f}".replace(".", "{,}")

    x4 = np.linspace(-4.0, 4.3, 850)
    y4 = stats.t.pdf(x4, df4)
    yc1s = float(stats.t.pdf(tc1s, df4))
    yc2s = float(stats.t.pdf(tc2s, df4))
    ax2.set_facecolor(paper)
    ax2.plot(x4, y4, color=ink, lw=2.0)
    # Right-tail rejection region for 1b (alpha = 0.05)
    ax2.fill_between(x4[x4 >= tc1s], 0, y4[x4 >= tc1s], color=crimson, alpha=0.25)
    ax2.plot([tc1s, tc1s], [0, yc1s + 0.04], color=crimson, lw=1.35, ls="--", zorder=3)
    ax2.plot([tc2s, tc2s], [0, yc2s + 0.14], color=amber, lw=1.35, ls=":", zorder=3)
    # Test statistic stem stopped cleanly below callouts
    ax2.plot([th4, th4], [0, 0.155], color=emerald, lw=2.2, zorder=4)
    ax2.scatter([th4], [0], color=emerald, s=22, clip_on=False, zorder=5)

    ax2.text(-0.55, 0.155, "Gagal Tolak $H_0$\n(Soal 1b: $1-\\alpha=0{,}95$)", ha="center", va="center", fontsize=8.0, color=ink)
    ax2.annotate(
        f"$t_{{\\mathrm{{hit}}}} = +{th4_s}$\n(Tolak $H_0$ di 1b!)",
        xy=(th4, 0.16),
        xytext=(2.25, 0.34),
        ha="center",
        fontsize=8.0,
        fontweight="bold",
        color=emerald,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#ecfdf5", "ec": emerald, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": emerald, "lw": 1.2, "connectionstyle": "arc3,rad=-0.12"},
    )
    ax2.annotate(
        f"Batas 1c (SK 95%)\n$t_{{0{{,}}025;9}} = +{tc2s_s}$",
        xy=(tc2s + 0.02, yc2s + 0.11),
        xytext=(3.35, 0.215),
        ha="center",
        fontsize=7.3,
        fontweight="bold",
        color=amber,
        bbox={"boxstyle": "round,pad=0.24", "fc": "#fef3c7", "ec": amber, "lw": 0.8},
        arrowprops={"arrowstyle": "->", "color": amber, "lw": 1.05, "connectionstyle": "arc3,rad=0.12"},
    )
    ax2.text(3.35, 0.068, "Tolak $H_0$ (1b)\n($\\alpha=0{,}05$)", ha="center", fontsize=7.4, color=crimson, fontweight="bold")
    # Omit th4 & tc2s from x-ticks because all three are within 0.43 units; show 0 and tc1s cleanly
    ax2.set_xticks([0, tc1s])
    ax2.set_xticklabels(["$0$", f"$+{tc1s_s}$"], fontsize=8.1)
    ax2.set_title("Contoh 4: UAS MSP 2025 Soal 1b & 1c ($\\mathrm{db}=9$)\n1b Tolak $H_0$ ($+2{,}146 > +1{,}833$); 1c SK 95% memuat $0$", fontsize=9.1, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $t$", color=ink, labelpad=4)
    ax2.set_xlim(-3.75, 4.45)
    ax2.set_ylim(0, 0.445)
    ax2.set_yticks([])
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.savefig(out_dir / "uji-t-berpasangan-diet-uas.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 10.3 paired t-test & CI and render charts.")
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
