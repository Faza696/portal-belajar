"""Verifikasi subbab MSP 7.3: Teorema Limit Pusat.

Sumber: Chapter 7 (1)_merged.pdf hlm. 26-31 (Levine 5e) + Chapter07.ppt
slide 26-31. Contoh deck hlm. 29-31 (mu=8, sigma=3, n=36, peluang rataan
di antara 7,75 dan 8,25 = 0,3830) dihitung ulang dengan tabel luas 0-z
(A(z) dibulatkan 4 desimal seperti tabel dosen) dan dicocokkan dengan
scipy. Pedoman ukuran sampel hlm. 28: n > 30 untuk kebanyakan distribusi,
n > 15 untuk distribusi yang cukup simetris, populasi normal selalu normal.
Angka contoh/soal lama yang akurat dipertahankan (galat baku 2; 0,3830;
0,1587; 1,5; 0,0228; 24; 0,2029).
"""
import json
import math
from decimal import Decimal
from pathlib import Path
from statistics import NormalDist

from scipy.stats import gamma, norm


def standard_error(sigma, size):
    return sigma / math.sqrt(size)


def standardize(boundary, mean, sigma, size):
    return (boundary - mean) / standard_error(sigma, size)


def table_area(z):
    """Luas dari 0 sampai |z|, dibulatkan seperti tabel dosen (4 desimal)."""
    return Decimal(f"{NormalDist().cdf(abs(z)) - 0.5:.4f}")


def verify_course_table():
    root = Path(__file__).resolve().parents[3]
    lesson = root / "content/statistika/msp/materi/07-penarikan-sampel/teorema-limit-pusat.mdx"
    text = lesson.read_text(encoding="utf-8")
    table = text.split('<TabelGeser judul="Luas antara 0 dan z pada kurva normal baku">', 1)[1]
    table = table.split("</TabelGeser>", 1)[0].strip().splitlines()
    expected_header = ["Baris $z$"] + [f"0,{column:02d}" for column in range(10)]

    def cells(line):
        return [cell.strip() for cell in line.strip("|").split("|")]

    assert cells(table[0]) == expected_header
    assert len(table) == 42
    for row, line in enumerate(table[2:]):
        expected_areas = [str(table_area((row * 10 + column) / 100)).replace(".", ",") for column in range(10)]
        assert cells(line) == [f"{row // 10},{row % 10}", *expected_areas], f"Baris tabel {row} tidak cocok"


