"""Verification and editorial chart generation for MSP 13.4.

Inferensi slope dan korelasi regresi linear sederhana, following
Chapter13 fix.ppt slide 48-59:
- t test for population slope: H0 beta1 = 0 vs H1 beta1 != 0,
  t = (b1 - beta1) / Sb1 with Sb1 = Se / sqrt(Sxx), df = n - 2
  (slide 48-51; house example t = 3.329, Sb1 = 0.03297, p = 0.01039,
  critical +-2.3060 at df 8).
- F test for significance: F = MSR/MSE with df1 = k (=1) and
  df2 = n - k - 1 (=8) (slide 52-54; house F = 11.0848,
  Significance F = 0.01039, F.05 = 5.32 from the lecturer table).
  For simple regression with the two-sided H0: beta1 = 0, F = t^2 and
  both tests give the same decision and p-value; asserted numerically.
- Confidence interval for the slope: b1 +- t_{a/2} * Sb1, df = n - 2
  (slide 55-56; house 95% CI (0.03374, 0.18580) in $1000s per square
  foot, i.e. $33.74 to $185.80 per square foot; CI excludes 0).
- t test for correlation: H0 rho = 0 vs H1 rho != 0,
  t = r*sqrt(n-2)/sqrt(1-r^2), df = n - 2 (slide 57-59; house r = 0.76211
  gives the same t = 3.329 and rejects H0). For simple regression this
  t equals the slope t; asserted numerically.

House data and units identical to 13.1-13.3: Y = price in $1000s,
X = square feet, yhat = 98.2483 + 0.10977 x, R2 = 0.5808, Se = 41.3303.
Excel cross-checks from slide 50/53/55: slope SE 0.03297, t Stat 3.32938,
P-value 0.01039, F 11.0848, Significance F 0.01039, Lower/Upper 95%
0.03374/0.18580.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def inference(xs: list[float], ys: list[float], alpha: float = 0.05) -> dict[str, Any]:
    """OLS plus slope/correlation inference: Sb1, t_slope, F, slope CI, t_r.

    Asserts F = t_slope^2, t_r = t_slope, equal two-sided p-values,
    slope CI consistent with the two-sided t decision, and cross-checks
    slope/intercept/r/p against scipy.stats.linregress.
    """
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n = len(x)
    assert n == len(y) and n >= 4
    xbar = float(np.mean(x))
    ybar = float(np.mean(y))
    sxx = float(np.sum((x - xbar) ** 2))
    sxy = float(np.sum((x - xbar) * (y - ybar)))
    b1 = sxy / sxx
    b0 = ybar - b1 * xbar
    yhat = b0 + b1 * x
    resid = y - yhat
    sse = float(np.sum(resid ** 2))
    ssr = float(np.sum((yhat - ybar) ** 2))
    sst = float(np.sum((y - ybar) ** 2))
    assert abs(sst - (ssr + sse)) < 1e-8
    df = n - 2
    mse = sse / df
    se = float(np.sqrt(mse))
    sb1 = se / float(np.sqrt(sxx))
    t_slope = b1 / sb1
    msr = ssr / 1.0
    f_stat = msr / mse
    assert abs(f_stat - t_slope ** 2) < 1e-8
    r2 = ssr / sst
    r = float(np.sign(b1) * np.sqrt(r2)) if b1 != 0 else 0.0
    t_r = r * np.sqrt(df) / np.sqrt(1.0 - r2)
    assert abs(float(t_r) - t_slope) < 1e-9
    t_crit = float(stats.t.ppf(1.0 - alpha / 2.0, df))
    f_crit = float(stats.f.ppf(1.0 - alpha, 1, df))
    p_t = float(2.0 * stats.t.sf(abs(t_slope), df))
    p_f = float(stats.f.sf(f_stat, 1, df))
    assert abs(p_t - p_f) < 1e-10
    margin = t_crit * sb1
    ci_lo, ci_hi = b1 - margin, b1 + margin
    # two-sided CI excludes 0 exactly when the two-sided t test rejects
    assert (ci_lo > 0 or ci_hi < 0) == (abs(t_slope) > t_crit)
    assert (f_stat > f_crit) == (abs(t_slope) > t_crit)
    lr = stats.linregress(x, y)
    assert abs(float(lr.slope) - b1) < 1e-9
    assert abs(float(lr.intercept) - b0) < 1e-9
    assert abs(float(lr.rvalue) - r) < 1e-9
    assert abs(float(lr.pvalue) - p_t) < 1e-9
    assert abs(float(lr.stderr) - sb1) < 1e-9
    return {
        "n": float(n), "xs": [float(v) for v in x], "ys": [float(v) for v in y],
        "xbar": xbar, "ybar": ybar, "sxx": sxx, "sxy": sxy,
        "b0": float(b0), "b1": float(b1),
        "yhat": [float(v) for v in yhat], "resid": [float(v) for v in resid],
        "sst": sst, "ssr": ssr, "sse": sse, "msr": float(msr), "mse": float(mse),
        "r2": float(r2), "r": float(r), "se": se, "sb1": float(sb1),
        "t_slope": float(t_slope), "f_stat": float(f_stat), "t_r": float(t_r),
        "df": float(df), "alpha": float(alpha),
        "t_crit": t_crit, "f_crit": f_crit,
        "p_t": p_t, "p_f": p_f,
        "margin": float(margin), "ci_lo": float(ci_lo), "ci_hi": float(ci_hi),
    }


HOUSE_X = [1400.0, 1600.0, 1700.0, 1875.0, 1100.0, 1550.0, 2350.0, 2450.0, 1425.0, 1700.0]
HOUSE_Y = [245.0, 312.0, 279.0, 308.0, 199.0, 219.0, 405.0, 324.0, 319.0, 255.0]
# Excel output slide 50/53/55, for cross-checks.
EXCEL_SB1 = 0.03297
EXCEL_T = 3.32938
EXCEL_P = 0.01039
EXCEL_F = 11.0848
EXCEL_CI_LO = 0.03374
EXCEL_CI_HI = 0.18580
EXCEL_TCRIT = 2.3060  # lecturer table slide 51
EXCEL_FCRIT = 5.32    # lecturer table slide 54


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah, Adaptasi): X 1..6, Y 3,5,4,7,8,9 (data Contoh 1
    # subbab 13.2). b1=1.2, Se=sqrt(0.7), Sb1=0.2 tepat, t=6.0000, df=4.
    # Hasil: t slope.
    # ------------------------------------------------------------------
    ex1 = inference([1, 2, 3, 4, 5, 6], [3, 5, 4, 7, 8, 9])
    assert abs(ex1["sb1"] - 0.2) < 1e-12
    assert abs(ex1["t_slope"] - 6.0) < 1e-9
    results["ex-msp-13-04-001"] = f"{ex1['t_slope']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang, Sumber rumah slide 50-51): uji t slope penuh.
    # Hasil: t slope rumah (cocok Excel t Stat 3.32938).
    # ------------------------------------------------------------------
    ex2 = inference(HOUSE_X, HOUSE_Y)
    assert abs(ex2["sb1"] - EXCEL_SB1) < 5e-6
    assert abs(ex2["t_slope"] - EXCEL_T) < 5e-5
    assert abs(ex2["p_t"] - EXCEL_P) < 5e-6
    assert abs(ex2["t_crit"] - EXCEL_TCRIT) < 5e-5
    results["ex-msp-13-04-002"] = f"{ex2['t_slope']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang, Sumber rumah slide 53-56): uji F + SK slope 95%.
    # Hasil: F signifikansi (cocok Excel 11.0848); SK di details.
    # ------------------------------------------------------------------
    assert abs(ex2["f_stat"] - EXCEL_F) < 5e-5
    assert abs(ex2["p_f"] - EXCEL_P) < 5e-6
    assert abs(ex2["ci_lo"] - EXCEL_CI_LO) < 5e-6
    assert abs(ex2["ci_hi"] - EXCEL_CI_HI) < 5e-6
    results["ex-msp-13-04-003"] = f"{ex2['f_stat']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian, Adaptasi): X 1..8, Y 2,4,5,4,6,7,8,9.
    # Uji t korelasi + kesetaraan t_slope = t_r dan F = t^2, SK slope.
    # Hasil: t korelasi (= t slope).
    # ------------------------------------------------------------------
    ex4 = inference([1, 2, 3, 4, 5, 6, 7, 8], [2, 4, 5, 4, 6, 7, 8, 9])
    results["ex-msp-13-04-004"] = f"{ex4['t_r']:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 13.4 (auto-verifiable)
    # ------------------------------------------------------------------
    # msp-13-04-003 (isian t2): b1=2.5, Se=4, Sxx=100 -> Sb1=0.4, t=6.25
    q3_sb1 = 4.0 / float(np.sqrt(100.0))
    q3_t = 2.5 / q3_sb1
    results["msp-13-04-003"] = f"{q3_t:.2f}"

    # msp-13-04-004 (pg t2): SSR=200, SSE=300, n=12 -> F=200/30=6.67
    q4_f = 200.0 / (300.0 / 10.0)
    results["msp-13-04-004"] = f"{q4_f:.2f}"

    # msp-13-04-005 (isian t3): batas bawah SK 95% slope Contoh 1
    # b1=1.2, Sb1=0.2, df=4 -> 1.2 - 2.7764*0.2 = 0.6447 -> 0.64
    results["msp-13-04-005"] = f"{ex1['ci_lo']:.2f}"


    # ------------------------------------------------------------------
    # Bagian II (ujian, Adaptasi): biaya iklan vs penjualan 5 bulan
    # (data Bagian II subbab 13.1). b1=2.4, SSE=0.8, Se=0.5164,
    # Sb1=0.0816, t=29.3939, df=3, SK 95% (2.1402, 2.6598).
    # Hasil: t slope.
    # ------------------------------------------------------------------
    ex6 = inference([2, 4, 6, 8, 10], [14, 19, 23, 29, 33])
    assert abs(ex6["sse"] - 0.8) < 1e-9
    assert abs(ex6["t_slope"] - 29.3939) < 5e-5
    results["ex-msp-13-04-006"] = f"{ex6['t_slope']:.4f}"

    return {
        "verify_map": results,
        "details": {
            "ex1_mudah": ex1,
            "ex2_rumah": ex2,
            "ex4_ujian": ex4,
            "ex6_bagian2": ex6,
            "q3": {"b1": 2.5, "se": 4.0, "sxx": 100.0, "sb1": float(q3_sb1), "t": float(q3_t)},
            "q4": {"ssr": 200.0, "sse": 300.0, "n": 12.0, "f": float(q4_f)},
        },
    }


def _fmt(v: float, nd: int = 2) -> str:
    return f"{v:.{nd}f}".replace(".", "{,}")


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

    ex2 = details["ex2_rumah"]
    df = int(ex2["df"])
    t_crit = ex2["t_crit"]
    t_hit = ex2["t_slope"]
    f_crit = ex2["f_crit"]
    f_hit = ex2["f_stat"]

    # ------------------------------------------------------------------
    # Chart 1: kurva t slope rumah (dua sisi) + kurva F signifikansi
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6), facecolor=paper,
                                   constrained_layout=True)
    for ax in (ax1, ax2):
        ax.set_facecolor(paper)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    tt = np.linspace(-4.5, 4.5, 600)
    pdf_t = stats.t.pdf(tt, df)
    ax1.plot(tt, pdf_t, color=ink, lw=1.8)
    ax1.fill_between(tt, pdf_t, where=(tt <= -t_crit), color=crimson, alpha=0.35)
    ax1.fill_between(tt, pdf_t, where=(tt >= t_crit), color=crimson, alpha=0.35)
    ax1.fill_between(tt, pdf_t, where=(tt > -t_crit) & (tt < t_crit), color=emerald, alpha=0.18)
    for xv, lab in [(-t_crit, f"$-t_{{0{{,}}025}} = {_fmt(-t_crit, 4)}$"),
                    (t_crit, f"$t_{{0{{,}}025}} = {_fmt(t_crit, 4)}$")]:
        ax1.plot([xv, xv], [0, stats.t.pdf(xv, df)], color=ink, lw=1.1)
        ax1.text(xv, stats.t.pdf(xv, df) + 0.02, lab, ha="center", va="bottom", fontsize=7.8, color=ink)
    ax1.plot([t_hit, t_hit], [0, stats.t.pdf(t_hit, df)], color=crimson, lw=2.2)
    ax1.scatter([t_hit], [stats.t.pdf(t_hit, df)], color=crimson, s=55, zorder=5)
    ax1.text(t_hit + 0.55, stats.t.pdf(t_hit, df) + 0.06, f"$t_{{\\mathrm{{hit}}}} = {_fmt(t_hit, 4)}$\nTolak $H_0$",
             ha="center", va="bottom", fontsize=8, color=ink)
    ax1.text(-3.6, 0.10, "$\\alpha/2 = 0{,}025$", ha="center", fontsize=8, color=ink)
    ax1.text(3.6, 0.10, "$\\alpha/2 = 0{,}025$", ha="center", fontsize=8, color=ink)
    ax1.set_xlim(-4.5, 4.5)
    ax1.set_ylim(0, 0.48)
    ax1.set_xlabel(f"Statistik $t$ (db = {df})", color=ink)
    ax1.set_ylabel("Kepadatan", color=ink)
    ax1.set_title("Uji $t$ Slope Rumah: $t$ Hitung di Daerah Penolakan", fontsize=10,
                  fontweight="bold", color=ink)

    ff = np.linspace(0, 16, 600)
    pdf_f = stats.f.pdf(ff, 1, df)
    ax2.plot(ff, pdf_f, color=ink, lw=1.8)
    ax2.fill_between(ff, pdf_f, where=(ff >= f_crit), color=crimson, alpha=0.35)
    ax2.fill_between(ff, pdf_f, where=(ff < f_crit), color=emerald, alpha=0.18)
    ax2.plot([f_crit, f_crit], [0, stats.f.pdf(f_crit, 1, df)], color=ink, lw=1.1)
    ax2.text(f_crit, stats.f.pdf(f_crit, 1, df) + 0.02, f"$F_{{0{{,}}05;1;{df}}} = {_fmt(f_crit, 4)}$\n(tabel dosen 5,32)",
             ha="center", va="bottom", fontsize=7.8, color=ink)
    ax2.plot([f_hit, f_hit], [0, stats.f.pdf(f_hit, 1, df)], color=crimson, lw=2.2)
    ax2.scatter([f_hit], [stats.f.pdf(f_hit, 1, df)], color=crimson, s=55, zorder=5)
    ax2.text(f_hit, stats.f.pdf(f_hit, 1, df) + 0.03, f"$F_{{\\mathrm{{hit}}}} = {_fmt(f_hit, 4)}$\nTolak $H_0$",
             ha="center", va="bottom", fontsize=8, color=ink)
    ax2.set_xlim(0, 16)
    ax2.set_ylim(0, 0.55)
    ax2.set_xlabel(f"Statistik $F$ (db 1 dan {df})", color=ink)
    ax2.set_ylabel("Kepadatan", color=ink)
    ax2.set_title("Uji $F$ Signifikansi: Keputusan yang Sama, $F = t^2$", fontsize=10,
                  fontweight="bold", color=ink)
    fig.suptitle("Dua Wajah Uji yang Sama pada Data Rumah: Uji $t$ Slope dan Uji $F$ Signifikansi Regresi\n"
                 f"$F = {_fmt(f_hit, 4)} = ({_fmt(t_hit, 4)})^2$ dan nilai-$p$ keduanya sama, $p = {_fmt(ex2['p_t'], 5)}$",
                 fontsize=10, fontweight="bold", color=ink)
    fig.savefig(out_dir / "inferensi-slope-kurva-t-f-rumah.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: selang kepercayaan slope rumah + garis dugaan dengan pita slope
    # ------------------------------------------------------------------
    xs = np.asarray(ex2["xs"], dtype=float)
    ys = np.asarray(ex2["ys"], dtype=float)
    b0, b1 = ex2["b0"], ex2["b1"]
    lo, hi = ex2["ci_lo"], ex2["ci_hi"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6), facecolor=paper,
                                   constrained_layout=True,
                                   gridspec_kw={"width_ratios": [1.5, 1.0]})
    for ax in (ax1, ax2):
        ax.set_facecolor(paper)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    grid = np.linspace(1000, 2600, 100)
    ax1.scatter(xs, ys, color=blue, s=55, zorder=4, label="10 rumah")
    ax1.plot(grid, b0 + b1 * grid, color=crimson, lw=2.2,
             label=f"Garis dugaan (b1 = {b1:.5f})".replace(".", ","))
    # lines through (xbar, ybar) with CI-bound slopes (illustrative pivot)
    ax1.plot(grid, ex2["ybar"] + lo * (grid - ex2["xbar"]), color=amber, lw=1.6, ls="--",
             label=f"Slope batas bawah ({lo:.5f})".replace(".", ","))
    ax1.plot(grid, ex2["ybar"] + hi * (grid - ex2["xbar"]), color=emerald, lw=1.6, ls="--",
             label=f"Slope batas atas ({hi:.5f})".replace(".", ","))
    ax1.scatter([ex2["xbar"]], [ex2["ybar"]], color=ink, s=70, marker="X", zorder=5,
                label="Titik rataan")
    ax1.set_xlim(1000, 2600)
    ax1.set_xlabel("Luas rumah $X$ (square feet)", color=ink)
    ax1.set_ylabel("Harga rumah $Y$ (ribuan dolar)", color=ink)
    ax1.set_title("Garis Dugaan dan Kemiringan Batas SK 95% Slope", fontsize=10,
                  fontweight="bold", color=ink)
    ax1.legend(fontsize=7.6, frameon=True, facecolor="white", edgecolor=ink, loc="upper left")

    ax2.axvline(0.0, color=crimson, lw=1.8, label="Nol (tidak ada hubungan)")
    ax2.plot([lo, hi], [1, 1], color=ink, lw=3)
    ax2.scatter([lo, b1, hi], [1, 1, 1], color=[amber, crimson, emerald], s=80, zorder=5)
    ax2.text(lo, 1.12, f"Batas bawah\n{lo:.5f}\n(\\$33,74/sq ft)".replace(".", ",", 1), ha="center", va="bottom", fontsize=7.8, color=ink)
    ax2.text(b1, 0.84, f"b1 = {b1:.5f}\n(\\$109,77/sq ft)".replace(".", ",", 1), ha="center", va="top", fontsize=7.8, color=ink)
    ax2.text(hi, 1.12, f"Batas atas\n{hi:.5f}\n(\\$185,80/sq ft)".replace(".", ",", 1), ha="center", va="bottom", fontsize=7.8, color=ink)
    ax2.set_xlim(-0.02, 0.22)
    ax2.set_ylim(0.65, 1.4)
    ax2.set_yticks([])
    ax2.set_xlabel("Slope $\\beta_1$ (ribuan dolar per square foot)", color=ink)
    ax2.set_title("SK 95% Slope Tidak Memuat Nol", fontsize=10, fontweight="bold", color=ink)
    ax2.legend(fontsize=7.6, frameon=True, facecolor="white", edgecolor=ink, loc="lower right")
    fig.suptitle("Selang Kepercayaan 95% untuk Slope Harga Rumah: Seluruhnya di Atas Nol\n"
                 "Panel kiri: ilustrasi kemiringan batas diputar pada titik rataan; panel kanan: interval slope satu dimensi",
                 fontsize=10, fontweight="bold", color=ink)
    fig.savefig(out_dir / "inferensi-slope-selang-rumah.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 13.4 slope/correlation inference and render charts.")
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
