"""Verification and editorial chart generation for MSP 10.4 — Uji Z dan selang kepercayaan dua proporsi independen."""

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


def pooled_test(x1: int, n1: int, x2: int, n2: int) -> dict[str, float]:
    p1 = x1 / n1
    p2 = x2 / n2
    pbar = (x1 + x2) / (n1 + n2)
    se_pooled = math.sqrt(pbar * (1.0 - pbar) * (1.0 / n1 + 1.0 / n2))
    z = (p1 - p2) / se_pooled
    return {"p1": p1, "p2": p2, "pbar": pbar, "se_pooled": se_pooled, "z": z}


def unpooled_ci(p1: float, n1: int, p2: float, n2: int, zcrit: float) -> dict[str, float]:
    se_unpooled = math.sqrt(p1 * (1.0 - p1) / n1 + p2 * (1.0 - p2) / n2)
    me = zcrit * se_unpooled
    diff = p1 - p2
    return {"se_unpooled": se_unpooled, "me": me, "lo": diff - me, "hi": diff + me, "diff": diff}


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}
    z975 = float(stats.norm.ppf(0.975))  # 1.9599639845
    z95 = float(stats.norm.ppf(0.95))  # 1.6448536270

    # ------------------------------------------------------------------
    # Contoh 1 (mudah, Adaptasi): dua cabang, X1=60/100 vs X2=40/100
    # Uji dua sisi H0: pi1-pi2=0, alpha=0.05 (pooled)
    # ------------------------------------------------------------------
    ex1 = pooled_test(60, 100, 40, 100)
    ex1_ci = unpooled_ci(ex1["p1"], 100, ex1["p2"], 100, z975)
    ex1_pval2 = float(2.0 * stats.norm.sf(abs(ex1["z"])))
    assert abs(ex1["pbar"] - 0.5) < 1e-12
    assert abs(ex1["z"] - 2.8284271247461903) < 1e-9
    assert ex1["z"] > z975 and ex1_ci["lo"] > 0
    results["ex-msp-10-04-001"] = f"{ex1['z']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang, Sumber): Proposition A, Chapter 10.pdf hlm. 39-41
    # Men X1=36/72 (p1=0.50), Women X2=31/50 (p2=0.62), dua sisi alpha=0.05
    # ------------------------------------------------------------------
    ex2 = pooled_test(36, 72, 31, 50)
    ex2_ci = unpooled_ci(ex2["p1"], 72, ex2["p2"], 50, z975)
    ex2_pval2 = float(2.0 * stats.norm.sf(abs(ex2["z"])))
    assert abs(ex2["pbar"] - 67.0 / 122.0) < 1e-12
    assert abs(ex2["z"] - (-1.3100674783)) < 1e-9
    assert abs(ex2["z"]) < z975 and ex2_ci["lo"] < 0 < ex2_ci["hi"]
    results["ex-msp-10-04-002"] = f"{ex2['z']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang, Sumber): Tikus viral infection, Pendugaan slide 32-33
    # Populasi 1 = perlakuan (30/50 = 0.60), Populasi 2 = kontrol (18/50 = 0.36)
    # SK 95% unpooled untuk pi1-pi2 (perlakuan-kontrol = +0.24)
    # Slide 32 melabeli Grup 1=kontrol, Grup 2=perlakuan; jawaban slide 33
    # [0.04989, 0.43011] adalah arah perlakuan-kontrol. Keduanya dicatat.
    # ------------------------------------------------------------------
    ex3_test = pooled_test(30, 50, 18, 50)  # 1=perlakuan, 2=kontrol
    ex3_ci = unpooled_ci(0.60, 50, 0.36, 50, z975)
    ex3_ci_rev_lo = -ex3_ci["hi"]  # kontrol-perlakuan
    ex3_ci_rev_hi = -ex3_ci["lo"]
    ex3_pval2 = float(2.0 * stats.norm.sf(abs(ex3_test["z"])))
    assert abs(ex3_ci["se_unpooled"] - 0.0969948452) < 1e-9
    assert abs(ex3_ci["me"] - 0.1901064033) < 1e-9
    assert abs(ex3_ci["lo"] - 0.0498935967) < 1e-9
    assert abs(ex3_ci["hi"] - 0.4301064033) < 1e-9
    assert abs(ex3_test["pbar"] - 0.48) < 1e-12
    results["ex-msp-10-04-003"] = f"{ex3_ci['lo']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian, Adaptasi): X1=50/80 (0.625) vs X2=38/80 (0.475)
    # Uji ekor kanan pooled alpha=0.05 menolak H0, tetapi SK 95% dua sisi
    # unpooled masih memuat 0 (SE uji != SE selang + batas 1.645 vs 1.96).
    # ------------------------------------------------------------------
    ex4 = pooled_test(50, 80, 38, 80)
    ex4_ci = unpooled_ci(ex4["p1"], 80, ex4["p2"], 80, z975)
    ex4_pval1r = float(stats.norm.sf(ex4["z"]))
    ex4_pval2 = float(2.0 * stats.norm.sf(abs(ex4["z"])))
    assert abs(ex4["pbar"] - 0.55) < 1e-12
    assert abs(ex4["z"] - 1.90692518) < 1e-7
    assert z95 < ex4["z"] < z975
    assert ex4_ci["lo"] < 0 < ex4_ci["hi"]
    results["ex-msp-10-04-004"] = f"{ex4['z']:.4f}"

    # ------------------------------------------------------------------
    # Bagian II (latihan blueprint): konversi e-commerce
    # X1 = 46/200 (p1 = 0.23), X2 = 30/200 (p2 = 0.15), dua sisi alpha = 0.05
    # ------------------------------------------------------------------
    b2 = pooled_test(46, 200, 30, 200)
    b2_ci = unpooled_ci(0.23, 200, 0.15, 200, z975)
    b2_pval = float(2.0 * stats.norm.sf(abs(b2["z"])))
    assert abs(b2["z"] - 2.0392509677383273) < 1e-9
    assert abs(b2_ci["lo"] - 0.003511165) < 1e-6
    assert abs(b2_ci["hi"] - 0.156488835) < 1e-6
    results["ex-msp-10-04-006"] = f"{b2['z']:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 10.4 (auto-verifiable)
    # ------------------------------------------------------------------
    # msp-10-04-003 (isian): X1=45/75, X2=30/75 -> Z pooled = 2.45
    q3 = pooled_test(45, 75, 30, 75)
    assert abs(q3["z"] - 2.449489742783178) < 1e-9
    results["msp-10-04-003"] = f"{q3['z']:.2f}"

    # msp-10-04-004 (pg): X1=30/50, X2=20/50, ekor kanan alpha=0.05 -> Z=2.00 tolak H0
    q4 = pooled_test(30, 50, 20, 50)
    q4_se_unpooled = math.sqrt(0.6 * 0.4 / 50 + 0.4 * 0.6 / 50)
    q4_z_unpooled = (0.6 - 0.4) / q4_se_unpooled
    assert abs(q4["z"] - 2.0) < 1e-12 and q4["z"] > z95
    results["msp-10-04-004"] = f"{q4['z']:.2f}"

    # msp-10-04-005 (isian): batas bawah SK 95% unpooled, p1=0.70 (70/100), p2=0.55 (55/100)
    q5_ci = unpooled_ci(0.70, 100, 0.55, 100, z975)
    assert abs(q5_ci["lo"] - 0.01743049) < 1e-7
    results["msp-10-04-005"] = f"{q5_ci['lo']:.4f}"

    return {
        "verify_map": results,
        "details": {
            "zcrit_975": z975,
            "zcrit_95": z95,
            "ex1_adaptasi": {
                "x1": 60, "n1": 100, "x2": 40, "n2": 100,
                **ex1, "pval2": ex1_pval2, "ci95": [ex1_ci["lo"], ex1_ci["hi"]],
                "se_unpooled": ex1_ci["se_unpooled"], "me95": ex1_ci["me"],
                "checks": [60.0, 40.0, 40.0, 60.0],
            },
            "ex2_proposisi_a": {
                "x1": 36, "n1": 72, "x2": 31, "n2": 50,
                **ex2, "pval2": ex2_pval2, "ci95": [ex2_ci["lo"], ex2_ci["hi"]],
                "se_unpooled": ex2_ci["se_unpooled"], "me95": ex2_ci["me"],
                "checks": [36.0, 36.0, 31.0, 19.0],
            },
            "ex3_tikus": {
                "x_perlakuan": 30, "n_perlakuan": 50, "x_kontrol": 18, "n_kontrol": 50,
                "p_perlakuan": 0.60, "p_kontrol": 0.36,
                "pbar": ex3_test["pbar"], "se_pooled": ex3_test["se_pooled"],
                "z_pooled": ex3_test["z"], "pval2_pooled": ex3_pval2,
                "se_unpooled": ex3_ci["se_unpooled"], "me95": ex3_ci["me"],
                "ci95_perlakuan_kontrol": [ex3_ci["lo"], ex3_ci["hi"]],
                "ci95_kontrol_perlakuan": [ex3_ci_rev_lo, ex3_ci_rev_hi],
                "checks": [30.0, 20.0, 18.0, 32.0],
            },
            "ex4_ujian": {
                "x1": 50, "n1": 80, "x2": 38, "n2": 80,
                **ex4, "pval1_right": ex4_pval1r, "pval2": ex4_pval2,
                "ci95": [ex4_ci["lo"], ex4_ci["hi"]],
                "se_unpooled": ex4_ci["se_unpooled"], "me95": ex4_ci["me"],
                "checks": [50.0, 30.0, 38.0, 42.0],
            },
            "q3": {"x1": 45, "n1": 75, "x2": 30, "n2": 75, **q3},
            "q4": {"x1": 30, "n1": 50, "x2": 20, "n2": 50, **q4,
                   "se_unpooled": q4_se_unpooled, "z_unpooled": q4_z_unpooled},
            "q5": {"p1": 0.70, "n1": 100, "p2": 0.55, "n2": 100, **q5_ci},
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

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })
    z975 = details["zcrit_975"]
    z95 = details["zcrit_95"]
    z975_s = f"{z975:.3f}".replace(".", "{,}")
    z95_s = f"{z95:.3f}".replace(".", "{,}")

    # ------------------------------------------------------------------
    # Chart 1: Contoh 1 (Adaptasi, tolak H0) & Contoh 2 (Proposition A, gagal tolak)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.14}, constrained_layout=True
    )
    x = np.linspace(-4.2, 4.2, 900)
    y = stats.norm.pdf(x)
    yc = float(stats.norm.pdf(z975))

    ex1 = details["ex1_adaptasi"]
    zh1 = ex1["z"]
    zh1_s = f"{zh1:.3f}".replace(".", "{,}")
    yh1 = float(stats.norm.pdf(zh1))
    ax1.set_facecolor(paper)
    ax1.plot(x, y, color=ink, lw=2.0)
    ax1.fill_between(x[x <= -z975], 0, y[x <= -z975], color=crimson, alpha=0.28)
    ax1.fill_between(x[x >= z975], 0, y[x >= z975], color=crimson, alpha=0.28)
    ax1.plot([-z975, -z975], [0, yc], color=crimson, lw=1.25, ls="--", zorder=3)
    ax1.plot([z975, z975], [0, yc], color=crimson, lw=1.25, ls="--", zorder=3)
    ax1.plot([zh1, zh1], [0, yh1], color=emerald, lw=2.1, zorder=4)
    ax1.scatter([zh1], [0], color=emerald, s=22, clip_on=False, zorder=5)
    ax1.text(-0.55, 0.12, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax1.annotate(
        f"$Z_{{\\mathrm{{hit}}}} = +{zh1_s}$\n(Tolak $H_0$!)",
        xy=(zh1, yh1 + 0.01), xytext=(1.55, 0.33), ha="center",
        fontsize=8.0, fontweight="bold", color=emerald,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#ecfdf5", "ec": emerald, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": emerald, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax1.text(-3.15, 0.075, "Tolak $H_0$\n($\\alpha/2=0{,}025$)", ha="center", fontsize=7.5, color=crimson, fontweight="bold")
    ax1.text(3.15, 0.075, "Tolak $H_0$\n($\\alpha/2=0{,}025$)", ha="center", fontsize=7.5, color=crimson, fontweight="bold")
    ax1.set_xticks([-z975, 0, z975, zh1])
    ax1.set_xticklabels([f"$-{z975_s}$", "$0$", f"$+{z975_s}$", f"$+{zh1_s}$"], fontsize=8.0)
    ax1.set_title("Contoh 1: Dua Cabang (Dua Sisi, $\\alpha=0{,}05$)\nKeputusan: Tolak $H_0$ ($+2{,}828 > +1{,}960$)", fontsize=9.4, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji $Z$", color=ink, labelpad=4)
    ax1.set_xlim(-4.35, 4.35)
    ax1.set_ylim(0, 0.43)
    ax1.set_yticks([])
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)

    ex2 = details["ex2_proposisi_a"]
    zh2 = ex2["z"]
    zh2_s = f"{abs(zh2):.3f}".replace(".", "{,}")
    yh2 = float(stats.norm.pdf(zh2))
    ax2.set_facecolor(paper)
    ax2.plot(x, y, color=ink, lw=2.0)
    ax2.fill_between(x[x <= -z975], 0, y[x <= -z975], color=crimson, alpha=0.28)
    ax2.fill_between(x[x >= z975], 0, y[x >= z975], color=crimson, alpha=0.28)
    ax2.plot([-z975, -z975], [0, yc], color=crimson, lw=1.25, ls="--", zorder=3)
    ax2.plot([z975, z975], [0, yc], color=crimson, lw=1.25, ls="--", zorder=3)
    ax2.plot([zh2, zh2], [0, yh2], color=blue, lw=2.1, zorder=4)
    ax2.scatter([zh2], [0], color=blue, s=22, clip_on=False, zorder=5)
    ax2.text(0.55, 0.15, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax2.annotate(
        f"$Z_{{\\mathrm{{hit}}}} = -{zh2_s}$\n(di dalam daerah terima)",
        xy=(zh2, yh2 + 0.01), xytext=(-2.35, 0.33), ha="center",
        fontsize=8.0, fontweight="bold", color=blue,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#eff6ff", "ec": blue, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax2.text(-3.15, 0.075, "Tolak $H_0$\n($\\alpha/2=0{,}025$)", ha="center", fontsize=7.5, color=crimson, fontweight="bold")
    ax2.text(3.15, 0.075, "Tolak $H_0$\n($\\alpha/2=0{,}025$)", ha="center", fontsize=7.5, color=crimson, fontweight="bold")
    ax2.set_xticks([-z975, 0, z975])
    ax2.set_xticklabels([f"$-{z975_s}$", "$0$", f"$+{z975_s}$"], fontsize=8.0)
    ax2.text(zh2, -0.035, f"$-{zh2_s}$", ha="center", va="top", fontsize=8.0, color=blue, fontweight="bold")
    ax2.set_title("Contoh 2: Proposition A (Dua Sisi, $\\alpha=0{,}05$)\nKeputusan: Gagal Tolak $H_0$ ($\\left|-1{,}310\\right| \\leq 1{,}960$)", fontsize=9.4, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $Z$", color=ink, labelpad=4)
    ax2.set_xlim(-4.35, 4.35)
    ax2.set_ylim(0, 0.43)
    ax2.set_yticks([])
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.savefig(out_dir / "uji-z-dua-proporsi-dua-sisi.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: Contoh 3 (SK tikus) & Contoh 4 (ekor kanan vs SK dua sisi)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.16}, constrained_layout=True
    )
    ex3 = details["ex3_tikus"]
    lo3, hi3 = ex3["ci95_perlakuan_kontrol"]
    d3 = 0.24
    lo3_s = f"{lo3:.4f}".replace(".", "{,}")
    hi3_s = f"{hi3:.4f}".replace(".", "{,}")
    ax1.set_facecolor(paper)
    ax1.axvline(0, color=crimson, lw=1.6, ls="--", zorder=2)
    ax1.axvspan(-0.10, 0, color="#fff1f2", alpha=0.55, zorder=1)
    y_bar = 0.46
    ax1.hlines(y_bar, lo3, hi3, color=emerald, lw=4.5, zorder=3)
    ax1.vlines([lo3, hi3], y_bar - 0.06, y_bar + 0.06, color=emerald, lw=2.2, zorder=4)
    ax1.scatter([d3], [y_bar], color=amber, edgecolor=ink, s=95, zorder=5)
    ax1.annotate(
        "Titik duga\n$p_1 - p_2 = +0{,}2400$",
        xy=(d3, y_bar + 0.045), xytext=(d3, 0.84), ha="center", va="center",
        fontsize=8.2, fontweight="bold", color=ink,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#fef3c7", "ec": amber, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": amber, "lw": 1.2},
    )
    ax1.text(lo3, y_bar + 0.11, f"Batas bawah\n${lo3_s}$", ha="center", va="bottom", fontsize=7.9, color=emerald, fontweight="bold")
    ax1.text(hi3, y_bar + 0.11, f"Batas atas\n${hi3_s}$", ha="center", va="bottom", fontsize=7.9, color=emerald, fontweight="bold")
    ax1.annotate(
        "Patokan $H_0$: $0$\n(di luar selang!)",
        xy=(0.005, 0.24), xytext=(0.17, 0.17), ha="center", va="center",
        fontsize=7.9, fontweight="bold", color=crimson,
        bbox={"boxstyle": "round,pad=0.28", "fc": "#fff1f2", "ec": crimson, "lw": 0.85},
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.15, "connectionstyle": "arc3,rad=-0.10"},
    )
    ax1.set_xticks([-0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax1.set_xticklabels(["$-0{,}10$", "$0$", "$0{,}10$", "$0{,}20$", "$0{,}30$", "$0{,}40$", "$0{,}50$"], fontsize=8.0)
    ax1.set_xlim(-0.12, 0.52)
    ax1.set_ylim(0, 1.0)
    ax1.set_yticks([])
    ax1.set_xlabel("Selisih proporsi hidup $\\pi_1 - \\pi_2$ (perlakuan $-$ kontrol)", color=ink, labelpad=4)
    ax1.set_title("Contoh 3: Tikus Viral Infection (SK 95%)\nSelang seluruhnya positif, obat unggul", fontsize=9.2, fontweight="bold", color=ink, pad=8)
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)

    ex4 = details["ex4_ujian"]
    zh4 = ex4["z"]
    zh4_s = f"{zh4:.3f}".replace(".", "{,}")
    x4 = np.linspace(-3.6, 4.2, 900)
    y4 = stats.norm.pdf(x4)
    yc95 = float(stats.norm.pdf(z95))
    yc975 = float(stats.norm.pdf(z975))
    ax2.set_facecolor(paper)
    ax2.plot(x4, y4, color=ink, lw=2.0)
    ax2.fill_between(x4[x4 >= z95], 0, y4[x4 >= z95], color=crimson, alpha=0.25)
    ax2.plot([z95, z95], [0, yc95 + 0.04], color=crimson, lw=1.35, ls="--", zorder=3)
    ax2.plot([z975, z975], [0, 0.30], color=amber, lw=1.35, ls=":", zorder=3)
    ax2.plot([zh4, zh4], [0, 0.155], color=emerald, lw=2.2, zorder=4)
    ax2.scatter([zh4], [0], color=emerald, s=22, clip_on=False, zorder=5)
    ax2.text(-1.15, 0.11, "Gagal Tolak $H_0$\n(ekor kanan $1-\\alpha=0{,}95$)", ha="center", va="center", fontsize=8.0, color=ink)
    ax2.annotate(
        f"$Z_{{\\mathrm{{hit}}}} = +{zh4_s}$\n(Tolak $H_0$ satu sisi!)",
        xy=(zh4, 0.16), xytext=(1.95, 0.34), ha="center",
        fontsize=8.0, fontweight="bold", color=emerald,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#ecfdf5", "ec": emerald, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": emerald, "lw": 1.2, "connectionstyle": "arc3,rad=-0.12"},
    )
    ax2.annotate(
        f"Batas SK 95% dua sisi\n$Z_{{0{{,}}025}} = +{z975_s}$",
        xy=(z975 + 0.02, yc975 + 0.11), xytext=(3.15, 0.215), ha="center",
        fontsize=7.3, fontweight="bold", color=amber,
        bbox={"boxstyle": "round,pad=0.24", "fc": "#fef3c7", "ec": amber, "lw": 0.8},
        arrowprops={"arrowstyle": "->", "color": amber, "lw": 1.05, "connectionstyle": "arc3,rad=0.12"},
    )
    ax2.text(3.15, 0.068, "Tolak $H_0$ (satu sisi)\n($\\alpha=0{,}05$)", ha="center", fontsize=7.4, color=crimson, fontweight="bold")
    ax2.set_xticks([0, z95])
    ax2.set_xticklabels(["$0$", f"$+{z95_s}$"], fontsize=8.1)
    ax2.set_title("Contoh 4: Ujian Ekor Kanan vs SK 95%\nSatu sisi Tolak ($+1{,}907 > +1{,}645$); SK memuat $0$", fontsize=9.1, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $Z$", color=ink, labelpad=4)
    ax2.set_xlim(-3.6, 4.2)
    ax2.set_ylim(0, 0.445)
    ax2.set_yticks([])
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.savefig(out_dir / "sk-dua-proporsi-tikus-ujian.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 10.4 two-proportion Z-test & CI and render charts.")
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
