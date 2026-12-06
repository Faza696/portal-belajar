"""Verifikasi subbab MSP 4.1: ruang sampel dan pendekatan peluang (Chapter 4 hlm. 1-13).

Hasil pecahan B-5 dari 04_peluang-dasar-dan-bayes.py: kunci contoh dan soal
ruang sampel/pendekatan peluang dipindah ke sini; kunci gabungan/mar-jinal,
bersyarat, dan Bayes pindah ke skrip 4.2, 4.3, dan 4.4.
"""
import json
from fractions import Fraction
from pathlib import Path


def f4(fr):
    return f"{float(fr):.4f}"


def verify():
    # Contoh 1 (mudah): kartu muka a priori hlm. 6
    face = Fraction(12, 52)
    # Contoh 2 (sedang): empiris laki-laki mengambil statistika hlm. 7
    emp = Fraction(84, 439)
    # Contoh 3 (ujian): empiris perempuan mengambil statistika + komplemennya
    fem_stat = Fraction(76, 439)
    fem_stat_comp = 1 - fem_stat
    # Bagian II: QC e-commerce, 30 dari 200 pesanan terlambat
    late = Fraction(30, 200)
    ontime = 1 - late
    return {
        "ex-msp-04-01-001": f"{face}",
        "ex-msp-04-01-002": f4(emp),
        "ex-msp-04-01-003": f"{f4(fem_stat)}, {f4(fem_stat_comp)}",
        "ex-msp-04-01-006": f"{float(late):g}, {float(ontime):g}",
        "msp-04-01-001": f4(Fraction(4, 52)),
        "msp-04-01-002": f"{float(Fraction(26, 52)):g}",
        "msp-04-01-003": f4(Fraction(39, 52)),
        "msp-04-01-004": f"{float(1 - Fraction(1, 4)):g}",
        "msp-04-01-006": f4(Fraction(134, 439)),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)
    # Diagram Venn kejadian: ruang sampel S, kejadian A (merah) dan B (as)
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    ax.add_patch(Rectangle((0, 0), 10, 6, fill=False, edgecolor="#1f2937", linewidth=1.5))
    ax.add_patch(Circle((3.6, 3), 2.2, facecolor="#fca5a5", alpha=0.55, edgecolor="#b91c1c"))
    ax.add_patch(Circle((6.4, 3), 2.2, facecolor="#93c5fd", alpha=0.55, edgecolor="#1d4ed8"))
    ax.text(9.6, 5.6, "S (52 kartu)", ha="right", fontsize=10, fontweight="bold")
    ax.text(2.2, 4.6, "A: merah\n26 kartu", ha="center", fontsize=10, color="#7f1d1d")
    ax.text(7.8, 4.6, "B: as\n4 kartu", ha="center", fontsize=10, color="#1e3a8a")
    ax.text(5.0, 3.0, "A dan B\n2 kartu", ha="center", fontsize=10, fontweight="bold")
    ax.text(5.0, 0.45, "A' dan B': bukan merah dan bukan as (24 kartu)", ha="center", fontsize=9)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")
    ax.set_title("Ruang sampel dan kejadian: irisan A dan B adalah kejadian gabungan (hlm. 9-10)")
    fig.savefig(out / "peluang-venn-kejadian.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
