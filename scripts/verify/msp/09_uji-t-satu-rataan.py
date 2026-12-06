"""Verification and chart generation for MSP 9.3 — Uji t satu rataan."""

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

    # ------------------------------------------------------------------
    # Contoh 1: Hotel New York (Chapter 9.pdf hlm. 39–42)
    # H0: mu = 168 vs H1: mu != 168, alpha = 0.05, n = 25, xbar = 172.50, S = 15.40
    # ------------------------------------------------------------------
    mu1, xbar1, s1, n1, alpha1 = 168.0, 172.50, 15.40, 25, 0.05
    df1 = n1 - 1
    se1 = s1 / math.sqrt(n1)
    t1 = (xbar1 - mu1) / se1
    tcrit1 = float(stats.t.ppf(1 - alpha1 / 2, df1))
    pval1 = float(2 * stats.t.sf(abs(t1), df1))
    ci1_low = xbar1 - tcrit1 * se1
    ci1_high = xbar1 + tcrit1 * se1
    assert abs(se1 - 3.08) < 1e-12
    assert abs(tcrit1 - 2.0639) < 1e-4
    assert abs(ci1_low - 166.1432) < 1e-3
    assert abs(ci1_high - 178.8568) < 1e-3
    results["ex-msp-09-03-001"] = f"{t1:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2: Perusahaan Farmasi (Pengujian Hipotesis.pptx slide 11 — Contoh Kasus 3)
    # H0: mu = 5.7 vs H1: mu != 5.7, alpha = 0.05, n = 18
    # ------------------------------------------------------------------
    data2 = np.array([5, 6, 8, 4, 7, 5, 6, 7, 4, 6, 7, 7, 5, 6, 7, 5, 6, 7], dtype=float)
    mu2, alpha2 = 5.7, 0.05
    n2 = len(data2)
    df2 = n2 - 1
    sum2 = float(np.sum(data2))
    xbar2 = float(np.mean(data2))
    ss2 = float(np.sum((data2 - xbar2) ** 2))
    s2 = float(np.std(data2, ddof=1))
    se2 = s2 / math.sqrt(n2)
    t2 = (xbar2 - mu2) / se2
    tcrit2 = float(stats.t.ppf(1 - alpha2 / 2, df2))
    pval2 = float(2 * stats.t.sf(abs(t2), df2))
    assert n2 == 18 and sum2 == 108.0 and xbar2 == 6.0 and abs(ss2 - 22.0) < 1e-12
    results["ex-msp-09-03-002"] = f"{t2:.4f}"

    # ------------------------------------------------------------------
    # Contoh 3: UAS MSP 2025 No. 1a — BMI Awal Wanita Bukan Perokok (UAS MSP 2025.xlsx)
    # H0: mu <= 25 vs H1: mu > 25, alpha = 0.05, n = 10
    # ------------------------------------------------------------------
    data3 = np.array([26.5, 33.8, 27.6, 24.4, 25.6, 32.3, 31.9, 27.0, 31.2, 36.3], dtype=float)
    mu3, alpha3 = 25.0, 0.05
    n3 = len(data3)
    df3 = n3 - 1
    sum3 = float(np.sum(data3))
    xbar3 = float(np.mean(data3))
    ss3 = float(np.sum((data3 - xbar3) ** 2))
    s3 = float(np.std(data3, ddof=1))
    se3 = s3 / math.sqrt(n3)
    t3 = (xbar3 - mu3) / se3
    tcrit3 = float(stats.t.ppf(1 - alpha3, df3))
    pval3 = float(stats.t.sf(t3, df3))
    assert n3 == 10 and abs(sum3 - 296.6) < 1e-10 and abs(xbar3 - 29.66) < 1e-10
    assert t3 > tcrit3  # Tolak H0
    results["ex-msp-09-03-003"] = f"{t3:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 9.3 (5 soal auto-verifiable)
    # ------------------------------------------------------------------
    # msp-09-03-002 (isian): UNPAD Contoh Kasus 6 — Pabrik Tekstil
    # H0: mu <= 5 vs H1: mu > 5, n = 20, xbar = 5.2, S = 1.0, alpha = 0.10
    q2_t = (5.2 - 5.0) / (1.0 / math.sqrt(20))
    q2_tcrit = float(stats.t.ppf(1 - 0.10, 19))
    assert q2_t < q2_tcrit  # Gagal tolak H0
    results["msp-09-03-002"] = f"{q2_t:.4f}"

    # msp-09-03-004 (pg): Uji t ekor kiri
    # H0: mu >= 50 vs H1: mu < 50, n = 16, xbar = 47.2, S = 4.8, alpha = 0.05
    q4_se = 4.8 / math.sqrt(16)  # 1.2
    q4_t = (47.2 - 50.0) / q4_se  # -2.8 / 1.2 = -2.3333...
    q4_tcrit = float(stats.t.ppf(0.05, 15))  # -1.7531
    assert abs(q4_se - 1.2) < 1e-12 and q4_t < q4_tcrit
    results["msp-09-03-004"] = f"{q4_t:.4f}"

    # msp-09-03-005 (isian): Data mentah n = 9
    # Data: [19, 20, 20, 22, 22, 23, 23, 24, 25] -> xbar = 22, SS = 32, S = 2, t = 3.00
    q5_data = np.array([19, 20, 20, 22, 22, 23, 23, 24, 25], dtype=float)
    q5_n = len(q5_data)
    q5_xbar = float(np.mean(q5_data))
    q5_ss = float(np.sum((q5_data - q5_xbar) ** 2))
    q5_s = float(np.std(q5_data, ddof=1))
    q5_mu0 = 20.0
    q5_se = q5_s / math.sqrt(q5_n)  # 2 / 3 = 0.6667
    q5_t = (q5_xbar - q5_mu0) / q5_se  # 2 / (2/3) = 3.0 EXACT!
    q5_tcrit = float(stats.t.ppf(1 - 0.025, q5_n - 1))  # 2.3060
    assert q5_n == 9 and q5_xbar == 22.0 and q5_ss == 32.0 and q5_s == 2.0 and abs(q5_t - 3.0) < 1e-12
    results["msp-09-03-005"] = f"{q5_t:.2f}"

    # ------------------------------------------------------------------
    # Bagian II (retrofit B-13): QC berat kemasan — uji t ekor kanan
    # H0: mu <= 50 vs H1: mu > 50, n = 36, xbar = 52.4, S = 6, alpha = 0.05
    # ------------------------------------------------------------------
    se_b2 = 6.0 / math.sqrt(36)
    t_b2 = (52.4 - 50.0) / se_b2
    tcrit_b2 = float(stats.t.ppf(0.95, 35))
    pval_b2 = float(stats.t.sf(t_b2, 35))
    assert abs(se_b2 - 1.0) < 1e-12 and abs(t_b2 - 2.4) < 1e-12
    assert abs(tcrit_b2 - 1.6896) < 1e-4 and t_b2 > tcrit_b2
    results["ex-msp-09-03-005"] = f"{t_b2:.4f}"

    return {
        "verify_map": results,
        "details": {
            "ex1": {"se": se1, "t": t1, "tcrit": tcrit1, "pval": pval1, "ci": [ci1_low, ci1_high]},
            "ex2": {"n": n2, "sum": sum2, "xbar": xbar2, "ss": ss2, "s": s2, "se": se2, "t": t2, "tcrit": tcrit2, "pval": pval2},
            "ex3": {"n": n3, "sum": sum3, "xbar": xbar3, "ss": ss3, "s": s3, "se": se3, "t": t3, "tcrit": tcrit3, "pval": pval3},
            "q2": {"t": q2_t, "tcrit": q2_tcrit},
            "q4": {"se": q4_se, "t": q4_t, "tcrit": q4_tcrit},
            "q5": {"n": q5_n, "xbar": q5_xbar, "ss": q5_ss, "s": q5_s, "se": q5_se, "t": q5_t, "tcrit": q5_tcrit},
        },
    }


