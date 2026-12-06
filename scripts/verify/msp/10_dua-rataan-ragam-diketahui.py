"""Verification and editorial chart generation for MSP 10.1 — Uji Z dua rataan (ragam populasi diketahui)."""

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

    # Contoh 1 (mudah): Pengujian Hipotesis.pptx slide 23 (Contoh Kasus 1 UNPAD)
    # n1 = 35, sigma1 = 5.2, xbar1 = 81; n2 = 36, sigma2 = 3.4, xbar2 = 76; alpha = 0.05 (dua sisi)
    n1_1, s1_1, xb1_1 = 35, 5.2, 81.0
    n2_1, s2_1, xb2_1 = 36, 3.4, 76.0
    var1_1 = (s1_1 ** 2) / n1_1
    var2_1 = (s2_1 ** 2) / n2_1
    se1 = math.sqrt(var1_1 + var2_1)
    z1 = (xb1_1 - xb2_1) / se1
    pval1 = float(2 * stats.norm.sf(abs(z1)))
    zcrit_95 = 1.96
    ci1_lo = (xb1_1 - xb2_1) - zcrit_95 * se1
    ci1_hi = (xb1_1 - xb2_1) + zcrit_95 * se1
    assert abs(z1) > zcrit_95
    assert ci1_lo > 0 and ci1_hi > 0
    results["ex-msp-10-01-001"] = f"{z1:.4f}"

    # Contoh 2 (sedang): Rute pengiriman (adaptasi uji ekor kiri Chapter 10.pdf hlm. 10-11)
    # n1 = 36, xbar1 = 42.5, sigma1 = 3.6; n2 = 64, xbar2 = 44.4, sigma2 = 6.4; H1: mu1 < mu2, alpha = 0.05
    n1_2, s1_2, xb1_2 = 36, 3.6, 42.5
    n2_2, s2_2, xb2_2 = 64, 6.4, 44.4
    var1_2 = (s1_2 ** 2) / n1_2
    var2_2 = (s2_2 ** 2) / n2_2
    se2 = math.sqrt(var1_2 + var2_2)
    z2 = (xb1_2 - xb2_2) / se2
    pval2 = float(stats.norm.cdf(z2))
    # Table 0-z convention: A(1.90) = 0.4713 -> 0.5000 - 0.4713 = 0.0287
    pval2_table = 0.5000 - 0.4713
    assert abs(se2 - 1.0) < 1e-12
    assert abs(z2 - (-1.90)) < 1e-12
    assert z2 < -1.645
    results["ex-msp-10-01-002"] = f"{z2:.2f}"

    # Contoh 3 (ujian): Selisih tak-nol d0 = 5 jam (uji ekor kanan, alpha = 0.01)
    # n1 = 40, xbar1 = 58.4, sigma1 = 4.0; n2 = 50, xbar2 = 51.6, sigma2 = 4.5
    # H0: mu1 - mu2 <= 5 vs H1: mu1 - mu2 > 5, alpha = 0.01 (z_0.01 = 2.3263)
    n1_3, s1_3, xb1_3 = 40, 4.0, 58.4
    n2_3, s2_3, xb2_3 = 50, 4.5, 51.6
    d0_3 = 5.0
    var1_3 = (s1_3 ** 2) / n1_3
    var2_3 = (s2_3 ** 2) / n2_3
    se3 = math.sqrt(var1_3 + var2_3)
    z3 = ((xb1_3 - xb2_3) - d0_3) / se3
    pval3 = float(stats.norm.sf(z3))
    zcrit_01 = float(stats.norm.ppf(0.99))
    assert z3 < zcrit_01
    results["ex-msp-10-01-003"] = f"{z3:.4f}"

    # Bank Soal MSP 10.1 (auto-verifiable)
    # msp-10-01-003 (isian): hitung galat baku sigma1=6, n1=25, sigma2=8, n2=25 -> sqrt(1.44 + 2.56) = 2.00
    q3_se = math.sqrt((6.0 ** 2) / 25 + (8.0 ** 2) / 25)
    assert abs(q3_se - 2.0) < 1e-12
    results["msp-10-01-003"] = f"{q3_se:.2f}"

    # msp-10-01-004 (pg): uji ekor kanan alpha=0.05, xbar1=78.5, xbar2=74.0, sigma1=6, n1=25, sigma2=8, n2=25
    q4_se = math.sqrt((6.0 ** 2) / 25 + (8.0 ** 2) / 25)
    q4_z = (78.5 - 74.0) / q4_se
    assert abs(q4_z - 2.25) < 1e-12 and q4_z > 1.645
    results["msp-10-01-004"] = f"{q4_z:.2f}"

    # msp-10-01-005 (isian): klaim selisih tak-nol d0=4, xbar1=91.5, xbar2=85.0, sigma1=5, n1=50, sigma2=5, n2=50
    q5_se = math.sqrt((5.0 ** 2) / 50 + (5.0 ** 2) / 50)
    q5_z = ((91.5 - 85.0) - 4.0) / q5_se
    assert abs(q5_se - 1.0) < 1e-12 and abs(q5_z - 2.50) < 1e-12
    results["msp-10-01-005"] = f"{q5_z:.2f}"

    # Bagian II (retrofit B-13): dua gudang — uji Z dua rataan dua sisi
    # n1 = n2 = 100, sigma1 = sigma2 = 10, xbar1 = 205, xbar2 = 200, alpha = 0.05
    se_b2 = math.sqrt((10.0 ** 2) / 100 + (10.0 ** 2) / 100)
    z_b2 = (205.0 - 200.0) / se_b2
    pval_b2 = float(2 * stats.norm.sf(abs(z_b2)))
    assert abs(se_b2 - math.sqrt(2)) < 1e-12 and abs(z_b2) > 1.96
    results["ex-msp-10-01-005"] = f"{z_b2:.4f}"

    return {
        "verify_map": results,
        "details": {
            "ex1": {
                "var1_n1": var1_1,
                "var2_n2": var2_1,
                "sum_var": var1_1 + var2_1,
                "se": se1,
                "diff": xb1_1 - xb2_1,
                "z": z1,
                "pval": pval1,
                "ci95": [ci1_lo, ci1_hi],
            },
            "ex2": {
                "var1_n1": var1_2,
                "var2_n2": var2_2,
                "se": se2,
                "diff": xb1_2 - xb2_2,
                "z": z2,
                "pval": pval2,
                "pval_table": pval2_table,
            },
            "ex3": {
                "var1_n1": var1_3,
                "var2_n2": var2_3,
                "sum_var": var1_3 + var2_3,
                "se": se3,
                "diff": xb1_3 - xb2_3,
                "num": (xb1_3 - xb2_3) - d0_3,
                "z": z3,
                "zcrit_01": zcrit_01,
                "pval": pval3,
            },
            "q3": {"se": q3_se},
            "q4": {"se": q4_se, "z": q4_z},
            "q5": {"se": q5_se, "z": q5_z},
        },
    }