def verify():
    verify_course_table()
    half = Decimal("0.5000")

    # Contoh mudah (buatan): sigma=8, n=16 -> galat baku 2
    se_001 = standard_error(8, 16)
    assert se_001 == 2.0

    # Contoh sedang = contoh deck hlm. 29-31: mu=8, sigma=3, n=36
    lower = standardize(7.75, 8, 3, 36)
    upper = standardize(8.25, 8, 3, 36)
    p_deck = table_area(lower) + table_area(upper)          # 2 x 0,1915 = 0,3830
    assert standard_error(3, 36) == 0.5 and (lower, upper) == (-0.5, 0.5)
    assert p_deck == Decimal("0.3830")
    assert abs((norm.cdf(0.5) - norm.cdf(-0.5)) - 0.3829) < 0.0001  # presisi penuh 0,3829

    # Contoh ujian (buatan): mu=30, sigma=10, n=100 -> P(Xbar > 31), Z=1
    z_u = standardize(31, 30, 10, 100)
    p_u = half - table_area(z_u)                            # 0,5 - 0,3413 = 0,1587
    assert standard_error(10, 100) == 1.0 and z_u == 1.0 and p_u == Decimal("0.1587")

    # Bagian II (studi kasus QC kemasan kopi): mu=200, sigma=16, n=64
    se_qc = standard_error(16, 64)                          # 2
    z_lo = standardize(201, 200, 16, 64)                    # 0,50
    z_hi = standardize(202.5, 200, 16, 64)                  # 1,25
    p_qc = table_area(z_hi) - table_area(z_lo)              # 0,3944 - 0,1915 = 0,2029
    batas_25 = 200 + 1.96 * se_qc                           # invers: dilampaui 2,5% -> 203,92
    assert se_qc == 2.0 and (z_lo, z_hi) == (0.5, 1.25) and p_qc == Decimal("0.2029")
    assert abs(batas_25 - 203.92) < 1e-9

    # Soal YAML
    se_y003 = standard_error(9, 36)                         # msp-07-03-003 -> 1,5
    n_min = math.ceil((12 / 2.5) ** 2)                      # msp-07-03-004 -> 24
    assert standard_error(12, n_min) <= 2.5 < standard_error(12, n_min - 1)
    assert f"{standard_error(12, 23):.3f}" == "2.502" and f"{standard_error(12, 24):.3f}" == "2.449"
    z_y005 = standardize(497, 500, 12, 64)                  # msp-07-03-005: Z=-2 -> 0,0228
    p_y005 = half - table_area(z_y005)
    assert se_y003 == 1.5 and z_y005 == -2.0 and p_y005 == Decimal("0.0228")

    return {
        "ex-msp-07-03-001": f"{se_001:g}",
        "ex-msp-07-03-002": str(p_deck),
        "ex-msp-07-03-003": str(p_u),
        "ex-msp-07-03-005": f"{se_qc:g}, {p_qc}, {batas_25:.2f}",
        "msp-07-03-003": f"{se_y003:g}",
        "msp-07-03-004": str(n_min),
        "msp-07-03-005": str(p_y005),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # PNG 1: populasi menceng kanan vs rataan sampel n kecil vs n besar (hlm. 27)
    # Populasi Gamma(k=2, theta=1): mu=2, sigma=sqrt(2). Rataan n pengamatan
    # bebas berdistribusi Gamma(nk, theta/n) dengan mu sama, sigma/sqrt(n).
    x = np.linspace(0.01, 8, 600)
    fig, axes = plt.subplots(1, 3, figsize=(12, 4), layout="constrained", sharex=True)
    panels = [
        (gamma.pdf(x, a=2, scale=1.0), "Populasi X: menceng ke kanan\nmu=2, sigma=1,4142"),
        (gamma.pdf(x, a=10, scale=0.2), "Rataan sampel n=5\nmu_Xbar=2, sigma_Xbar=0,6325"),
        (gamma.pdf(x, a=100, scale=0.02), "Rataan sampel n=50\nmu_Xbar=2, sigma_Xbar=0,2000"),
    ]
    for ax, (pdf, title) in zip(axes, panels):
        ax.plot(x, pdf, color="#2563eb", lw=2)
        ax.fill_between(x, pdf, color="#2563eb", alpha=0.15)
        ax.axvline(2, color="#dc2626", ls="--", lw=1.5)
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("Nilai")
        ax.set_xlim(0, 8)
    axes[0].set_ylabel("Densitas")
    fig.suptitle("Teorema limit pusat: rataan sampel makin berbentuk lonceng saat n membesar (hlm. 27)", fontsize=11)
    fig.savefig(out / "bentuk-tlp.png", dpi=160)
    plt.close(fig)

    # PNG 2: contoh deck hlm. 31 — populasi, distribusi rataan, normal baku
    fig, axes = plt.subplots(1, 3, figsize=(12, 4), layout="constrained")
    xp = np.linspace(-2, 18, 600)
    axes[0].plot(xp, norm.pdf(xp, 8, 3), color="#64748b", lw=2)
    axes[0].fill_between(xp, norm.pdf(xp, 8, 3), color="#64748b", alpha=0.15)
    axes[0].axvline(8, color="#dc2626", ls="--", lw=1.5)
    axes[0].set_title("Populasi X\nmu=8, sigma=3", fontsize=10)
    axes[0].set_xlabel("X")
    axes[0].set_ylabel("Densitas")

    xs = np.linspace(6, 10, 600)
    pdf_s = norm.pdf(xs, 8, 0.5)
    axes[1].plot(xs, pdf_s, color="#2563eb", lw=2)
    m = (xs >= 7.75) & (xs <= 8.25)
    axes[1].fill_between(xs[m], pdf_s[m], color="#2563eb", alpha=0.45)
    axes[1].axvline(8, color="#dc2626", ls="--", lw=1.5)
    axes[1].set_title("Distribusi rataan sampel n=36\nmu_Xbar=8, sigma_Xbar=0,5", fontsize=10)
    axes[1].set_xlabel("Xbar")

    xz = np.linspace(-3.5, 3.5, 600)
    pdf_z = norm.pdf(xz)
    axes[2].plot(xz, pdf_z, color="#059669", lw=2)
    m = (xz >= -0.5) & (xz <= 0.5)
    axes[2].fill_between(xz[m], pdf_z[m], color="#059669", alpha=0.45)
    axes[2].axvline(0, color="#dc2626", ls="--", lw=1.5)
    axes[2].set_title("Normal baku Z\nP(-0,5 < Z < 0,5) = 0,3830", fontsize=10)
    axes[2].set_xlabel("Z")
    fig.suptitle("Dari populasi ke rataan sampel ke skala baku: luas arsiran tetap 0,3830 (hlm. 31)", fontsize=11)
    fig.savefig(out / "luas-tlp-fase-3.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
