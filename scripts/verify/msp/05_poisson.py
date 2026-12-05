"""Verifikasi subbab MSP 5.4: Poisson.

Sumber: Chapter 5.pdf hlm. 36-42 (Levine 5e) + blueprint §4 II.2b.
Probabilitas dihitung dengan scipy.stats.poisson dan dicek ulang
dengan rumus manual e^-lambda * lambda^X / X!.
"""
import json
import math
from pathlib import Path

from scipy.stats import poisson


def f4(x):
    return f"{float(x):.4f}"


def poisson_manual(k, lam):
    return math.exp(-lam) * lam**k / math.factorial(k)


def verify():
    # Contoh mudah (hlm. 40): lambda = 0,50, P(X=2)
    p_easy = poisson.pmf(2, 0.5)
    assert abs(p_easy - poisson_manual(2, 0.5)) < 1e-12
    # Contoh sedang (hlm. 39): 5 mobil per menit, P(7 mobil)
    p_cars = poisson.pmf(7, 5)
    assert abs(p_cars - poisson_manual(7, 5)) < 1e-12
    # Contoh ujian: lambda = 3, P(X <= 1) = P(0) + P(1)
    p_le1 = poisson.cdf(1, 3)
    assert abs(p_le1 - (poisson.pmf(0, 3) + poisson.pmf(1, 3))) < 1e-12
    # Bagian II blueprint: helpdesk lambda = 3 per 15 menit
    p4, p0 = poisson.pmf(4, 3), poisson.pmf(0, 3)
    # Konversi interval soal YAML: 12 per jam -> per 15 menit
    lam_conv = 12 * 15 / 60
    assert lam_conv == 3
    return {
        "ex-msp-05-04-001": f4(p_easy),
        "ex-msp-05-04-002": f4(p_cars),
        "ex-msp-05-04-003": f4(p_le1),
        "ex-msp-05-04-006": f"{f4(p4)}, {f4(p0)}",
        "msp-05-04-003": f4(p_cars),
        "msp-05-04-004": f"{lam_conv:g}",
        "msp-05-04-005": f4(p_le1),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    xs = np.arange(0, 13)
    for lam, color in [(0.5, "#2563eb"), (3.0, "#f59e0b"), (5.0, "#dc2626")]:
        ax.plot(xs, poisson.pmf(xs, lam), "o-", color=color, label=f"lambda={lam}")
    ax.set_xticks(xs)
    ax.set_xlabel("X = banyak kejadian dalam satu area kesempatan")
    ax.set_ylabel("P(X)")
    ax.set_title("PMF Poisson: lambda adalah rata-rata sekaligus ragam (hlm. 41-42)")
    ax.legend()
    fig.savefig(out / "poisson-pmf-berbagai-lambda.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
