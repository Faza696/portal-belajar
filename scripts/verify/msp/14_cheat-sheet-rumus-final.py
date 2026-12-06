"""Verification for MSP 14.1 - Cheat Sheet Rumus Final.

Computes the numeric anchors used in the cheat-sheet MDX examples and in the
six companion practice questions (msp-14-01-*): standard error of the mean,
one-sample Z test statistic, 95% CI upper bound for a proportion (pi),
standard error of a proportion, and a second one-sample Z. Cross-checked
with scipy.stats. Output: JSON map of ID -> result string.
"""

from __future__ import annotations

import json
import math

from scipy import stats


def fmt(value: float, digits: int = 4) -> str:
    return f"{value:.{digits}f}"


def verify() -> dict[str, str]:
    out: dict[str, str] = {}

    # Contoh mudah: galat baku rataan, sigma = 12, n = 36 -> 12/6 = 2.
    se_mean = 12 / math.sqrt(36)
    assert abs(se_mean - 2.0) < 1e-12
    out["ex-msp-14-01-001"] = "2"

    # Contoh sedang: uji Z satu rataan, xbar = 48.5, mu0 = 50, sigma = 6, n = 36.
    z = (48.5 - 50) / (6 / math.sqrt(36))
    assert abs(z - (-1.5)) < 1e-12
    out["ex-msp-14-01-002"] = "-1.5"

    # Contoh ujian: batas atas SK 95% proporsi, p = 0.35, n = 400.
    p, n = 0.35, 400
    se_p = math.sqrt(p * (1 - p) / n)
    upper = p + stats.norm.ppf(0.975) * se_p
    # Cross-check with the table value 1.96 used in the text.
    upper_table = p + 1.96 * se_p
    assert abs(upper - upper_table) < 5e-5
    out["ex-msp-14-01-003"] = fmt(upper_table)

    # Soal 003 (isian): galat baku proporsi, pi = 0.2, n = 100 -> 0.04.
    se_prop = math.sqrt(0.2 * 0.8 / 100)
    assert abs(se_prop - 0.04) < 1e-12
    out["msp-14-01-003"] = "0.04"

    # Soal 005 (isian): uji Z satu rataan, mu0 = 60, xbar = 63, sigma = 9, n = 81.
    z2 = (63 - 60) / (9 / math.sqrt(81))
    assert abs(z2 - 3.0) < 1e-12
    out["msp-14-01-005"] = "3"

    return out


if __name__ == "__main__":
    print(json.dumps(verify()))
