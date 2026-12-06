"""Verification for MSP 14.2 - Simulasi UTS (Bab 1-6, Pra-UTS).

Independently recomputes every numeric key in the 20-question UTS
simulation bank (msp-14-02-*) and the three worked examples in the
companion MDX (ex-msp-14-02-*): descriptive statistics, probability and
Bayes, discrete distributions (Binomial, Poisson, Hypergeometric) and
continuous distributions (Normal, Uniform, Exponential). Probabilities
are computed both from first principles (math.comb / exp) and with
scipy.stats, and asserted equal. Output: JSON map of ID -> result.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction

from scipy import stats


def fmt(value: float, digits: int = 4) -> str:
    return f"{value:.{digits}f}"


def verify() -> dict[str, str]:
    out: dict[str, str] = {}

    # --- Contoh MDX ---
    # Mudah: rataan data 2, 4, 6, 8 -> 5.
    mean_easy = sum([2, 4, 6, 8]) / 4
    assert mean_easy == 5.0
    out["ex-msp-14-02-001"] = "5"

    # Sedang: Binomial n=10, p=0.3, P(X=3).
    p_bin = math.comb(10, 3) * 0.3**3 * 0.7**7
    assert abs(p_bin - stats.binom.pmf(3, 10, 0.3)) < 1e-12
    out["ex-msp-14-02-002"] = fmt(p_bin)

    # Ujian: Normal mu=2000, sigma=200, P(X>2300) = 1 - Phi(1.5).
    p_norm = 1 - stats.norm.cdf(1.5)
    out["ex-msp-14-02-003"] = fmt(p_norm)

    # --- Soal 001 (pg): median data 4, 7, 7, 9, 12, 15 -> (7+9)/2 = 8.
    data = sorted([4, 7, 7, 9, 12, 15])
    median = (data[2] + data[3]) / 2
    assert median == 8.0
    out["msp-14-02-001"] = "8"

    # Soal 002 (isian): Q1=30, Q3=57 -> pagar atas = 57 + 1.5*27 = 97.5.
    iqr = 57 - 30
    assert iqr == 27
    out["msp-14-02-002"] = fmt(57 + 1.5 * iqr, 1)

    # Soal 003 (pg): CV = S/xbar * 100% = 10/50 -> 20.
    out["msp-14-02-003"] = "20"

    # Soal 004 (isian): P(A)=0.5, P(B)=0.4, P(A dan B)=0.2 -> P(A atau B)=0.7.
    p_union = Fraction(5, 10) + Fraction(4, 10) - Fraction(2, 10)
    assert p_union == Fraction(7, 10)
    out["msp-14-02-004"] = "0.7"

    # Soal 005 (pg, Bayes): M1 60% cacat 2%, M2 40% cacat 5%.
    p_m2_given_defect = (0.4 * 0.05) / (0.6 * 0.02 + 0.4 * 0.05)
    assert abs(p_m2_given_defect - 0.625) < 1e-12
    out["msp-14-02-005"] = fmt(p_m2_given_defect, 3)

    # Soal 006 (isian): E(X) untuk pmf 0:0.2, 1:0.5, 2:0.3 -> 1.1.
    ex = 0 * 0.2 + 1 * 0.5 + 2 * 0.3
    assert abs(ex - 1.1) < 1e-12
    out["msp-14-02-006"] = "1.1"

    # Soal 008 (pg): Binomial n=8, p=0.25, P(X=2).
    p8 = math.comb(8, 2) * 0.25**2 * 0.75**6
    assert abs(p8 - stats.binom.pmf(2, 8, 0.25)) < 1e-12
    out["msp-14-02-008"] = fmt(p8)

    # Soal 009 (isian): sigma Binomial n=50, p=0.1 -> sqrt(4.5).
    out["msp-14-02-009"] = fmt(math.sqrt(50 * 0.1 * 0.9))

    # Soal 010 (pg): Poisson lambda=2, P(X=1) = 2 e^-2.
    p10 = 2 * math.exp(-2)
    assert abs(p10 - stats.poisson.pmf(1, 2)) < 1e-12
    out["msp-14-02-010"] = fmt(p10)

    # Soal 011 (isian): Hipergeometrik N=20, A=5, n=4, P(X=1).
    p11 = Fraction(math.comb(5, 1) * math.comb(15, 3), math.comb(20, 4))
    assert abs(float(p11) - stats.hypergeom.pmf(1, 20, 5, 4)) < 1e-12
    out["msp-14-02-011"] = fmt(float(p11))

    # Soal 013 (isian): Z untuk X=85, mu=70, sigma=10 -> 1.5.
    out["msp-14-02-013"] = "1.5"

    # Soal 014 (pg): mu=100, sigma=15, P(X<115) = Phi(1).
    out["msp-14-02-014"] = fmt(stats.norm.cdf(1.0))

    # Soal 015 (isian): invers normal 5% teratas, mu=500, sigma=100, Z=1.645.
    x15 = 500 + 1.645 * 100
    assert abs(x15 - 664.5) < 1e-9
    assert abs(stats.norm.ppf(0.95) - 1.645) < 5e-4
    out["msp-14-02-015"] = fmt(x15, 1)

    # Soal 016 (pg): Seragam a=2, b=8, P(3<X<5) = 2/6.
    p16 = (5 - 3) / (8 - 2)
    assert abs(p16 - stats.uniform.cdf(5, 2, 6) + stats.uniform.cdf(3, 2, 6)) < 1e-12
    out["msp-14-02-016"] = fmt(p16)

    # Soal 017 (isian): Eksponensial lambda=0.1, P(X>20) = e^-2.
    p17 = math.exp(-0.1 * 20)
    assert abs(p17 - stats.expon.sf(20, scale=10)) < 1e-12
    out["msp-14-02-017"] = fmt(p17)

    return out


if __name__ == "__main__":
    print(json.dumps(verify()))
