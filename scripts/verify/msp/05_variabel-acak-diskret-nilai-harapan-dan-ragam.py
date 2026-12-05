"""Verifikasi subbab MSP 5.1: variabel acak diskret, nilai harapan, ragam.

Sumber: Chapter 5.pdf hlm. 1-11 (Levine 5e).
"""
import json
import math
from fractions import Fraction
from pathlib import Path


def f4(x):
    return f"{float(x):.4f}"


def moments(pairs):
    mu = sum(Fraction(x) * Fraction(p) for x, p in pairs)
    var = sum((Fraction(x) - mu) ** 2 * Fraction(p) for x, p in pairs)
    return mu, var


def verify():
    # Contoh 1 (mudah, hlm. 7-8 & 11): lempar 2 koin, X = banyak sisi angka
    coin = [(0, "0.25"), (1, "0.5"), (2, "0.25")]
    mu_c, var_c = moments(coin)
    # Contoh 2 (sedang, hlm. 6 & 9): banyak kelas yang diambil
    classes = [(2, "0.2"), (3, "0.4"), (4, "0.24"), (5, "0.16")]
    mu_k, var_k = moments(classes)
    # Bagian II: QC e-commerce, X = banyak cacat per batch
    qc = [(0, "0.5"), (1, "0.3"), (2, "0.15"), (3, "0.05")]
    mu_q, var_q = moments(qc)
    # Soal YAML
    y3 = [(1, "0.2"), (2, "0.5"), (3, "0.3")]
    mu_y3, _ = moments(y3)
    return {
        "ex-msp-05-01-001": f"{float(mu_c):g}, {f4(math.sqrt(float(var_c)))}",
        "ex-msp-05-01-002": f"{float(mu_k):g}",
        "ex-msp-05-01-003": f"{float(var_k):g}, {f4(math.sqrt(float(var_k)))}",
        "ex-msp-05-01-006": (
            f"{float(mu_q):g}, {float(var_q):g}, {f4(math.sqrt(float(var_q)))}"
        ),
        "msp-05-01-003": f"{float(mu_y3):g}",
        "msp-05-01-004": "0.5",
        "msp-05-01-005": f"{float(var_k):g}",
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # PNG 1: diagram batang pmf (2 koin + banyak kelas)
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.8), layout="constrained")
    axes[0].bar([0, 1, 2], [0.25, 0.5, 0.25], color="#2563eb", width=0.55)
    axes[0].set_xticks([0, 1, 2])
    axes[0].set_xlabel("X = banyak sisi angka (2 koin)")
    axes[0].set_ylabel("P(X)")
    axes[0].set_ylim(0, 0.62)
    axes[0].set_title("Lempar 2 koin (hlm. 7)")
    axes[1].bar([2, 3, 4, 5], [0.2, 0.4, 0.24, 0.16], color="#f59e0b", width=0.55)
    axes[1].set_xticks([2, 3, 4, 5])
    axes[1].set_xlabel("X = banyak kelas diambil")
    axes[1].set_ylabel("P(X)")
    axes[1].set_ylim(0, 0.5)
    axes[1].set_title("Banyak kelas (hlm. 6)")
    for ax in axes:
        for bar in ax.patches:
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.015,
                    f"{bar.get_height():.2f}", ha="center", fontsize=9)
    fig.suptitle("Distribusi peluang diskret: tinggi batang = peluang tiap nilai")
    fig.savefig(out / "variabel-acak-pmf.png", dpi=160)
    plt.close(fig)

    # PNG 2: E(X) sebagai titik keseimbangan distribusi kelas
    fig, ax = plt.subplots(figsize=(8, 3.6), layout="constrained")
    xs = [2, 3, 4, 5]
    ps = [0.2, 0.4, 0.24, 0.16]
    ax.bar(xs, ps, color="#2563eb", width=0.5, alpha=0.85)
    ax.axvline(3.36, color="#dc2626", lw=2.2, label="E(X) = 3,36 (titik keseimbangan)")
    ax.plot([3.36], [-0.035], marker="^", color="#dc2626", markersize=14, clip_on=False)
    ax.set_xticks(xs)
    ax.set_xlabel("X = banyak kelas diambil")
    ax.set_ylabel("P(X)")
    ax.set_ylim(0, 0.5)
    ax.set_title("Nilai harapan sebagai titik keseimbangan distribusi kelas (hlm. 9)")
    ax.legend()
    fig.savefig(out / "nilai-harapan-keseimbangan.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
