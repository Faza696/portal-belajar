"""Verifikasi subbab MSP 6.1: Normal dan Standardisasi.

Sumber: Chapter 6.pdf hlm. 1-27 (Levine 5e) + blueprint §4 I.4 & II.4.
Probabilitas dihitung dengan scipy.stats.norm dan dicocokkan dengan
nilai Tabel Z kumulatif Phi(z) deck (hlm. 16-17) serta tabel A(z) 0-z.
Catatan: label gambar hlm. 20 deck menulis sigma=10 (salah cetak);
contoh memakai sigma=5,0 — skrip memakai 5,0.
"""
import json
from pathlib import Path

from scipy.stats import norm


def f4(x):
    return f"{float(x):.4f}"


def verify():
    # Contoh mudah (hlm. 12): X=200, mu=100, sigma=50 -> Z=2,0
    z200 = (200 - 100) / 50
    assert z200 == 2.0
    # Contoh sedang (hlm. 19-22): unduh mu=8, sigma=5
    z86 = (8.6 - 8.0) / 5.0
    p_lt86 = norm.cdf(z86)          # 0,5478 (tabel deck hlm. 21)
    p_gt86 = 1 - p_lt86             # 0,4522 (hlm. 22)
    p_8_86 = norm.cdf(z86) - norm.cdf(0.0)  # 0,0478 (hlm. 24)
    # Contoh ujian (hlm. 25-27): invers 20% -> Z=-0,84 -> X=3,80
    z20 = norm.ppf(0.20)
    x20_tabel = 8.0 + (-0.84) * 5.0  # 3,80 sesuai tabel deck
    assert abs(z20 - (-0.84)) < 0.01
    # Manipulasi luas manual dengan nilai tabel terbatas
    phi15 = norm.cdf(1.5)            # 0,9332
    p_gt15 = 1 - phi15               # 0,0668
    p_m1_1 = norm.cdf(1.0) - norm.cdf(-1.0)  # 0,6827
    p_lt_m2 = norm.cdf(-2.0)         # 0,0228 (simetri dari Phi(2)=0,9772)
    a2 = norm.cdf(2.0) - 0.5         # A(2,00)=0,4772 (jembatan tabel 0-z)
    # Bagian II blueprint II.4: LED mu=2000, sigma=200
    led_between = norm.cdf((2300 - 2000) / 200) - norm.cdf((1800 - 2000) / 200)
    led_gt2400 = 1 - norm.cdf((2400 - 2000) / 200)
    led_garansi = 2000 + (-1.645) * 200  # 1671 (Z tabel -1,645)
    assert abs(norm.cdf(-1.645) - 0.05) < 0.001
    return {
        "ex-msp-06-01-001": f"{z200:.1f}",
        "ex-msp-06-01-002": f4(p_lt86),
        "ex-msp-06-01-003": f"{f4(p_gt86)}, {f4(p_8_86)}",
        "ex-msp-06-01-004": f"{x20_tabel:.2f}",
        "ex-msp-06-01-006": f"{f4(led_between)}, {f4(led_gt2400)}, {led_garansi:.0f}",
        "msp-06-01-001": f"{z200:.1f}",
        "msp-06-01-003": f4(p_lt86),
        "msp-06-01-004": f4(p_lt_m2),
        "msp-06-01-005": f"{led_garansi:.0f}",
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # PNG 1: pengaruh mu/sigma + standardisasi (hlm. 6-13)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    x = np.linspace(-60, 260, 400)
    for mu, sd, c in [(100, 50, "#2563eb"), (160, 50, "#f59e0b"), (100, 25, "#dc2626")]:
        axes[0].plot(x, norm.pdf(x, mu, sd), color=c, label=f"mu={mu}, sigma={sd}")
    axes[0].set_title("Mengubah mu menggeser, mengubah sigma melebar/menyempit (hlm. 6-7)")
    axes[0].set_xlabel("X")
    axes[0].set_ylabel("f(X)")
    axes[0].legend()
    xs = np.linspace(100 - 3 * 50, 100 + 3 * 50, 400)
    zs = (xs - 100) / 50
    axes[1].plot(xs, norm.pdf(xs, 100, 50), color="#2563eb", label="X (mu=100, sigma=50)")
    axes[1].plot(zs, norm.pdf(zs), color="#dc2626", label="Z (mu=0, sigma=1)")
    axes[1].axvline(200, color="#2563eb", ls="--")
    axes[1].axvline(2.0, color="#dc2626", ls="--")
    axes[1].annotate("X=200", (200, 0.001), color="#2563eb")
    axes[1].annotate("Z=2,0", (2.0, 0.001), color="#dc2626")
    axes[1].set_title("Standardisasi: distribusi sama, skala berubah (hlm. 12-13)")
    axes[1].legend()
    fig.savefig(out / "normal-parameter-dan-standardisasi.png", dpi=160)
    plt.close(fig)

    # PNG 2: luas & simetri — Phi(z) kumulatif vs A(z) 0-z (hlm. 14-17)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    z = np.linspace(-3.5, 3.5, 400)
    axes[0].plot(z, norm.pdf(z), color="#2563eb")
    axes[0].fill_between(z, norm.pdf(z), where=(z <= 2.0), color="#2563eb", alpha=0.35)
    axes[0].set_title("Tabel deck: Phi(z)=P(Z<z), mis. Phi(2,00)=0,9772 (hlm. 16)")
    axes[0].set_xlabel("Z")
    axes[0].set_ylabel("f(Z)")
    axes[1].plot(z, norm.pdf(z), color="#dc2626")
    axes[1].fill_between(z, norm.pdf(z), where=(z >= 0) & (z <= 2.0), color="#dc2626", alpha=0.35)
    axes[1].set_title("Tabel 0-z: A(z)=P(0<Z<z), mis. A(2,00)=0,4772")
    axes[1].set_xlabel("Z")
    axes[1].set_ylabel("f(Z)")
    fig.savefig(out / "normal-luas-dan-simetri.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
