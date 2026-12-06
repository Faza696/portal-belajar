"""Verifikasi subbab MSP 7.4: Distribusi Proporsi Sampel.

Sumber: Chapter 7 (1)_merged.pdf hlm. 32-37 (Levine 5e) + Chapter07.ppt
slide 32-37. Contoh Proposition A (hlm. 34-36): pi=0,4, n=200,
sigma_p = sqrt(0,4*0,6/200) = 0,03464; Z atas = 1,44 (tabel) sehingga
P(0,40 <= p <= 0,45) = 0,4251. Nilai tabel dosen dipakai bila berbeda dari
hitung presisi penuh karena pembulatan Z (docs/04). Notasi terkunci:
pi = proporsi populasi, p = proporsi sampel (konvensi Levine/deck).
"""
import json
import math
from pathlib import Path

from scipy.stats import norm


def f4(x):
    return f"{float(x):.4f}"


def verify():
    # Contoh mudah (hlm. 33-35): sigma_p untuk pi=0,4, n=200
    sp_deck = math.sqrt(0.4 * (1 - 0.4) / 200)
    assert abs(sp_deck - 0.03464101615137755) < 1e-12

    # Contoh sedang (hlm. 34-36): P(0,40 <= p <= 0,45), tabel Z=1,44
    z_deck = (0.45 - 0.40) / sp_deck            # 1,4434 -> tabel 1,44
    p_deck = norm.cdf(1.44) - 0.5               # 0,4251 (nilai tabel deck)
    assert abs(z_deck - 1.4434) < 0.001
    assert abs((norm.cdf(z_deck) - 0.5) - p_deck) < 0.001  # selisih hanya pembulatan tabel

    # Contoh ujian (buatan): pi=0,10, n=400 -> P(p > 0,13); Z=2,00 -> 0,0228
    sp_u = math.sqrt(0.10 * 0.90 / 400)
    z_u = (0.13 - 0.10) / sp_u
    p_u = 1 - norm.cdf(z_u)
    assert abs(sp_u - 0.015) < 1e-12 and abs(z_u - 2.0) < 1e-9

    # Bagian II (buatan, konversi e-commerce): pi=0,25, n=600 -> P(p > 0,28)
    sp_ec = math.sqrt(0.25 * 0.75 / 600)        # 0,0177
    z_ec = (0.28 - 0.25) / sp_ec                # 1,697 -> tabel 1,70
    p_ec = 1 - norm.cdf(1.70)                   # 0,0446 (nilai tabel)
    assert abs(z_ec - 1.6971) < 0.001
    assert abs((1 - norm.cdf(z_ec)) - p_ec) < 0.001
    assert 600 * 0.25 >= 5 and 600 * 0.75 >= 5  # syarat aproksimasi normal

    # Soal YAML
    sp_y003 = math.sqrt(0.3 * 0.7 / 100)                    # msp-07-04-003 -> 0,0458
    sp_y004 = math.sqrt(0.5 * 0.5 / 400)                    # msp-07-04-004: Z p=0,55
    z_y004 = (0.55 - 0.5) / sp_y004                         # -> 2,0
    sp_y005 = math.sqrt(0.6 * 0.4 / 150)                    # msp-07-04-005: P(p<0,54)
    p_y005 = norm.cdf((0.54 - 0.6) / sp_y005)               # Z=-1,5 -> 0,0668
    assert abs(sp_y004 - 0.025) < 1e-12 and abs(sp_y005 - 0.04) < 1e-12

    return {
        "ex-msp-07-04-001": f4(sp_deck),
        "ex-msp-07-04-002": f4(p_deck),
        "ex-msp-07-04-003": f4(p_u),
        "ex-msp-07-04-005": f"{f4(sp_ec)}, {f4(p_ec)}",
        "msp-07-04-003": f4(sp_y003),
        "msp-07-04-004": f"{z_y004:.1f}",
        "msp-07-04-005": f4(p_y005),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from scipy.stats import binom

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # PNG 1: binomial (n=200, pi=0,4) pada skala p vs aproksimasi normal (hlm. 34-36)
    n, pi = 200, 0.4
    sp = math.sqrt(pi * (1 - pi) / n)
    x_counts = np.arange(55, 106)
    p_vals = x_counts / n
    pmf = binom.pmf(x_counts, n, pi)
    fig, ax = plt.subplots(figsize=(9, 4.2), layout="constrained")
    ax.bar(p_vals, pmf, width=1 / n, color="#93c5fd", edgecolor="#2563eb", label="Binomial eksak (X/n)")
    xs = np.linspace(0.27, 0.53, 400)
    ax.plot(xs, norm.pdf(xs, pi, sp) / n, color="#dc2626", lw=2, label="Aproksimasi normal N(pi, sigma_p)")
    shade = (xs >= 0.40) & (xs <= 0.45)
    ax.fill_between(xs, norm.pdf(xs, pi, sp) / n, where=shade, color="#dc2626", alpha=0.3)
    ax.annotate("P(0,40 <= p <= 0,45) = 0,4251", (0.425, 0.030), ha="center", fontsize=9, color="#991b1b")
    ax.set_xlabel("Proporsi sampel p")
    ax.set_ylabel("Peluang")
    ax.set_title("Distribusi p: binomial n=200, pi=0,4 dan aproksimasi normalnya (hlm. 34-36)")
    ax.legend(loc="upper left")
    fig.savefig(out / "proporsi-sampel-aproksimasi-normal.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