def render_charts() -> None:
    root = Path(__file__).resolve().parents[3]
    out_dir = root / "content" / "statistika" / "aset-berbayar" / "msp"
    out_dir.mkdir(parents=True, exist_ok=True)

    paper = "#faf8f4"
    ink = "#1e293b"
    muted = "#64748b"
    teal = "#0d9488"
    blue = "#2563eb"
    amber = "#d97706"
    crimson = "#be123c"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })

    # ------------------------------------------------------------------
    # Chart 1: Perbandingan Distribusi t (db = 4, db = 24) vs Normal Baku Z
    # ------------------------------------------------------------------
    x = np.linspace(-4.4, 4.4, 700)
    fig, ax = plt.subplots(figsize=(8.6, 4.3), facecolor=paper, constrained_layout=True)
    ax.set_facecolor(paper)

    y_z = stats.norm.pdf(x)
    y_t24 = stats.t.pdf(x, df=24)
    y_t4 = stats.t.pdf(x, df=4)

    ax.plot(x, y_z, color=ink, lw=2.2, ls="--", label="Normal baku $Z$ ($\\sigma$ diketahui) · $z_{0{,}025} = 1{,}960$")
    ax.plot(x, y_t24, color=teal, lw=2.2, label="Distribusi $t$ ($\\mathrm{db} = 24$) · $t_{24;\\,0{,}025} = 2{,}064$")
    ax.plot(x, y_t4, color=amber, lw=2.3, label="Distribusi $t$ ($\\mathrm{db} = 4$) · $t_{4;\\,0{,}025} = 2{,}776$")

    # Shade right tails cleanly (equal 2.5% tail area)
    xt_z = x[x >= 1.960]
    xt_4 = x[x >= 2.776]
    ax.fill_between(xt_z, 0, stats.norm.pdf(xt_z), color=ink, alpha=0.14)
    ax.fill_between(xt_4, 0, stats.t.pdf(xt_4, df=4), color=amber, alpha=0.28)
    ax.plot([1.960, 1.960], [0, stats.norm.pdf(1.960) + 0.055], color=ink, lw=1.1, ls=":", alpha=0.8)
    ax.plot([2.776, 2.776], [0, stats.t.pdf(2.776, df=4) + 0.065], color=amber, lw=1.3, ls=":", alpha=0.9)
    ax.text(1.960, stats.norm.pdf(1.960) + 0.065, "$1{,}960$", ha="center", va="bottom", fontsize=7.8, color=ink, fontweight="bold")
    ax.text(2.776, stats.t.pdf(2.776, df=4) + 0.075, "$2{,}776$", ha="center", va="bottom", fontsize=7.8, color=amber, fontweight="bold")

    ax.annotate(
        "Ekor $t$ lebih tebal saat\nderajat bebas kecil:\nbatas kritis geser jauh\n($2{,}776 > 1{,}960$)",
        xy=(3.20, stats.t.pdf(3.20, df=4)),
        xytext=(2.30, 0.255),
        ha="left",
        fontsize=8.3,
        color=ink,
        bbox={"boxstyle": "round,pad=0.35", "fc": "#fffbeb", "ec": amber, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": amber, "lw": 1.2, "connectionstyle": "arc3,rad=-0.15"},
    )

    ax.set_title("Mengapa Uji $t$ Memakai Nilai Kritis Lebih Lebar daripada Uji $Z$?", fontsize=11.4, fontweight="bold", color=ink, pad=10)
    ax.set_xlabel("Nilai statistik uji ($t$ atau $Z$)", color=ink, labelpad=6)
    ax.set_xlim(-4.3, 4.75)
    ax.set_ylim(0, 0.455)
    ax.set_yticks([])
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)
    ax.legend(loc="upper left", frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1", fontsize=8.2)

    fig.savefig(out_dir / "uji-t-vs-z-ekor.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: Dua Panel — Contoh 1 (Hotel NY, 2 sisi) & Contoh 3 (UAS 2025 1a, ekor kanan)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(10.6, 4.4), facecolor=paper,
        gridspec_kw={"wspace": 0.14}, constrained_layout=True
    )

    # Panel A: Contoh 1 Hotel New York (db = 24, two-tailed, tcrit = ±2.0639, t = 1.4610)
    ax1.set_facecolor(paper)
    x1 = np.linspace(-4.1, 4.1, 500)
    y1 = stats.t.pdf(x1, df=24)
    tc1 = float(stats.t.ppf(0.975, 24))
    th1 = (172.5 - 168.0) / (15.4 / 5.0)
    th1_str = f"{th1:.2f}".replace(".", "{,}")
    ax1.plot(x1, y1, color=ink, lw=2.0)
    ax1.fill_between(x1[x1 <= -tc1], 0, y1[x1 <= -tc1], color=crimson, alpha=0.28)
    ax1.fill_between(x1[x1 >= tc1], 0, y1[x1 >= tc1], color=crimson, alpha=0.28)
    ax1.plot([-tc1, -tc1], [0, 0.22], color=crimson, lw=1.2, ls="--")
    ax1.plot([tc1, tc1], [0, 0.22], color=crimson, lw=1.2, ls="--")
    ax1.plot([th1, th1], [0, stats.t.pdf(th1, df=24)], color=blue, lw=2.2)
    ax1.scatter([th1], [0.008], color=blue, s=44, zorder=5)

    ax1.text(0, 0.155, "Daerah Gagal\nTolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.4, color=ink)
    ax1.annotate(
        f"$t_{{\\mathrm{{hit}}}} = {th1_str}$\n(di dalam batas)",
        xy=(th1, stats.t.pdf(th1, df=24) + 0.008),
        xytext=(2.55, 0.30),
        ha="center",
        fontsize=8.3,
        fontweight="bold",
        color=blue,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#eff6ff", "ec": blue, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax1.text(-tc1 - 0.14, 0.075, "Tolak $H_0$\n$\\alpha/2=0{,}025$", ha="right", fontsize=7.6, color=crimson, fontweight="bold")
    ax1.text(tc1 + 0.14, 0.075, "Tolak $H_0$\n$\\alpha/2=0{,}025$", ha="left", fontsize=7.6, color=crimson, fontweight="bold")
    ax1.set_xticks([-tc1, 0, th1, tc1])
    ax1.set_xticklabels(["$-2{,}064$", "$0$", f"${th1_str}$", "$2{,}064$"], fontsize=8.0)
    ax1.set_title("Contoh 1: Hotel NY (Dua Sisi, db = 24)\nKeputusan: Gagal Tolak $H_0$", fontsize=10.0, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji $t$", color=ink, labelpad=4)
    ax1.set_xlim(-4.05, 4.05)
    ax1.set_ylim(0, 0.44)
    ax1.set_yticks([])
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)

    # Panel B: Contoh 3 UAS 2025 No. 1a (db = 9, right-tailed, tcrit = 1.8331, t = 3.7225)
    ax2.set_facecolor(paper)
    x2 = np.linspace(-4.2, 5.1, 600)
    y2 = stats.t.pdf(x2, df=9)
    tc2 = float(stats.t.ppf(0.95, 9))
    data3 = np.array([26.5, 33.8, 27.6, 24.4, 25.6, 32.3, 31.9, 27.0, 31.2, 36.3])
    th2 = float((data3.mean() - 25.0) / (data3.std(ddof=1) / math.sqrt(len(data3))))
    th2_str = f"{th2:.2f}".replace(".", "{,}")
    ax2.plot(x2, y2, color=ink, lw=2.0)
    ax2.fill_between(x2[x2 >= tc2], 0, y2[x2 >= tc2], color=crimson, alpha=0.28)
    ax2.plot([tc2, tc2], [0, 0.22], color=crimson, lw=1.2, ls="--")
    ax2.plot([th2, th2], [0, 0.14], color=crimson, lw=2.2)
    ax2.scatter([th2], [0.008], color=crimson, s=44, zorder=5)

    ax2.text(0, 0.155, "Daerah Gagal\nTolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.4, color=ink)
    ax2.annotate(
        f"$t_{{\\mathrm{{hit}}}} = {th2_str}$\n(jauh di daerah tolak)",
        xy=(th2, 0.145),
        xytext=(3.35, 0.29),
        ha="center",
        fontsize=8.3,
        fontweight="bold",
        color=crimson,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#fff1f2", "ec": crimson, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2},
    )
    ax2.text(tc2 + 0.12, 0.105, "Tolak $H_0$\n($\\alpha = 0{,}05$)", ha="left", fontsize=7.7, color=crimson, fontweight="bold")
    ax2.set_xticks([0, tc2, th2])
    ax2.set_xticklabels(["$0$", "$1{,}833$", f"${th2_str}$"], fontsize=8.0)
    ax2.set_title("Contoh 3: UAS 2025 No. 1a (Ekor Kanan, db = 9)\nKeputusan: Tolak $H_0$", fontsize=10.0, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $t$", color=ink, labelpad=4)
    ax2.set_xlim(-3.95, 5.0)
    ax2.set_ylim(0, 0.44)
    ax2.set_yticks([])
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.savefig(out_dir / "uji-t-hotel-dan-uas.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 9.3 one-sample t-test and render charts.")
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
