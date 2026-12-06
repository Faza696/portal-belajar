"""Verification for MSP 13.2 (split from the former 13.2-13.3 file at B-17).

Variasi, determinasi, dan diagnostik regresi linear sederhana, following
Chapter13 fix.ppt slide 24-34:
- Measures of variation: SST = SSR + SSE with SST = sum(Yi - ybar)^2,
  SSR = sum(yhat_i - ybar)^2, SSE = sum(Yi - yhat_i)^2 (slide 24-26).
- Coefficient of determination r^2 = SSR/SST = 1 - SSE/SST (slide 27-31);
  house example (slide 31/33): R Square 0.58082, Standard Error 41.33032,
  SSR 18934.9348, SSE 13665.5652, SST 32600.5000. Slide 28 writes "r2 = -1"
  for the perfect negative case; that is a notation slip in the source --
  r^2 is never negative, r = -1 gives r^2 = 1. Documented in the MDX.
- Standard error of estimate Se = sqrt(SSE/(n-2)) (slide 32-34), in Y units.
- Residual diagnostics (LINE, Durbin-Watson, slide 35-47) moved to
  13_diagnostik-regresi.py (subbab 13.3) at B-17.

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




HOUSE_X = [1400.0, 1600.0, 1700.0, 1875.0, 1100.0, 1550.0, 2350.0, 2450.0, 1425.0, 1700.0]
HOUSE_Y = [245.0, 312.0, 279.0, 308.0, 199.0, 219.0, 405.0, 324.0, 319.0, 255.0]
# Excel output slide 31/33 (Regression Statistics + ANOVA), for cross-checks.
EXCEL_R2 = 0.58082
EXCEL_SE = 41.33032
EXCEL_SSR = 18934.9348
EXCEL_SSE = 13665.5652
EXCEL_SST = 32600.5000
EXCEL_R = 0.76211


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
    # Contoh 3 (sedang, Se rumah slide 32-34): Se + tafsir relatif.
    # Hasil: Se rumah (cocok Excel Standard Error 41.33032, satuan $1000-an).
    # ------------------------------------------------------------------
    assert abs(ex2["se"] - EXCEL_SE) < 5e-6
    results["ex-msp-13-02-003"] = f"{ex2['se']:.4f}"

    # ------------------------------------------------------------------
    # Bagian II (ujian, Adaptasi): jam pelatihan vs skor produktivitas.
    # X 2..12 langkah 2, Y 10,15,16,22,23,29: b1=1.7857, SST=230.8333,
    # SSR=223.2143, SSE=7.6190, r^2=0.9670, Se=1.3801. Hasil: r^2.
    # ------------------------------------------------------------------
    ex5 = regression([2, 4, 6, 8, 10, 12], [10, 15, 16, 22, 23, 29])
    assert abs(ex5["sst"] - 230.8333) < 1e-3
    assert abs(ex5["sse"] - 7.6190) < 1e-3
    results["ex-msp-13-02-005"] = f"{ex5['r2']:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 13.2 (auto-verifiable)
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

    # msp-13-02-005 (isian t3): X 1..5, Y 2,3,5,6,9 -> SSE=1.10,
    # Se = sqrt(1.10/3) = 0.6055 -> 0.61
    q5 = regression([1, 2, 3, 4, 5], [2, 3, 5, 6, 9])
    assert abs(q5["sse"] - 1.10) < 1e-9
    results["msp-13-02-005"] = f"{q5['se']:.2f}"

    return {
        "verify_map": results,
        "details": {
            "ex1_mudah": ex1,
            "ex2_rumah": ex2,
            "ex5_bagian2": ex5,
            "q3": q3,
            "q4": {"sse": 48.0, "n": 8.0, "se": q4_se},
            "q5": q5,
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 13.2 variation and fit measures.")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    out = verify()
    if args.details:
        print(json.dumps(out, indent=2))
    else:
        print(json.dumps(out["verify_map"]))
