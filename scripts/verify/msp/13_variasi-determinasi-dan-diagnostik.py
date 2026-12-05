"""Verification and editorial chart generation for MSP 13.2-13.3.

Variasi, determinasi, dan diagnostik regresi linear sederhana, following
Chapter13 fix.ppt slide 24-47:
- Measures of variation: SST = SSR + SSE with SST = sum(Yi - ybar)^2,
  SSR = sum(yhat_i - ybar)^2, SSE = sum(Yi - yhat_i)^2 (slide 24-26).
- Coefficient of determination r^2 = SSR/SST = 1 - SSE/SST (slide 27-31);
  house example (slide 31/33): R Square 0.58082, Standard Error 41.33032,
  SSR 18934.9348, SSE 13665.5652, SST 32600.5000. Slide 28 writes "r2 = -1"
  for the perfect negative case; that is a notation slip in the source --
  r^2 is never negative, r = -1 gives r^2 = 1. Documented in the MDX.
- Standard error of estimate Se = sqrt(SSE/(n-2)) (slide 32-34), in Y units.
- Assumptions L.I.N.E and residual analysis (slide 35-41); house residual
  output on slide 41 matches the residuals computed here.
- Durbin-Watson D = sum_{t=2..n}(e_t - e_{t-1})^2 / sum(e_t^2), 0 <= D <= 4,
  D near 2 under H0 (slide 42-45). Source example n=25, k=1 (slide 46-47):
  sum squared difference 3296.18, sum squared residuals 3279.98,
  D = 1.00494 < dL = 1.29 (dU = 1.45), reject H0: positive autocorrelation.
  Raw residuals of that example are not in the extract, so D is verified
  here as the ratio of the two printed sums, and a fully computed
  adaptation time series is provided for the step-by-step formula.

House data and units are identical to 13.1: Y = price in $1000s,
X = square feet, yhat = 98.2483 + 0.10977 x.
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


def regression(xs: list[float], ys: list[float]) -> dict[str, Any]:
    """OLS plus variation partition, r^2, r, Se, residuals, Durbin-Watson.

    Asserts SST = SSR + SSE (definitional), r^2 = SSR/SST = 1 - SSE/SST,
    sign(r) = sign(b1), r^2 = r^2, sum(residuals) ~ 0, and cross-checks
    slope/intercept/r against scipy.stats.linregress.
    """
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n = len(x)
    assert n == len(y) and n >= 3
    xbar = float(np.mean(x))
    ybar = float(np.mean(y))
    sxx = float(np.sum((x - xbar) ** 2))
    sxy = float(np.sum((x - xbar) * (y - ybar)))
    b1 = sxy / sxx
    b0 = ybar - b1 * xbar
    yhat = b0 + b1 * x
    resid = y - yhat
    sst = float(np.sum((y - ybar) ** 2))
    ssr = float(np.sum((yhat - ybar) ** 2))
    sse = float(np.sum(resid ** 2))
    assert abs(sst - (ssr + sse)) < 1e-8
    r2 = ssr / sst
    assert abs(r2 - (1.0 - sse / sst)) < 1e-12
    r = float(np.sign(b1) * np.sqrt(r2)) if b1 != 0 else 0.0
    assert abs(r * r - r2) < 1e-12
    se = float(np.sqrt(sse / (n - 2)))
    dw_num = float(np.sum(np.diff(resid) ** 2))
    dw = dw_num / sse if sse > 0 else float("nan")
    assert abs(float(np.sum(resid))) < 1e-8
    lr = stats.linregress(x, y)
    assert abs(float(lr.slope) - b1) < 1e-9
    assert abs(float(lr.intercept) - b0) < 1e-9
    assert abs(float(lr.rvalue) - r) < 1e-9
    return {
        "n": float(n), "xs": [float(v) for v in x], "ys": [float(v) for v in y],
        "xbar": xbar, "ybar": ybar, "sxx": sxx, "sxy": sxy,
        "b0": float(b0), "b1": float(b1),
        "yhat": [float(v) for v in yhat], "resid": [float(v) for v in resid],
        "sst": sst, "ssr": ssr, "sse": sse,
        "r2": float(r2), "r": float(r), "se": se,
        "dw_num": dw_num, "dw": float(dw),
        "resid_sq": [float(v) for v in resid ** 2],
        "max_abs_resid": float(np.max(np.abs(resid))),
    }


def durbin_watson(resid: list[float]) -> dict[str, Any]:
    """D from a residual sequence already in time order."""
    e = np.asarray(resid, dtype=float)
    num = float(np.sum(np.diff(e) ** 2))
    den = float(np.sum(e ** 2))
    return {"resid": [float(v) for v in e], "num": num, "den": den, "d": num / den}


HOUSE_X = [1400.0, 1600.0, 1700.0, 1875.0, 1100.0, 1550.0, 2350.0, 2450.0, 1425.0, 1700.0]
HOUSE_Y = [245.0, 312.0, 279.0, 308.0, 199.0, 219.0, 405.0, 324.0, 319.0, 255.0]
# Excel output slide 31/33 (Regression Statistics + ANOVA), for cross-checks.
EXCEL_R2 = 0.58082
EXCEL_SE = 41.33032
EXCEL_SSR = 18934.9348
EXCEL_SSE = 13665.5652
EXCEL_SST = 32600.5000
EXCEL_R = 0.76211
# Durbin-Watson source example slide 46-47 (n=25, k=1): printed sums only.
DW_SRC_NUM = 3296.18
DW_SRC_DEN = 3279.98
DW_SRC_DL = 1.29
DW_SRC_DU = 1.45
# Adaptation time series (12 months, sales in thousand units vs month index):
# Y = 20 + 1.5 t + smooth error, giving strongly positively autocorrelated
# residuals so every DW step can be shown from raw data.
DW_ADAPT_T = [float(t) for t in range(1, 13)]
DW_ADAPT_Y = [25.5, 26.5, 27.5, 27.5, 27.5, 28.0, 28.0, 29.0, 31.5, 34.5, 37.5, 40.0]


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah, Adaptasi): X 1..6, Y 3,5,4,7,8,9.
    # b0=1.8, b1=1.2, SST=28, SSR=25.2, SSE=2.8, r^2=0.9000, Se=0.8367.
    # Hasil: r^2.
    # ------------------------------------------------------------------
    ex1 = regression([1, 2, 3, 4, 5, 6], [3, 5, 4, 7, 8, 9])
    assert abs(ex1["sst"] - 28.0) < 1e-9
    assert abs(ex1["ssr"] - 25.2) < 1e-9
    assert abs(ex1["sse"] - 2.8) < 1e-9
    results["ex-msp-13-02-001"] = f"{ex1['r2']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang, Sumber rumah slide 31/33): partisi penuh + r^2.
    # Hasil: r^2 rumah (cocok Excel R Square 0.58082).
    # ------------------------------------------------------------------
    ex2 = regression(HOUSE_X, HOUSE_Y)
    assert abs(ex2["sst"] - EXCEL_SST) < 1e-6
    assert abs(ex2["ssr"] - EXCEL_SSR) < 1e-3
    assert abs(ex2["sse"] - EXCEL_SSE) < 1e-3
    assert abs(ex2["r2"] - EXCEL_R2) < 5e-6
    assert abs(ex2["r"] - EXCEL_R) < 5e-6
    results["ex-msp-13-02-002"] = f"{ex2['r2']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang, diagnostik rumah slide 41): residual output + Se.
    # Hasil: Se rumah (cocok Excel Standard Error 41.33032, satuan $1000-an).
    # ------------------------------------------------------------------
    assert abs(ex2["se"] - EXCEL_SE) < 5e-6
    results["ex-msp-13-02-003"] = f"{ex2['se']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian, Sumber DW slide 46-47 + adaptasi runtut waktu):
    # D sumber = 3296.18/3279.98 = 1.0049 < dL=1.29 -> tolak H0.
    # Adaptasi 12 bulan dihitung penuh dari data mentah (D kecil, positif).
    # Hasil: D sumber.
    # ------------------------------------------------------------------
    dw_src = DW_SRC_NUM / DW_SRC_DEN
    assert dw_src < DW_SRC_DL < DW_SRC_DU
    ex4_adapt = regression(DW_ADAPT_T, DW_ADAPT_Y)
    results["ex-msp-13-02-004"] = f"{dw_src:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 13.2-13.3 (auto-verifiable)
    # ------------------------------------------------------------------
    # msp-13-02-003 (isian t2): X 1..5, Y 1,1,1,5,7 -> r^2 = 0.80
    q3 = regression([1, 2, 3, 4, 5], [1, 1, 1, 5, 7])
    assert abs(q3["sst"] - 32.0) < 1e-9
    assert abs(q3["ssr"] - 25.6) < 1e-9
    assert abs(q3["sse"] - 6.4) < 1e-9
    results["msp-13-02-003"] = f"{q3['r2']:.2f}"

    # msp-13-02-004 (pg t2): SSE=48, n=8 -> Se = sqrt(48/6) = 2.83
    q4_se = float(np.sqrt(48.0 / (8 - 2)))
    results["msp-13-02-004"] = f"{q4_se:.2f}"

    # msp-13-02-005 (isian t3): residual runtut [4,3,2,1,-1,-2,-3,-2]
    # D = 10/48 = 0.2083 -> 0.21
    q5 = durbin_watson([4, 3, 2, 1, -1, -2, -3, -2])
    assert abs(q5["num"] - 10.0) < 1e-9
    assert abs(q5["den"] - 48.0) < 1e-9
    results["msp-13-02-005"] = f"{q5['d']:.2f}"

    return {
        "verify_map": results,
        "details": {
            "ex1_mudah": ex1,
            "ex2_rumah": ex2,
            "ex4_dw_sumber": {"num": DW_SRC_NUM, "den": DW_SRC_DEN, "d": float(dw_src),
                              "dl": DW_SRC_DL, "du": DW_SRC_DU},
            "ex4_dw_adaptasi": ex4_adapt,
            "q3": q3,
            "q4": {"sse": 48.0, "n": 8.0, "se": q4_se},
            "q5": q5,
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
    xs = np.asarray(ex2["xs"], dtype=float)
    resid = np.asarray(ex2["resid"], dtype=float)
    se = ex2["se"]

    # ------------------------------------------------------------------
    # Chart 1: residual rumah vs X + histogram residual (diagnostik LINE)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6), facecolor=paper,
                                   constrained_layout=True,
                                   gridspec_kw={"width_ratios": [1.55, 1.0]})
    for ax in (ax1, ax2):
        ax.set_facecolor(paper)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    ax1.axhline(0.0, color=crimson, lw=1.8, label="Residual nol (garis regresi)")
    ax1.axhspan(-se, se, color=emerald, alpha=0.10,
                label=f"Pita $\\pm S_e$ ($S_e = {_fmt(se)}$)")
    ax1.scatter(xs, resid, color=blue, s=62, zorder=4, label="Residual 10 rumah")
    for xi, ei in zip(xs, resid):
        ax1.plot([xi, xi], [0.0, ei], color=amber, lw=1.1, alpha=0.75)
    # label the two largest residuals (houses 9 and 6, 1-based in data order)
    ax1.annotate(f"Rumah 9: $e = +{_fmt(resid[8])}$", xy=(xs[8], resid[8]),
                 xytext=(xs[8] + 170, resid[8] + 8), fontsize=8, color=ink,
                 arrowprops={"arrowstyle": "-", "color": ink, "lw": 0.8})
    ax1.annotate(f"Rumah 6: $e = {_fmt(resid[5])}$", xy=(xs[5], resid[5]),
                 xytext=(xs[5] - 330, resid[5] - 14), fontsize=8, color=ink,
                 arrowprops={"arrowstyle": "-", "color": ink, "lw": 0.8})
    ax1.set_xlim(1000, 2600)
    ax1.set_ylim(-80, 80)
    ax1.set_xlabel("Luas rumah $X$ (square feet)", color=ink)
    ax1.set_ylabel("Residual $e_i$ (ribuan dolar)", color=ink)
    ax1.set_title("Plot Residual vs. $X$ (Rumah)", fontsize=10, fontweight="bold", color=ink)
    ax1.legend(fontsize=7.6, frameon=True, facecolor="white", edgecolor=ink, loc="upper right")

    bins = np.linspace(-70, 70, 8)
    ax2.hist(resid, bins=bins, color=blue, alpha=0.75, edgecolor="white")
    ax2.axvline(0.0, color=crimson, lw=1.8)
    ax2.set_xlabel("Residual (ribuan dolar)", color=ink)
    ax2.set_ylabel("Frekuensi", color=ink)
    ax2.set_title("Histogram Residual (cek kasar normalitas)", fontsize=10,
                  fontweight="bold", color=ink)
    fig.suptitle("Diagnostik Residual Data Rumah: Sebaran Acak di Sekitar Nol Tanpa Pola Lengkung atau Corong yang Jelas\n"
                 "Sumber menyimpulkan tidak tampak pelanggaran asumsi (slide 41); n = 10 membuat cek normalitas hanya kasar",
                 fontsize=10, fontweight="bold", color=ink)
    fig.savefig(out_dir / "regresi-residual-vs-x.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: zona keputusan Durbin-Watson (sumber) + residual adaptasi
    # ------------------------------------------------------------------
    src = details["ex4_dw_sumber"]
    adapt = details["ex4_dw_adaptasi"]
    dl, du, d_src = src["dl"], src["du"], src["d"]
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.5, 5.2), facecolor=paper,
                                   constrained_layout=True)
    for ax in (ax1, ax2):
        ax.set_facecolor(paper)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    # zones on 0..4: reject pos [0,dL), inconclusive [dL,dU], fail (dU,4-dU),
    # inconclusive [4-dU,4-dL], reject neg (4-dL,4]
    ax1.axvspan(0, dl, color=crimson, alpha=0.30)
    ax1.axvspan(dl, du, color=amber, alpha=0.35)
    ax1.axvspan(du, 4 - du, color=emerald, alpha=0.22)
    ax1.axvspan(4 - du, 4 - dl, color=amber, alpha=0.35)
    ax1.axvspan(4 - dl, 4, color=crimson, alpha=0.30)
    for xv, lab, ylab in [(dl, f"$d_L={_fmt(dl)}$", 1.16), (du, f"$d_U={_fmt(du)}$", 1.04),
                    (2.0, "2", 1.04), (4 - du, f"$4-d_U={_fmt(4-du)}$", 1.16), (4 - dl, f"$4-d_L={_fmt(4-dl)}$", 1.04)]:
        ax1.plot([xv, xv], [0, 1], color=ink, lw=1.1)
        ax1.text(xv, ylab, lab, ha="center", va="bottom", fontsize=8, color=ink)
    ax1.text(dl / 2, 0.5, "Tolak $H_0$\nautokorelasi\npositif", ha="center", va="center", fontsize=7.5, color=ink)
    ax1.text((dl + du) / 2, 0.5, "Tak\ntentu", ha="center", va="center", fontsize=7.5, color=ink)
    ax1.text(2.0, 0.5, "Gagal menolak $H_0$\n(tidak ada bukti autokorelasi)", ha="center", va="center", fontsize=7.5, color=ink)
    ax1.text((4 - du + 4 - dl) / 2, 0.5, "Tak\ntentu", ha="center", va="center", fontsize=7.5, color=ink)
    ax1.text((4 - dl + 4) / 2, 0.5, "Tolak $H_0$\nautokorelasi\nnegatif", ha="center", va="center", fontsize=7.5, color=ink)
    ax1.scatter([d_src], [0.82], color=crimson, s=110, marker="v", zorder=6)
    ax1.text(d_src, 0.66, f"Contoh sumber\n$D = {_fmt(d_src, 4)}$", ha="center", va="top",
             fontsize=7.5, color=ink)
    ax1.set_xlim(0, 4)
    ax1.set_ylim(0, 1.35)
    ax1.set_yticks([])
    ax1.set_xlabel("Statistik Durbin–Watson $D$ (0 sampai 4) — zona untuk $n = 25$, $k = 1$ dari slide 47", color=ink)
    ax1.set_title("Zona Keputusan Durbin–Watson dan Posisi Contoh Sumber", fontsize=10,
                  fontweight="bold", color=ink)

    t = np.asarray(adapt["xs"], dtype=float)
    e = np.asarray(adapt["resid"], dtype=float)
    ax2.axhline(0.0, color=crimson, lw=1.6)
    ax2.plot(t, e, color=blue, lw=1.8, marker="o", ms=5,
             label=f"Residual adaptasi 12 bulan ($D = {_fmt(adapt['dw'], 4)}$)")
    ax2.fill_between(t, 0, e, color=blue, alpha=0.12)
    ax2.set_xlim(1, 12)
    ax2.set_xticks(t)
    ax2.set_xlabel("Urutan waktu (bulan ke-$t$)", color=ink)
    ax2.set_ylabel("Residual $e_t$", color=ink)
    ax2.set_title("Residual Berurutan Waktu pada Adaptasi: Tanda yang Sama Beruntun Menandakan Autokorelasi Positif",
                  fontsize=10, fontweight="bold", color=ink)
    ax2.legend(fontsize=8.2, frameon=True, facecolor="white", edgecolor=ink, loc="upper left")
    fig.savefig(out_dir / "regresi-durbin-watson-zona.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 13.2-13.3 variation/diagnostics and render charts.")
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
