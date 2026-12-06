"""Verifikasi subbab MSP 5.5: hipergeometrik dan perbandingan sebaran.

Sumber: Chapter 5.pdf hlm. 43-47 (Levine 5e) + blueprint §4 I.3 & II.3.
Probabilitas dihitung dengan scipy.stats.hypergeom dan dicek ulang
dengan kombinasi eksak C(A,X) C(N-A,n-X) / C(N,n). Ragam memakai
faktor koreksi populasi terbatas (FKT) (N-n)/(N-1) (hlm. 46).
"""
import json
import math
from fractions import Fraction
from math import comb
from pathlib import Path

from scipy.stats import binom, hypergeom


def f4(x):
    return f"{float(x):.4f}"


def hyper_exact(k, N, A, n):
    return Fraction(comb(A, k) * comb(N - A, n - k), comb(N, n))


def hyper_moments(N, A, n):
    mu = Fraction(n * A, N)
    var = Fraction(n * A * (N - A), N * N) * Fraction(N - n, N - 1)
    return mu, var


def verify():
    # Contoh mudah (hlm. 47): komputer N=10, A=4, n=3, P(X=2)
    p_deck = hypergeom.pmf(2, 10, 4, 3)
    assert abs(p_deck - float(hyper_exact(2, 10, 4, 3))) < 1e-12
    # Contoh sedang: mean/ragam/sigma contoh deck yang sama
    mu_d, var_d = hyper_moments(10, 4, 3)
    # Contoh ujian: lot N=15, A=5, n=4, P(X>=1) = 1 - P(X=0)
    p_ge1 = 1 - hypergeom.pmf(0, 15, 5, 4)
    assert abs(p_ge1 - float(1 - hyper_exact(0, 15, 5, 4))) < 1e-12
    # Bagian II blueprint: farmasi N=12, A=4, n=3 + FKT
    p_farm = hypergeom.pmf(2, 12, 4, 3)
    mu_f, var_f = hyper_moments(12, 4, 3)
    fkt = Fraction(12 - 3, 12 - 1)
    assert fkt == Fraction(9, 11)
    # Pembanding binomial (dengan pengembalian, p = A/N = 1/3) untuk grafik
    p_binom_approx = binom.pmf(2, 3, 1 / 3)
    assert abs(p_binom_approx - 0.2222222222) < 1e-9
    return {
        "ex-msp-05-05-001": f"{p_deck:g}",
        "ex-msp-05-05-002": f"{float(mu_d):g}, {float(var_d):g}, {f4(math.sqrt(float(var_d)))}",
        "ex-msp-05-05-003": f4(p_ge1),
        "ex-msp-05-05-006": (
            f"{f4(p_farm)}, {float(mu_f):g}, {f4(float(var_f))}, "
            f"{f4(math.sqrt(float(var_f)))}"
        ),
        "msp-05-05-003": f"{p_deck:g}",
        "msp-05-05-004": f"{float(mu_f):g}",
        "msp-05-05-005": f4(math.sqrt(float(var_f))),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # Hipergeometrik farmasi (N=12, A=4, n=3) vs binomial pendekatan (n=3, p=1/3)
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    xs = np.arange(0, 4)
    ax.bar(xs - 0.2, hypergeom.pmf(xs, 12, 4, 3), width=0.4,
           label="Hipergeometrik N=12, A=4, n=3 (tanpa pengembalian)", color="#2563eb")
    ax.bar(xs + 0.2, binom.pmf(xs, 3, 1 / 3), width=0.4,
           label="Binomial n=3, p=1/3 (dengan pengembalian)", color="#f59e0b")
    ax.set_xticks(xs)
    ax.set_xlabel("X = banyak sukses dalam sampel")
    ax.set_ylabel("P(X)")
    ax.set_title("Tanpa pengembalian mengubah peluang: hipergeometrik vs binomial")
    ax.legend()
    fig.savefig(out / "hipergeometrik-vs-binomial.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
