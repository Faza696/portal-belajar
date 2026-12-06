"""Verifikasi subbab MSP 6.3: Sebaran Seragam Kontinu.

Sumber: Chapter 6.pdf hlm. 34-37 (Levine 5e) + blueprint §4 II.5a.
Dihitung dengan scipy.stats.uniform dan rumus deck:
f(X) = 1/(b-a), mu = (a+b)/2, sigma = sqrt((b-a)^2/12).
"""
import json
import math
from pathlib import Path

from scipy.stats import uniform


def f4(x):
    return f"{float(x):.4f}"


def verify():
    # Contoh deck (hlm. 37): 2 <= X <= 6
    f_deck = 1 / (6 - 2)
    mu_deck = (2 + 6) / 2
    sd_deck = math.sqrt((6 - 2) ** 2 / 12)
    p_deck = uniform.cdf(5, 2, 4) - uniform.cdf(3, 2, 4)
    # Bagian II blueprint II.5a: server a=10, b=50
    f_srv = 1 / (50 - 10)
    mu_srv = (10 + 50) / 2
    sd_srv = math.sqrt((50 - 10) ** 2 / 12)
    p_srv = uniform.cdf(40, 10, 40) - uniform.cdf(20, 10, 40)
    return {
        "ex-msp-06-03-001": f"{f_deck:.2f}, {mu_deck:.0f}, {f4(sd_deck)}",
        "ex-msp-06-03-002": f4(p_deck),
        "ex-msp-06-03-003": f"{f_srv:.3f}, {mu_srv:.0f}, {f4(sd_srv)}",
        "ex-msp-06-03-006": f"{f_srv:.3f}, {mu_srv:.0f}, {f4(sd_srv)}, {f4(p_srv)}",
        "msp-06-03-001": f"{f_srv:.3f}",
        "msp-06-03-003": f"{mu_srv:.0f}",
        "msp-06-03-004": f4(p_srv),
        "msp-06-03-005": f4(sd_srv),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    x = np.linspace(10, 50, 200)
    ax.plot(x, uniform.pdf(x, 10, 40), color="#2563eb")
    ax.fill_between(x, uniform.pdf(x, 10, 40), where=(x >= 20) & (x <= 40),
                    color="#2563eb", alpha=0.35)
    ax.set_title("Seragam kontinu a=10, b=50: f(X)=0,025; luas 20-40 = 0,5 (hlm. 35-37)")
    ax.set_xlabel("X")
    ax.set_ylabel("f(X)")
    fig.savefig(out / "seragam-densitas-dan-luas.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
