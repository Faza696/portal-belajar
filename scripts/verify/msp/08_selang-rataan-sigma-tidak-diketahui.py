"""Verification for MSP 8.3.

Selang kepercayaan rataan satu populasi dengan sigma tidak diketahui
(distribusi t Student), following Chapter 7 (1)_merged.pdf
hlm. 52-58 / Chapter08.ppt slide 15-21 and Pendugaan parameter.ppt
slide 6-10:
- CI for mu, sigma unknown: xbar +- t_{a/2,n-1} * S/sqrt(n),
  df = n-1 (hlm. 52-58; n=25, xbar=50, S=8, df=24, t=2.0639,
  95% CI (46.698, 53.302)).
- t curve is bell-shaped with thicker tails than Z; critical values
  read by upper-tail area and df (hlm. 54-57).
Split from the former combined 8.1-8.3 script in batch B-11.
Charts for this subchapter are rendered by
08_selang-kepercayaan-rataan.py (selang-rataan-kurva-z-t.png,
selang-rataan-lebar-tingkat.png) and shared with 8.2.
"""

from __future__ import annotations

import argparse
import json
from typing import Any

import numpy as np
from scipy import stats


def ci_t_summary(xbar: float, s: float, n: int, conf: float = 0.95) -> dict[str, Any]:
    alpha = 1.0 - conf
    df = n - 1
    tcrit = float(stats.t.ppf(1.0 - alpha / 2.0, df))
    se = s / float(np.sqrt(n))
    margin = tcrit * se
    return {
        "xbar": float(xbar), "s": float(s), "n": float(n), "df": float(df),
        "conf": float(conf), "alpha": float(alpha), "crit": tcrit,
        "se": float(se), "margin": float(margin),
        "lo": float(xbar - margin), "hi": float(xbar + margin),
        "width": float(2.0 * margin),
    }


def ci_t_raw(data: list[float], conf: float = 0.95) -> dict[str, Any]:
    x = np.asarray(data, dtype=float)
    n = len(x)
    xbar = float(np.mean(x))
    s = float(np.std(x, ddof=1))
    out = ci_t_summary(xbar, s, n, conf)
    out["data"] = [float(v) for v in x]
    out["sum"] = float(np.sum(x))
    out["sumsq_dev"] = float(np.sum((x - xbar) ** 2))
    lo2, hi2 = stats.t.interval(conf, n - 1, loc=xbar, scale=s / np.sqrt(n))
    assert abs(float(lo2) - out["lo"]) < 1e-9
    assert abs(float(hi2) - out["hi"]) < 1e-9
    return out


def ci_z(xbar: float, sigma: float, n: int, conf: float = 0.95) -> dict[str, Any]:
    alpha = 1.0 - conf
    zcrit = float(stats.norm.ppf(1.0 - alpha / 2.0))
    se = sigma / float(np.sqrt(n))
    margin = zcrit * se
    return {
        "xbar": float(xbar), "sigma": float(sigma), "n": float(n),
        "conf": float(conf), "alpha": float(alpha), "crit": zcrit,
        "se": float(se), "margin": float(margin),
        "lo": float(xbar - margin), "hi": float(xbar + margin),
        "width": float(2.0 * margin),
    }


# Lecturer table anchors (hlm. 58).
N25_TCRIT = 2.0639
N25_LO, N25_HI = 46.698, 53.302


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # Contoh 1 (mudah): n=16, xbar=30, S=4, 95% -> lo 27.87 (2dp).
    ex1 = ci_t_summary(30.0, 4.0, 16, 0.95)
    results["ex-msp-08-03-001"] = f"{ex1['lo']:.2f}"

    # Contoh 2 (sedang, Sumber n=25 hlm. 58). Hasil: batas bawah 3 desimal.
    ex2 = ci_t_summary(50.0, 8.0, 25, 0.95)
    assert abs(ex2["crit"] - N25_TCRIT) < 5e-5
    assert abs(ex2["lo"] - N25_LO) < 5e-4
    assert abs(ex2["hi"] - N25_HI) < 5e-4
    results["ex-msp-08-03-002"] = f"{ex2['lo']:.3f}"

    # Contoh 3 (ujian, data mentah n=9). Hasil: batas atas 4 desimal.
    ex3 = ci_t_raw([12, 15, 14, 13, 16, 15, 14, 13, 15], 0.95)
    ex3_z = ci_z(ex3["xbar"], ex3["s"], 9, 0.95)
    assert ex3["width"] > ex3_z["width"]  # t wider than (incorrect) Z
    results["ex-msp-08-03-003"] = f"{ex3['hi']:.4f}"

    # Bagian II (farmasi): n=12, xbar=98.5, S=3.6, 95% (db 11).
    b2 = ci_t_summary(98.5, 3.6, 12, 0.95)
    results["ex-msp-08-03-005"] = f"{b2['margin']:.2f}, {b2['lo']:.2f}, {b2['hi']:.2f}"

    # Soal 003 (isian t2): margin n=25 -> 3.30 (2dp).
    results["msp-08-03-003"] = f"{ex2['margin']:.2f}"

    # Soal 004 (pg t2, lama 08-01-004): batas atas n=16 -> 32.13.
    results["msp-08-03-004"] = f"{ex1['hi']:.2f}"

    # Soal 005 (isian t3, lama 08-01-005): margin t 99%, n=10, S=5 -> 5.14.
    q5 = ci_t_summary(0.0, 5.0, 10, 0.99)
    results["msp-08-03-005"] = f"{q5['margin']:.2f}"

    return {
        "verify_map": results,
        "details": {
            "ex1_mudah_n16": ex1,
            "ex2_n25_t": ex2,
            "ex3_ujian_raw_t": ex3, "ex3_wrong_z": ex3_z,
            "b2_farmasi": b2,
            "q5": q5,
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Verify MSP 8.3 mean CI with sigma unknown (t).")
    parser.add_argument("--render-charts", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    out = verify()
    if args.details:
        print(json.dumps(out, indent=2))
    else:
        print(json.dumps(out["verify_map"]))
    if args.render_charts:
        print("Charts for 8.3 are rendered by 08_selang-kepercayaan-rataan.py")
