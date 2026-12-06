"""Verifikasi subbab MSP 6.4: Sebaran Eksponensial.

Sumber: Chapter 6.pdf hlm. 38-40 (Levine 5e) + blueprint §4 II.5b.
Dihitung dengan scipy.stats.expon dan rumus deck P(X<x) = 1 - e^(-lambda x).
"""
import json
import math
from pathlib import Path

from scipy.stats import expon


def f4(x):
    return f"{float(x):.4f}"


def verify():
    # Contoh deck (hlm. 40): lambda=15/jam, P(waktu < 3 menit = 0,05 jam)
    p_deck = 1 - math.exp(-15 * 0.05)
    assert abs(p_deck - expon.cdf(0.05, scale=1 / 15)) < 1e-12
    # Bagian II blueprint II.5b: server lambda=0,02 per hari
    p_gt30 = math.exp(-0.02 * 30)
    p_lt10 = 1 - math.exp(-0.02 * 10)
    mean_srv = 1 / 0.02
    assert abs(p_gt30 - expon.sf(30, scale=1 / 0.02)) < 1e-12
    assert abs(p_lt10 - expon.cdf(10, scale=1 / 0.02)) < 1e-12
    return {
        "ex-msp-06-04-001": f4(p_deck),
        "ex-msp-06-04-002": f4(p_lt10),
        "ex-msp-06-04-003": f4(p_gt30),
        "ex-msp-06-04-006": f"{f4(p_gt30)}, {f4(p_lt10)}",
        "msp-06-04-001": f4(p_lt10),
        "msp-06-04-003": f4(p_gt30),
        "msp-06-04-004": f4(p_deck),
        "msp-06-04-005": f"{mean_srv:.0f}",
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    x = np.linspace(0, 200, 400)
    ax.plot(x, expon.pdf(x, scale=1 / 0.02), color="#dc2626")
    ax.fill_between(x, expon.pdf(x, scale=1 / 0.02), where=(x >= 30),
                    color="#dc2626", alpha=0.35)
    ax.set_title("Eksponensial lambda=0,02/hari: luas ekor X>30 = 0,5488 (hlm. 39)")
    ax.set_xlabel("X = waktu antar-kejadian (hari)")
    ax.set_ylabel("f(X)")
    fig.savefig(out / "eksponensial-densitas-dan-ekor.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
