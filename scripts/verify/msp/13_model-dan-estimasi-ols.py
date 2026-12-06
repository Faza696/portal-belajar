"""Verification and editorial chart generation for MSP 13.1 — Model dan estimasi OLS.

Simple linear regression by least squares, following Chapter13 fix.ppt slide 1-23:
population model Y = beta0 + beta1 X + epsilon, estimated equation yhat = b0 + b1 x
with b1 = Sxy/Sxx and b0 = ybar - b1 xbar. House example (slide 15): Y = house price
in $1000s, X = square feet (slide 14 wording "meter persegi" is inconsistent with the
slide-15 table label, the X range 1100-2450, and the slide-22 prediction at 2000
square feet; square feet is used throughout and the discrepancy is documented).
Excel output (slide 18): Intercept 98.24833, Square Feet 0.10977.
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


def ols(xs: list[float], ys: list[float]) -> dict[str, Any]:
    """Ordinary least squares for yhat = b0 + b1 x, from raw data.

    Returns sums, means, Sxx/Sxy (definitional and computing forms, asserted equal),
    b0/b1, fitted values, residuals, and checks: sum(residuals) ~ 0 and the line
    passes through (xbar, ybar). Cross-checked with scipy.stats.linregress.
    """
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n = len(x)
    assert n == len(y) and n >= 2
    xbar = float(np.mean(x))
    ybar = float(np.mean(y))
    sum_x = float(np.sum(x))
    sum_y = float(np.sum(y))
    sum_x2 = float(np.sum(x ** 2))
    sum_xy = float(np.sum(x * y))
    sum_y2 = float(np.sum(y ** 2))
    sxx = float(np.sum((x - xbar) ** 2))
    sxy = float(np.sum((x - xbar) * (y - ybar)))
    syy = float(np.sum((y - ybar) ** 2))
    sxx_alt = sum_x2 - sum_x ** 2 / n
    sxy_alt = sum_xy - sum_x * sum_y / n
    assert abs(sxx - sxx_alt) < 1e-9
    assert abs(sxy - sxy_alt) < 1e-9
    b1 = sxy / sxx
    b0 = ybar - b1 * xbar
    yhat = b0 + b1 * x
    resid = y - yhat
    assert abs(float(np.sum(resid))) < 1e-9
    assert abs((b0 + b1 * xbar) - ybar) < 1e-9
    lr = stats.linregress(x, y)
    assert abs(float(lr.slope) - b1) < 1e-9
    assert abs(float(lr.intercept) - b0) < 1e-9
    return {
        "n": float(n), "xs": [float(v) for v in x], "ys": [float(v) for v in y],
        "sum_x": sum_x, "sum_y": sum_y, "sum_x2": sum_x2, "sum_xy": sum_xy, "sum_y2": sum_y2,
        "xbar": xbar, "ybar": ybar, "sxx": sxx, "sxy": sxy, "syy": syy,
        "sxx_alt": float(sxx_alt), "sxy_alt": float(sxy_alt),
        "b0": float(b0), "b1": float(b1),
        "yhat": [float(v) for v in yhat], "resid": [float(v) for v in resid],
        "sse_resid": float(np.sum(resid ** 2)),
        "r": float(lr.rvalue),
        "x_min": float(np.min(x)), "x_max": float(np.max(x)),
    }


def predict(b0: float, b1: float, x0: float) -> float:
    return float(b0 + b1 * x0)


HOUSE_X = [1400.0, 1600.0, 1700.0, 1875.0, 1100.0, 1550.0, 2350.0, 2450.0, 1425.0, 1700.0]
HOUSE_Y = [245.0, 312.0, 279.0, 308.0, 199.0, 219.0, 405.0, 324.0, 319.0, 255.0]
# Excel output slide 18 (Coefficients column), for the "read the output" example.
EXCEL_B0 = 98.24833
EXCEL_B1 = 0.10977


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah, Adaptasi): X 1..4, Y 3,5,7,9 -> b1=2, b0=1.
    # xbar=2.5, ybar=6, Sxx=5, Sxy=10. Hasil: b1.
    # ------------------------------------------------------------------
    ex1 = ols([1, 2, 3, 4], [3, 5, 7, 9])
    assert abs(ex1["sxx"] - 5.0) < 1e-9
    assert abs(ex1["sxy"] - 10.0) < 1e-9
    assert abs(ex1["b1"] - 2.0) < 1e-9
    assert abs(ex1["b0"] - 1.0) < 1e-9
    results["ex-msp-13-01-001"] = f"{ex1['b1']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang, Sumber rumah slide 15): 10 rumah, Y $1000-an, X square feet.
    # Excel slide 18: b0=98.24833, b1=0.10977. Prediksi X=2000 (slide 22).
    # Hasil: prediksi pada X=2000 dari koefisien eksak Python.
    # ------------------------------------------------------------------
    ex2 = ols(HOUSE_X, HOUSE_Y)
    assert abs(ex2["b0"] - EXCEL_B0) < 5e-4
    assert abs(ex2["b1"] - EXCEL_B1) < 5e-5
    pred2000 = predict(ex2["b0"], ex2["b1"], 2000.0)
    results["ex-msp-13-01-002"] = f"{pred2000:.4f}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang, membaca keluaran Excel slide 18):
    # yhat = 98.24833 + 0.10977 x; prediksi rumah 1500 square feet.
    # Hasil: yhat(1500) dari koefisien tercetak Excel.
    # ------------------------------------------------------------------
    pred1500 = predict(EXCEL_B0, EXCEL_B1, 1500.0)
    results["ex-msp-13-01-003"] = f"{pred1500:.4f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian, Adaptasi): jam belajar (X) vs skor (Y), n=6.
    # X: 2,4,5,7,8,10; Y: 55,62,68,74,80,88. Prediksi interpolasi X=6.
    # Hasil: yhat(6).
    # ------------------------------------------------------------------
    ex4 = ols([2, 4, 5, 7, 8, 10], [55, 62, 68, 74, 80, 88])
    pred6 = predict(ex4["b0"], ex4["b1"], 6.0)
    assert abs(pred6 - ex4["ybar"]) < 1e-9  # x0 = xbar -> yhat = ybar (cek garis lewat titik rataan)
    pred9 = predict(ex4["b0"], ex4["b1"], 9.0)
    results["ex-msp-13-01-004"] = f"{pred9:.4f}"

    # ------------------------------------------------------------------
    # Latihan Bagian II (B-16, Adaptasi): biaya iklan (X, juta) vs penjualan
    # (Y, juta), n=5. X: 2,4,6,8,10; Y: 14,19,23,29,33.
    # xbar=6, ybar=23.6, Sxx=40, Sxy=96 -> b1=2.4, b0=9.2. yhat(7)=26. Hasil: yhat(7).
    # ------------------------------------------------------------------
    ex5 = ols([2, 4, 6, 8, 10], [14, 19, 23, 29, 33])
    assert abs(ex5["sxx"] - 40.0) < 1e-9
    assert abs(ex5["sxy"] - 96.0) < 1e-9
    assert abs(ex5["b1"] - 2.4) < 1e-9
    assert abs(ex5["b0"] - 9.2) < 1e-9
    pred7 = predict(ex5["b0"], ex5["b1"], 7.0)
    assert abs(pred7 - 26.0) < 1e-9
    results["ex-msp-13-01-006"] = f"{pred7:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 13.1 (auto-verifiable)
    # ------------------------------------------------------------------
    # msp-13-01-003 (isian t2): X 1,2,3,5; Y 4,6,8,13 -> b1 = 19.75/8.75
    q3 = ols([1, 2, 3, 5], [4, 6, 8, 13])
    assert abs(q3["sxx"] - 8.75) < 1e-9
    assert abs(q3["sxy"] - 19.75) < 1e-9
    results["msp-13-01-003"] = f"{q3['b1']:.2f}"

    # msp-13-01-004 (pg t2): yhat = 10 + 2.5x, x=8 -> 30.00
    q4_pred = predict(10.0, 2.5, 8.0)
    assert abs(q4_pred - 30.0) < 1e-9
    results["msp-13-01-004"] = f"{q4_pred:.2f}"

    # msp-13-01-005 (isian t3): X 2,3,5,6,9; Y 5,7,11,13,20 -> yhat(7)
    q5 = ols([2, 3, 5, 6, 9], [5, 7, 11, 13, 20])
    assert abs(q5["sxx"] - 30.0) < 1e-9
    assert abs(q5["sxy"] - 64.0) < 1e-9
    q5_pred = predict(q5["b0"], q5["b1"], 7.0)
    results["msp-13-01-005"] = f"{q5_pred:.2f}"

    return {
        "verify_map": results,
        "details": {
            "ex1_mudah": ex1,
            "ex2_rumah": {**ex2, "pred2000": pred2000},
            "ex3_excel": {"b0": EXCEL_B0, "b1": EXCEL_B1, "pred1500": pred1500},
            "ex4_ujian": {**ex4, "pred6": pred6, "pred9": pred9},
            "latihan_bagian2": {**ex5, "pred7": pred7},
            "q3": q3,
            "q4": {"b0": 10.0, "b1": 2.5, "pred8": q4_pred},
            "q5": {**q5, "pred7": q5_pred},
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
    ys = np.asarray(ex2["ys"], dtype=float)
    b0, b1 = ex2["b0"], ex2["b1"]

    # ------------------------------------------------------------------
    # Chart 1: diagram pencar rumah + garis OLS + prediksi X=2000
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10.5, 4.6), facecolor=paper, constrained_layout=True)
    ax.set_facecolor(paper)
    xline = np.linspace(1000, 2600, 200)
    ax.plot(xline, b0 + b1 * xline, color=crimson, lw=2.4,
            label=f"Garis OLS: $\\hat{{y}} = {_fmt(b0)} + {_fmt(b1, 5)}x$")
    ax.scatter(xs, ys, color=blue, s=62, zorder=4, label="10 rumah (data slide 15)")
    ax.scatter([ex2["xbar"]], [ex2["ybar"]], color=amber, s=110, marker="D", zorder=5,
               label=f"Titik rataan $(\\bar{{x}}, \\bar{{y}}) = ({_fmt(ex2['xbar'], 0)}, {_fmt(ex2['ybar'], 1)})$")
    ax.scatter([2000.0], [ex2["pred2000"]], color=emerald, s=120, marker="*", zorder=6,
               label=f"Prediksi x=2000: y-duga = {_fmt(ex2['pred2000'])} ($1000-an)")
    ax.plot([2000, 2000], [150, ex2["pred2000"]], color=emerald, lw=1.2, ls="--")
    ax.set_xlim(1000, 2600)
    ax.set_ylim(150, 440)
    ax.set_xlabel("Luas rumah $X$ (square feet)", color=ink)
    ax.set_ylabel("Harga rumah $Y$ ($1000-an)", color=ink)
    ax.set_title("Contoh 2: Diagram Pencar Harga vs Luas Rumah dan Garis Kuadrat Terkecil\n"
                 "Garis melewati titik rataan dan menembus tengah awan titik", fontsize=10,
                 fontweight="bold", color=ink, pad=10)
    ax.legend(fontsize=8.2, frameon=True, facecolor="white", edgecolor=ink, loc="upper left")
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.savefig(out_dir / "regresi-rumah-sebaran-garis.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: residual vertikal (Y - yhat) pada data rumah
    # ------------------------------------------------------------------
    yhat = np.asarray(ex2["yhat"], dtype=float)
    fig, ax = plt.subplots(figsize=(10.5, 4.6), facecolor=paper, constrained_layout=True)
    ax.set_facecolor(paper)
    ax.plot(xline, b0 + b1 * xline, color=crimson, lw=2.4, label="Garis OLS $\\hat{y} = b_0 + b_1 x$")
    for xi, yi, yh in zip(xs, ys, yhat):
        ax.plot([xi, xi], [yh, yi], color=amber, lw=1.6, ls="-", alpha=0.9)
    ax.scatter(xs, ys, color=blue, s=62, zorder=4, label="Harga teramati $Y_i$")
    ax.scatter(xs, yhat, color=emerald, s=44, marker="x", linewidths=1.8, zorder=5,
               label="Harga dugaan $\\hat{y}_i$ pada garis")
    ax.plot([], [], color=amber, lw=1.6, label="Residual $e_i = Y_i - \\hat{y}_i$ (yang dikuadratkan)")
    ax.set_xlim(1000, 2600)
    ax.set_ylim(150, 440)
    ax.set_xlabel("Luas rumah $X$ (square feet)", color=ink)
    ax.set_ylabel("Harga rumah $Y$ ($1000-an)", color=ink)
    ax.set_title("Makna Kuadrat Terkecil: Garis Meminimalkan Jumlah Kuadrat Residual Vertikal\n"
                 "Segmen oranye adalah residual; OLS memilih garis dengan $\\sum e_i^2$ terkecil",
                 fontsize=10, fontweight="bold", color=ink, pad=10)
    ax.legend(fontsize=8.2, frameon=True, facecolor="white", edgecolor=ink, loc="upper left")
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.savefig(out_dir / "regresi-rumah-residual.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 13.1 OLS regression and render charts.")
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
