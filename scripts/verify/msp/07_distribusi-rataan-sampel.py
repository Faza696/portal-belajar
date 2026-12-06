"""Verifikasi subbab MSP 7.2: Distribusi Rataan Sampel.

Sumber: Chapter 7 (1)_merged.pdf hlm. 14-25 (Levine 5e) + Chapter07.ppt
slide 14-25. Enumerasi populasi N=4 (18, 20, 22, 24), n=2 dengan
pengembalian (hlm. 15-20) dihitung ulang penuh: mu=21, sigma=sqrt(5)=2,2361;
16 rataan sampel berpusat 21 dengan sigma_Xbar=sqrt(2,5)=1,5811 (deck
menulis 1,58) dan cocok dengan sigma/sqrt(n) (hlm. 21).
Catatan: ekstrak hlm. 17 menulis pasangan "29,20" — tabel rataan di bawahnya
menunjukkan 20, jadi itu salah ketik ekstrak; skrip memakai 20,20.
"""
import json
import math
from collections import Counter
from pathlib import Path

from scipy.stats import norm


def f4(x):
    return f"{float(x):.4f}"


def verify():
    # Contoh mudah (hlm. 15-20): enumerasi penuh populasi kecil
    pop = [18, 20, 22, 24]
    mu = sum(pop) / len(pop)
    var = sum((x - mu) ** 2 for x in pop) / len(pop)
    sigma = math.sqrt(var)
    means = [(a + b) / 2 for a in pop for b in pop]  # 16 sampel, dengan pengembalian
    mu_x = sum(means) / len(means)
    var_x = sum((m - mu_x) ** 2 for m in means) / len(means)
    sigma_x = math.sqrt(var_x)
    assert mu == 21.0 and abs(sigma - math.sqrt(5)) < 1e-12
    assert mu_x == 21.0 and abs(sigma_x - sigma / math.sqrt(2)) < 1e-12
    assert Counter(means) == Counter({18.0: 1, 19.0: 2, 20.0: 3, 21.0: 4, 22.0: 3, 23.0: 2, 24.0: 1})

    # Contoh sedang (hlm. 21, 25): hukum akar-n, sigma=12
    se36 = 12 / math.sqrt(36)    # 2
    se144 = 12 / math.sqrt(144)  # 1 (n x4 -> galat baku /2)
    assert se36 == 2.0 and se144 == 1.0

    # Contoh ujian (buatan, populasi normal hlm. 22-23):
    # mu=100, sigma=15, n=25 -> P(Xbar > 103); Z=1,00 -> 0,1587
    se_u = 15 / math.sqrt(25)
    z_u = (103 - 100) / se_u
    p_u = 1 - norm.cdf(z_u)
    assert se_u == 3.0 and z_u == 1.0

    # Bagian II (buatan, QC pengisian): mu=500, sigma=20, n=100
    se_qc = 20 / math.sqrt(100)          # 2
    z_qc = (497 - 500) / se_qc           # -1,5
    p_qc = norm.cdf(z_qc)                # 0,0668
    n_min = math.ceil((20 / 1.0) ** 2)   # sigma_Xbar <= 1 -> n >= 400
    assert se_qc == 2.0 and z_qc == -1.5 and n_min == 400

    # Soal YAML
    se_y003 = 18 / math.sqrt(81)                     # msp-07-02-003 -> 2
    se_y004 = 10 / math.sqrt(100)                    # msp-07-02-004 -> 1 (n=100)
    se_y005 = 8 / math.sqrt(64)                      # msp-07-02-005: mu=60, P(Xbar<59)
    p_y005 = norm.cdf((59 - 60) / se_y005)           # Z=-1 -> 0,1587
    assert se_y003 == 2.0 and se_y004 == 1.0 and se_y005 == 1.0

    return {
        "ex-msp-07-02-001": f"{mu_x:.0f}, {sigma_x:.4f}",
        "ex-msp-07-02-002": f"{se36:.0f}, {se144:.0f}",
        "ex-msp-07-02-003": f4(p_u),
        "ex-msp-07-02-005": f"{se_qc:.0f}, {f4(p_qc)}, {n_min}",
        "msp-07-02-003": f"{se_y003:.0f}",
        "msp-07-02-004": f"{se_y004:.0f}",
        "msp-07-02-005": f4(p_y005),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # PNG 1: populasi (seragam) vs distribusi rataan sampel n=2 (hlm. 16-20)
    pop = [18, 20, 22, 24]
    means = [(a + b) / 2 for a in pop for b in pop]
    cnt = Counter(means)
    xs = sorted(cnt)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    axes[0].bar([str(x) for x in pop], [0.25] * 4, color="#94a3b8", edgecolor="#334155")
    axes[0].set_ylim(0, 0.32)
    axes[0].set_title("Populasi: N=4, mu=21, sigma=2,2361 (hlm. 16)")
    axes[0].set_xlabel("X (usia)")
    axes[0].set_ylabel("P(X)")
    axes[1].bar([f"{x:.0f}" for x in xs], [cnt[x] / 16 for x in xs], color="#2563eb", edgecolor="#1e3a8a")
    axes[1].set_ylim(0, 0.32)
    axes[1].set_title("16 rataan sampel n=2: mu_Xbar=21, sigma_Xbar=1,5811 (hlm. 18-20)")
    axes[1].set_xlabel("Xbar")
    axes[1].set_ylabel("P(Xbar)")
    fig.savefig(out / "rataan-sampel-enumerasi.png", dpi=160)
    plt.close(fig)

    # PNG 2: galat baku sigma/sqrt(n) terhadap n (hlm. 21, 25)
    n = np.arange(1, 201)
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    ax.plot(n, 12 / np.sqrt(n), color="#2563eb", lw=2)
    for nn, se in [(36, 2.0), (144, 1.0)]:
        ax.plot([nn], [se], "o", color="#dc2626")
        ax.annotate(f"n={nn}: {se:.0f}", (nn, se), textcoords="offset points", xytext=(6, 8), color="#dc2626")
    ax.set_xlabel("Ukuran sampel n")
    ax.set_ylabel("Galat baku sigma_Xbar (sigma=12)")
    ax.set_title("Galat baku mengecil sebanding 1/sqrt(n): n x4 -> galat baku /2 (hlm. 21, 25)")
    ax.grid(alpha=0.3)
    fig.savefig(out / "rataan-sampel-galat-baku.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
