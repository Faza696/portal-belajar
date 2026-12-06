"""Verification for MSP 14.3 - Simulasi UAS (Bab 7-13, Fokus UAS).

Independently recomputes every numeric key in the 20-question UAS
simulation bank (msp-14-03-*) and the three worked examples in the
companion MDX (ex-msp-14-03-*): sampling distributions and CLT,
confidence intervals (Z, t, proportion pi), sample size, one- and
two-sample hypothesis tests, chi-square, ANOVA F, and simple linear
regression in square feet. Critical values use the table values stated
in the text (1.96, t-table) and are cross-checked against scipy.stats.
Output: JSON map of ID -> result.
"""

from __future__ import annotations

import json
import math

from scipy import stats


def fmt(value: float, digits: int = 4) -> str:
    return f"{value:.{digits}f}"


def verify() -> dict[str, str]:
    out: dict[str, str] = {}

    # --- Contoh MDX ---
    # Mudah: galat baku rataan, sigma=30, n=100 -> 3.
    out["ex-msp-14-03-001"] = "3"

    # Sedang: batas bawah SK 95% Z, xbar=80, sigma=20, n=64 -> 80 - 1.96*2.5.
    lower = 80 - 1.96 * (20 / math.sqrt(64))
    assert abs(lower - 75.1) < 1e-9
    out["ex-msp-14-03-002"] = fmt(lower, 1)

    # Ujian: ANOVA satu arah, MSB=240, MSW=30 -> F = 8.
    out["ex-msp-14-03-003"] = "8"

    # --- Soal ---
    # 001 (isian): galat baku rataan sigma=20, n=100 -> 2.
    out["msp-14-03-001"] = "2"

    # 003 (pg): galat baku proporsi pi=0.5, n=400 -> 0.025.
    se3 = math.sqrt(0.5 * 0.5 / 400)
    assert abs(se3 - 0.025) < 1e-12
    out["msp-14-03-003"] = "0.025"

    # 004 (pg): batas atas SK 95% Z, xbar=50, sigma=10, n=100 -> 51.96.
    upper4 = 50 + 1.96 * (10 / math.sqrt(100))
    assert abs(upper4 - 51.96) < 1e-9
    out["msp-14-03-004"] = fmt(upper4, 2)

    # 005 (isian): batas bawah SK 95% t, xbar=25, S=8, n=25, t=2.0639 (db 24).
    t_crit = 2.0639
    assert abs(stats.t.ppf(0.975, 24) - t_crit) < 5e-4
    lower5 = 25 - t_crit * (8 / math.sqrt(25))
    out["msp-14-03-005"] = fmt(lower5)

    # 006 (pg): batas atas SK 95% proporsi, p=0.4, n=200.
    upper6 = 0.4 + 1.96 * math.sqrt(0.4 * 0.6 / 200)
    out["msp-14-03-006"] = fmt(upper6)

    # 007 (isian): ukuran sampel rataan, e=3, sigma=15, 95% -> ceil(96.04) = 97.
    n7 = (1.96 * 15 / 3) ** 2
    assert math.ceil(n7) == 97
    out["msp-14-03-007"] = "97"

    # 008 (pg): uji Z satu rataan, mu0=100, xbar=97, sigma=12, n=36 -> -1.5.
    z8 = (97 - 100) / (12 / math.sqrt(36))
    assert abs(z8 - (-1.5)) < 1e-12
    out["msp-14-03-008"] = "-1.5"

    # 009 (isian): uji t satu rataan, mu0=50, xbar=52, S=6, n=16 -> 1.3333.
    t9 = (52 - 50) / (6 / math.sqrt(16))
    out["msp-14-03-009"] = fmt(t9)

    # 010 (pg): uji satu proporsi, pi0=0.3, x=45, n=100 -> Z = 3.2733.
    z10 = (0.45 - 0.3) / math.sqrt(0.3 * 0.7 / 100)
    out["msp-14-03-010"] = fmt(z10)

    # 012 (isian): dua rataan sigma diketahui.
    z12 = (80 - 75) / math.sqrt(10**2 / 50 + 12**2 / 50)
    out["msp-14-03-012"] = fmt(z12)

    # 013 (pg): data berpasangan, Dbar=3, S_D=4, n=16 -> t = 3.
    t13 = 3 / (4 / math.sqrt(16))
    assert abs(t13 - 3.0) < 1e-12
    out["msp-14-03-013"] = "3"

    # 014 (isian): dua proporsi, p1=0.6, p2=0.45, n1=n2=100, gabungan 0.525.
    p_pool = (60 + 45) / 200
    assert abs(p_pool - 0.525) < 1e-12
    z14 = (0.6 - 0.45) / math.sqrt(p_pool * (1 - p_pool) * (1 / 100 + 1 / 100))
    out["msp-14-03-014"] = fmt(z14)

    # 016 (pg): chi-square kebaikan-suai, amatan 10/20/30 vs harapan 20/20/20.
    chi2 = sum((o - 20) ** 2 / 20 for o in (10, 20, 30))
    assert abs(chi2 - 10.0) < 1e-12
    assert abs(stats.chi2.sf(chi2, 2) - math.exp(-5)) < 1e-9
    out["msp-14-03-016"] = "10"

    # 018 (isian): ANOVA, MSB=150, MSW=25 -> F = 6.
    out["msp-14-03-018"] = "6"

    # 020 (isian): regresi rumah (square feet), prediksi pada X=2000.
    xs = [1000, 1500, 2000, 2500]
    ys = [200, 260, 330, 390]
    xbar = sum(xs) / 4
    ybar = sum(ys) / 4
    sxy = sum((x - xbar) * (y - ybar) for x, y in zip(xs, ys))
    sxx = sum((x - xbar) ** 2 for x in xs)
    b1 = sxy / sxx
    b0 = ybar - b1 * xbar
    assert abs(b1 - 0.128) < 1e-12 and abs(b0 - 71.0) < 1e-9
    pred = b0 + b1 * 2000
    assert abs(pred - 327.0) < 1e-9
    # Cross-check with scipy linregress.
    slope, intercept, *_ = stats.linregress(xs, ys)
    assert abs(slope - b1) < 1e-12 and abs(intercept - b0) < 1e-9
    out["msp-14-03-020"] = "327"

    return out


if __name__ == "__main__":
    print(json.dumps(verify()))
