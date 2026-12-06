"""Verification and chart generation for MSP 9.4 — Uji satu proporsi."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def verify() -> dict[str, object]:
    results: dict[str, object] = {}

    # Contoh 1: Pemasaran (Chapter 9.pdf hlm. 47–49)
    # H0: pi = 0.08 vs H1: pi != 0.08, n = 500, X = 30, alpha = 0.05
    n1, x1, pi1 = 500, 30, 0.08
    p1 = x1 / n1
    se1 = math.sqrt(pi1 * (1 - pi1) / n1)
    z1 = (p1 - pi1) / se1
    pval1 = float(2 * stats.norm.sf(abs(z1)))
    assert n1 * pi1 == 40 and n1 * (1 - pi1) == 460
    results["ex-msp-09-04-001"] = f"{z1:.4f}"

    # Contoh 2: Hepatitis B Balita Kota Bandung (Pengujian Hipotesis.pptx slide 15)
    # H0: pi >= 0.05 vs H1: pi < 0.05, n = 500, X = 30, alpha = 0.05
    n2, x2, pi2 = 500, 30, 0.05
    p2 = x2 / n2
    se2 = math.sqrt(pi2 * (1 - pi2) / n2)
    z2 = (p2 - pi2) / se2
    pval2 = float(stats.norm.cdf(z2))
    assert n2 * pi2 == 25 and n2 * (1 - pi2) == 475
    results["ex-msp-09-04-002"] = f"{z2:.4f}"

    # Contoh 3: Adaptasi pola UAS MSP 2025 No. 3 (Erythromycin, simulasi X = 76 dari n = 200, pi0 = 0.30)
    # H0: pi <= 0.30 vs H1: pi > 0.30, alpha = 0.05
    n3, x3, pi3 = 200, 76, 0.30
    p3 = x3 / n3
    se3 = math.sqrt(pi3 * (1 - pi3) / n3)
    z3 = (p3 - pi3) / se3
    pval3 = float(stats.norm.sf(z3))
    assert n3 * pi3 == 60 and n3 * (1 - pi3) == 140
    assert z3 > 1.64485
    results["ex-msp-09-04-003"] = f"{z3:.4f}"

    # Bank Soal MSP 9.4 (5 soal auto-verifiable)
    # msp-09-04-002 (isian): hitung Z_hit saat n = 400, X = 100 (p_hat = 0.25), pi0 = 0.20
    # SE0 = sqrt(0.2 * 0.8 / 400) = sqrt(0.16 / 400) = 0.4 / 20 = 0.02 EXACT!
    # Z = (0.25 - 0.20) / 0.02 = 2.50 EXACT!
    q2_se = math.sqrt(0.20 * 0.80 / 400)
    q2_z = (0.25 - 0.20) / q2_se
    assert abs(q2_se - 0.02) < 1e-12 and abs(q2_z - 2.5) < 1e-12
    results["msp-09-04-002"] = f"{q2_z:.2f}"

    # msp-09-04-004 (pg): uji ekor kiri n = 100, X = 40 (p_hat = 0.40), pi0 = 0.50, alpha = 0.05
    # SE0 = sqrt(0.5 * 0.5 / 100) = 0.5 / 10 = 0.05 EXACT!
    # Z = (0.40 - 0.50) / 0.05 = -2.00 EXACT! (< -1.645 -> Tolak H0)
    q4_se = math.sqrt(0.50 * 0.50 / 100)
    q4_z = (0.40 - 0.50) / q4_se
    assert abs(q4_se - 0.05) < 1e-12 and abs(q4_z + 2.0) < 1e-12
    results["msp-09-04-004"] = f"{q4_z:.2f}"

    # msp-09-04-005 (isian): hitung p-value uji dua sisi untuk Z = -1.65 memakai tabel 0-z A(1.65) = 0.4505
    # p-value = 2 * (0.5000 - 0.4505) = 2 * 0.0495 = 0.0990
    q5_pval = 2 * (0.5000 - 0.4505)
    assert abs(q5_pval - 0.0990) < 1e-12
    results["msp-09-04-005"] = f"{q5_pval:.4f}"

    # Bagian II (retrofit B-13): QC e-commerce — uji Z satu proporsi ekor kanan
    # H0: pi <= 0.04 vs H1: pi > 0.04, n = 600, X = 36, alpha = 0.05
    n_b2, x_b2, pi_b2 = 600, 36, 0.04
    p_b2 = x_b2 / n_b2
    se_b2 = math.sqrt(pi_b2 * (1 - pi_b2) / n_b2)
    z_b2 = (p_b2 - pi_b2) / se_b2
    pval_b2 = float(stats.norm.sf(z_b2))
    assert n_b2 * pi_b2 == 24 and n_b2 * (1 - pi_b2) == 576
    assert abs(se_b2 - 0.008) < 1e-12 and abs(z_b2 - 2.5) < 1e-12 and z_b2 > 1.64485
    results["ex-msp-09-04-005"] = f"{z_b2:.4f}"

    return {
        "verify_map": results,
        "details": {
            "ex1": {"p": p1, "se": se1, "z": z1, "pval": pval1},
            "ex2": {"p": p2, "se": se2, "z": z2, "pval": pval2},
            "ex3": {"p": p3, "se": se3, "z": z3, "pval": pval3},
            "q2": {"se": q2_se, "z": q2_z},
            "q4": {"se": q4_se, "z": q4_z},
            "q5": {"pval": q5_pval},
        },
    }


def render_charts() -> None:
    root = Path(__file__).resolve().parents[3]
    out_dir = root / "content" / "statistika" / "aset-berbayar" / "msp"
    out_dir.mkdir(parents=True, exist_ok=True)

    paper = "#faf8f4"
    ink = "#1e293b"
    blue = "#2563eb"
    crimson = "#be123c"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(10.6, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.14}, constrained_layout=True
    )

    x = np.linspace(-3.9, 3.9, 600)
    y = stats.norm.pdf(x)

    # Panel A: Contoh 1 Pemasaran (dua sisi, Z = -1.648, batas ±1.96)
    ax1.set_facecolor(paper)
    zc1 = 1.96
    zh1 = (0.06 - 0.08) / math.sqrt(0.08 * 0.92 / 500)
    zh1_s = f"{zh1:.2f}".replace(".", "{,}")
    ax1.plot(x, y, color=ink, lw=2.0)
    ax1.fill_between(x[x <= -zc1], 0, y[x <= -zc1], color=crimson, alpha=0.28)
    ax1.fill_between(x[x >= zc1], 0, y[x >= zc1], color=crimson, alpha=0.28)
    ax1.plot([-zc1, -zc1], [0, 0.21], color=crimson, lw=1.2, ls="--")
    ax1.plot([zc1, zc1], [0, 0.21], color=crimson, lw=1.2, ls="--")
    ax1.plot([zh1, zh1], [0, stats.norm.pdf(zh1)], color=blue, lw=2.2)
    ax1.scatter([zh1], [0.008], color=blue, s=44, zorder=5)

    ax1.text(0, 0.16, "Daerah Gagal\nTolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.3, color=ink)
    ax1.annotate(
        f"$Z_{{\\mathrm{{hit}}}} = {zh1_s}$\n(di dalam batas)",
        xy=(zh1, stats.norm.pdf(zh1) + 0.008),
        xytext=(-2.55, 0.305),
        ha="center",
        fontsize=8.2,
        fontweight="bold",
        color=blue,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#eff6ff", "ec": blue, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.2, "connectionstyle": "arc3,rad=-0.14"},
    )
    ax1.text(-zc1 - 0.12, 0.075, "Tolak $H_0$\n($\\alpha/2=0{,}025$)", ha="right", fontsize=7.5, color=crimson, fontweight="bold")
    ax1.text(zc1 + 0.12, 0.075, "Tolak $H_0$\n($\\alpha/2=0{,}025$)", ha="left", fontsize=7.5, color=crimson, fontweight="bold")
    ax1.set_xticks([-zc1, 0, zc1])
    ax1.set_xticklabels(["$-1{,}96$", "$0$", "$1{,}96$"], fontsize=8.0)
    ax1.set_title("Contoh 1: Respons Pemasaran (Dua Sisi)\nKeputusan: Gagal Tolak $H_0$", fontsize=10.0, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji $Z$", color=ink, labelpad=4)
    ax1.set_xlim(-3.85, 3.85)
    ax1.set_ylim(0, 0.445)
    ax1.set_yticks([])
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)

    # Panel B: Contoh 3 Pola UAS 2025 No. 3 (ekor kanan, Z = +2.47, batas 1.645)
    ax2.set_facecolor(paper)
    zc2 = 1.645
    zh2 = (0.38 - 0.30) / math.sqrt(0.30 * 0.70 / 200)
    zh2_s = f"{zh2:.2f}".replace(".", "{,}")
    ax2.plot(x, y, color=ink, lw=2.0)
    ax2.fill_between(x[x >= zc2], 0, y[x >= zc2], color=crimson, alpha=0.28)
    ax2.plot([zc2, zc2], [0, 0.21], color=crimson, lw=1.2, ls="--")
    ax2.plot([zh2, zh2], [0, 0.14], color=crimson, lw=2.2)
    ax2.scatter([zh2], [0.008], color=crimson, s=44, zorder=5)

    ax2.text(0, 0.16, "Daerah Gagal\nTolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.3, color=ink)
    ax2.annotate(
        f"$Z_{{\\mathrm{{hit}}}} = +{zh2_s}$\n(di daerah tolak)",
        xy=(zh2, 0.145),
        xytext=(2.60, 0.305),
        ha="center",
        fontsize=8.2,
        fontweight="bold",
        color=crimson,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#fff1f2", "ec": crimson, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2},
    )
    ax2.text(2.68, 0.085, "Tolak $H_0$\n($\\alpha=0{,}05$)", ha="left", fontsize=7.5, color=crimson, fontweight="bold")
    ax2.set_xticks([0, zc2, zh2])
    ax2.set_xticklabels(["$0$", "$1{,}645$", f"$+{zh2_s}$"], fontsize=7.9)
    ax2.set_title("Contoh 3: Pola UAS 2025 No. 3 (Ekor Kanan)\nKeputusan: Tolak $H_0$", fontsize=10.0, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $Z$", color=ink, labelpad=4)
    ax2.set_xlim(-3.7, 3.95)
    ax2.set_ylim(0, 0.445)
    ax2.set_yticks([])
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.savefig(out_dir / "uji-proporsi-dua-kasus.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 9.4 one-proportion Z-test and render charts.")
    parser.add_argument("--render-charts", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    out = verify()
    if args.details:
        print(json.dumps(out, indent=2))
    else:
        print(json.dumps(out["verify_map"]))
    if args.render_charts:
        render_charts()
