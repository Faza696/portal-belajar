"""Verifikasi subbab MSP 5.3: kombinasi dan binomial.

Sumber: Chapter 5.pdf hlm. 22-35 (Levine 5e) + blueprint §4 II.2a.
Probabilitas dihitung dengan scipy.stats.binom dan dicek ulang dengan
Fraction eksak (kombinasi x p^X (1-p)^(n-X)).
"""
import json
import math
from fractions import Fraction
from math import comb
from pathlib import Path

from scipy.stats import binom


def f4(x):
    return f"{float(x):.4f}"


def binom_exact(k, n, p_frac):
    return Fraction(comb(n, k)) * p_frac**k * (1 - p_frac) ** (n - k)


def verify():
    # Contoh mudah (hlm. 30): 1 sukses dari 5 observasi, p = 0,1
    p1_scipy = binom.pmf(1, 5, 0.1)
    p1_exact = binom_exact(1, 5, Fraction(1, 10))
    assert abs(p1_scipy - float(p1_exact)) < 1e-12
    # Contoh sedang (hlm. 31): 2 komputer cacat dari 10, p = 0,02
    p2 = binom.pmf(2, 10, 0.02)
    # Contoh ujian (hlm. 33-34): tabel n=10, p=0,35, X=3 + mean/simpangan baku
    p3 = binom.pmf(3, 10, 0.35)
    mu3, sd3 = 10 * 0.35, math.sqrt(10 * 0.35 * 0.65)
    # Karakteristik deck (hlm. 35): n=5, p=0,1 dan p=0,5
    assert f4(math.sqrt(5 * 0.1 * 0.9)) == "0.6708"
    assert f4(math.sqrt(5 * 0.5 * 0.5)) == "1.1180"
    # Kombinasi es krim (hlm. 28): C(31,3)
    assert comb(31, 3) == 4495
    # Bagian II blueprint: e-commerce n=10, p=0,05
    p_bp = binom.pmf(2, 10, 0.05)
    mu_bp, sd_bp = 10 * 0.05, math.sqrt(10 * 0.05 * 0.95)
    # Soal YAML
    y3 = binom.pmf(2, 5, 0.5)
    return {
        "ex-msp-05-03-001": "0.32805",
        "ex-msp-05-03-002": f4(p2),
        "ex-msp-05-03-003": f"{f4(p3)}, {mu3:g}, {f4(sd3)}",
        "ex-msp-05-03-006": f"{f4(p_bp)}, {mu_bp:g}, {f4(sd_bp)}",
        "msp-05-03-003": f"{y3:g}",
        "msp-05-03-004": f"{20 * 0.3:g}",
        "msp-05-03-005": f4(p3),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # PNG 1: pmf binomial n=10 untuk p = 0,1 / 0,5 / 0,9
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    xs = np.arange(0, 11)
    for p, color in [(0.1, "#2563eb"), (0.5, "#f59e0b"), (0.9, "#dc2626")]:
        ax.plot(xs, binom.pmf(xs, 10, p), "o-", color=color, label=f"n=10, p={p}")
    ax.set_xticks(xs)
    ax.set_xlabel("X = banyak sukses")
    ax.set_ylabel("P(X)")
    ax.set_title("PMF binomial n=10: p menggeser pusat distribusi ke np")
    ax.legend()
    fig.savefig(out / "binomial-pmf-berbagai-p.png", dpi=160)
    plt.close(fig)

    # PNG 2: bentuk deck hlm. 32/35 — n=5, p=0,1 vs p=0,5
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.8), layout="constrained")
    xs5 = np.arange(0, 6)
    axes[0].bar(xs5, binom.pmf(xs5, 5, 0.1), color="#2563eb", width=0.55)
    axes[0].set_title("n=5, p=0,1 (mu=0,5; sigma=0,6708)")
    axes[1].bar(xs5, binom.pmf(xs5, 5, 0.5), color="#f59e0b", width=0.55)
    axes[1].set_title("n=5, p=0,5 (mu=2,5; sigma=1,1180)")
    for ax in axes:
        ax.set_xticks(xs5)
        ax.set_xlabel("X")
        ax.set_ylabel("P(X)")
        ax.set_ylim(0, 0.62)
    fig.suptitle("Bentuk binomial bergantung pada n dan p (hlm. 32 dan 35)")
    fig.savefig(out / "binomial-bentuk-np.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