def render_charts() -> None:
    root = Path(__file__).resolve().parents[3]
    out_dir = root / "content" / "statistika" / "aset-berbayar" / "msp"
    out_dir.mkdir(parents=True, exist_ok=True)

    paper = "#faf8f4"
    ink = "#1e293b"
    emerald = "#0f766e"
    crimson = "#be123c"
    blue = "#2563eb"
    muted = "#64748b"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })

    # Chart 1: Three rejection-region configurations for two-sample Z test (Chapter 10.pdf hlm. 11)
    fig, axes = plt.subplots(
        1, 3, figsize=(11.4, 4.15), facecolor=paper,
        gridspec_kw={"wspace": 0.14}, constrained_layout=True
    )
    x = np.linspace(-3.6, 3.6, 500)
    y = stats.norm.pdf(x)

    panels = [
        ("Ekor Kiri ($H_1: \\mu_1 - \\mu_2 < 0$)", "left", -1.645, "Tolak $H_0$\nbila $Z_{\\mathrm{hit}} < -Z_{\\alpha}$"),
        ("Ekor Kanan ($H_1: \\mu_1 - \\mu_2 > 0$)", "right", 1.645, "Tolak $H_0$\nbila $Z_{\\mathrm{hit}} > Z_{\\alpha}$"),
        ("Dua Sisi ($H_1: \\mu_1 - \\mu_2 \\neq 0$)", "two", 1.96, "Tolak $H_0$\nbila $|Z_{\\mathrm{hit}}| > Z_{\\alpha/2}$"),
    ]

    for ax, (title, side, crit, rule) in zip(axes, panels):
        ax.set_facecolor(paper)
        ax.plot(x, y, color=ink, lw=2.0, zorder=3)
        ax.plot([0, 0], [0, stats.norm.pdf(0)], color=muted, lw=0.9, ls=":", zorder=1)
        if side == "left":
            ax.fill_between(x[x <= crit], 0, y[x <= crit], color=crimson, alpha=0.30, zorder=2)
            ax.plot([crit, crit], [0, stats.norm.pdf(crit)], color=crimson, lw=1.4, ls="--", zorder=4)
            ax.annotate(
                "$\\alpha$",
                xy=(-2.05, 0.018),
                xytext=(-2.75, 0.19),
                ha="center",
                fontsize=9.5,
                fontweight="bold",
                color=crimson,
                arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.25},
                zorder=5,
            )
            ax.set_xticks([crit, 0])
            ax.set_xticklabels(["$-Z_{\\alpha}$", "$0$"], fontsize=8.8)
            ax.text(
                0.35, 0.155, "Gagal\nTolak $H_0$", ha="center", va="center",
                fontsize=8.3, color=emerald, fontweight="bold",
                bbox={"fc": paper, "ec": "none", "pad": 2.0}, zorder=5,
            )
        elif side == "right":
            ax.fill_between(x[x >= crit], 0, y[x >= crit], color=crimson, alpha=0.30, zorder=2)
            ax.plot([crit, crit], [0, stats.norm.pdf(crit)], color=crimson, lw=1.4, ls="--", zorder=4)
            ax.annotate(
                "$\\alpha$",
                xy=(2.05, 0.018),
                xytext=(2.75, 0.19),
                ha="center",
                fontsize=9.5,
                fontweight="bold",
                color=crimson,
                arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.25},
                zorder=5,
            )
            ax.set_xticks([0, crit])
            ax.set_xticklabels(["$0$", "$Z_{\\alpha}$"], fontsize=8.8)
            ax.text(
                -0.35, 0.155, "Gagal\nTolak $H_0$", ha="center", va="center",
                fontsize=8.3, color=emerald, fontweight="bold",
                bbox={"fc": paper, "ec": "none", "pad": 2.0}, zorder=5,
            )
        else:
            ax.fill_between(x[x <= -crit], 0, y[x <= -crit], color=crimson, alpha=0.30, zorder=2)
            ax.fill_between(x[x >= crit], 0, y[x >= crit], color=crimson, alpha=0.30, zorder=2)
            ax.plot([-crit, -crit], [0, stats.norm.pdf(crit)], color=crimson, lw=1.4, ls="--", zorder=4)
            ax.plot([crit, crit], [0, stats.norm.pdf(crit)], color=crimson, lw=1.4, ls="--", zorder=4)
            ax.annotate(
                "$\\alpha/2$",
                xy=(-2.30, 0.010),
                xytext=(-2.82, 0.19),
                ha="center",
                fontsize=9.0,
                fontweight="bold",
                color=crimson,
                arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.25},
                zorder=5,
            )
            ax.annotate(
                "$\\alpha/2$",
                xy=(2.30, 0.010),
                xytext=(2.82, 0.19),
                ha="center",
                fontsize=9.0,
                fontweight="bold",
                color=crimson,
                arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.25},
                zorder=5,
            )
            ax.set_xticks([-crit, 0, crit])
            ax.set_xticklabels(["$-Z_{\\alpha/2}$", "$0$", "$Z_{\\alpha/2}$"], fontsize=8.5)
            ax.text(
                0, 0.155, "Gagal\nTolak $H_0$", ha="center", va="center",
                fontsize=8.3, color=emerald, fontweight="bold",
                bbox={"fc": paper, "ec": "none", "pad": 2.0}, zorder=5,
            )

        ax.text(
            0, 0.545, rule,
            ha="center", va="top", fontsize=8.0, color=ink,
            bbox={"boxstyle": "round,pad=0.30", "fc": "#f1f5f9", "ec": "#cbd5e1", "lw": 0.8},
            zorder=6,
        )
        ax.set_title(title, fontsize=9.4, fontweight="bold", color=ink, pad=8)
        ax.set_xlim(-3.55, 3.55)
        ax.set_ylim(0, 0.57)
        ax.set_yticks([])
        for spine in ("top", "right", "left"):
            ax.spines[spine].set_visible(False)

    fig.savefig(out_dir / "uji-z-dua-rataan-tiga-arah.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # Chart 2: Two worked cases side-by-side (Contoh 1 UNPAD vs Contoh 3 Baterai d0=5)
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(10.8, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.14}, constrained_layout=True
    )

    # Panel A: Contoh 1 UNPAD (Dua Sisi, alpha=0.05, Z_hit = +4.7824 >> +1.96)
    x1 = np.linspace(-3.6, 5.4, 700)
    y1 = stats.norm.pdf(x1)
    zc1 = 1.96
    zh1 = (81.0 - 76.0) / math.sqrt((5.2 ** 2) / 35 + (3.4 ** 2) / 36)
    zh1_s = f"{zh1:.2f}".replace(".", "{,}")

    ax1.set_facecolor(paper)
    ax1.plot(x1, y1, color=ink, lw=2.0)
    ax1.fill_between(x1[x1 <= -zc1], 0, y1[x1 <= -zc1], color=crimson, alpha=0.28)
    ax1.fill_between(x1[x1 >= zc1], 0, y1[x1 >= zc1], color=crimson, alpha=0.28)
    ax1.plot([-zc1, -zc1], [0, 0.19], color=crimson, lw=1.2, ls="--")
    ax1.plot([zc1, zc1], [0, 0.19], color=crimson, lw=1.2, ls="--")
    ax1.plot([zh1, zh1], [0, 0.135], color=crimson, lw=2.2)
    ax1.scatter([zh1], [0.008], color=crimson, s=46, zorder=5)

    ax1.text(0, 0.16, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.3, color=ink)
    ax1.annotate(
        f"$Z_{{\\mathrm{{hit}}}} = +{zh1_s}$\n(jauh di daerah tolak)",
        xy=(zh1, 0.14),
        xytext=(3.55, 0.30),
        ha="center",
        fontsize=8.2,
        fontweight="bold",
        color=crimson,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#fff1f2", "ec": crimson, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2, "connectionstyle": "arc3,rad=-0.12"},
    )
    ax1.text(-2.75, 0.08, "Tolak $H_0$\n($0{,}025$)", ha="center", fontsize=7.6, color=crimson, fontweight="bold")
    ax1.text(2.85, 0.08, "Tolak $H_0$\n($0{,}025$)", ha="center", fontsize=7.6, color=crimson, fontweight="bold")
    ax1.set_xticks([-zc1, 0, zc1, zh1])
    ax1.set_xticklabels(["$-1{,}96$", "$0$", "$1{,}96$", f"$+{zh1_s}$"], fontsize=7.9)
    ax1.set_title("Contoh 1: Kasus UNPAD (Dua Sisi, $\\alpha=0{,}05$)\nKeputusan: Tolak $H_0$", fontsize=9.8, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji $Z$", color=ink, labelpad=4)
    ax1.set_xlim(-3.55, 5.45)
    ax1.set_ylim(0, 0.445)
    ax1.set_yticks([])
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)

    # Panel B: Contoh 3 Baterai d0=5 (Ekor Kanan, alpha=0.01, Z_hit = +2.01 <= +2.33)
    x2 = np.linspace(-3.6, 4.1, 600)
    y2 = stats.norm.pdf(x2)
    zc2 = 2.3263
    zh2 = ((58.4 - 51.6) - 5.0) / math.sqrt((4.0 ** 2) / 40 + (4.5 ** 2) / 50)
    zh2_s = f"{zh2:.2f}".replace(".", "{,}")

    ax2.set_facecolor(paper)
    ax2.plot(x2, y2, color=ink, lw=2.0)
    ax2.fill_between(x2[x2 >= zc2], 0, y2[x2 >= zc2], color=crimson, alpha=0.28)
    ax2.plot([zc2, zc2], [0, 0.20], color=crimson, lw=1.2, ls="--")
    ax2.plot([zh2, zh2], [0, 0.145], color=blue, lw=2.2)
    ax2.scatter([zh2], [0.008], color=blue, s=46, zorder=5)

    ax2.text(-0.35, 0.16, "Daerah Gagal\nTolak $H_0$\n$(1-\\alpha = 0{,}99)$", ha="center", va="center", fontsize=8.3, color=ink)
    ax2.annotate(
        f"$Z_{{\\mathrm{{hit}}}} = +{zh2_s}$\n(belum melewati $2{{,}}33$)",
        xy=(zh2, 0.15),
        xytext=(2.25, 0.31),
        ha="center",
        fontsize=8.2,
        fontweight="bold",
        color=blue,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#eff6ff", "ec": blue, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax2.text(3.15, 0.085, "Tolak $H_0$\n($\\alpha=0{,}01$)", ha="center", fontsize=7.6, color=crimson, fontweight="bold")
    ax2.set_xticks([0, zc2])
    ax2.set_xticklabels(["$0$", "$2{,}33$"], fontsize=8.2)
    ax2.set_title("Contoh 3: Selisih $d_0=5$ Jam (Ekor Kanan, $\\alpha=0{,}01$)\nKeputusan: Gagal Tolak $H_0$", fontsize=9.8, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $Z$", color=ink, labelpad=4)
    ax2.set_xlim(-3.55, 4.10)
    ax2.set_ylim(0, 0.445)
    ax2.set_yticks([])
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.savefig(out_dir / "uji-z-dua-rataan-kasus.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 10.1 two-sample Z-test (known variances) and render charts.")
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
