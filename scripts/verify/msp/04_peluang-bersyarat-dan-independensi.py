"""Verifikasi subbab MSP 4.3: peluang bersyarat dan independensi (Chapter 4 hlm. 21-29).

Hasil pecahan B-5 dari 04_peluang-dasar-dan-bayes.py.
"""
import json
from fractions import Fraction
from pathlib import Path


def f4(fr):
    return f"{float(fr):.4f}"


def verify():
    # Contoh 1 (mudah): P(CD | AC) hlm. 23
    cd_given_ac = Fraction(2, 10) / Fraction(7, 10)
    # Contoh 2 (sedang): arah sebaliknya P(AC | CD)
    ac_given_cd = Fraction(2, 10) / Fraction(4, 10)
    # Contoh 3 (ujian): dewan tanpa pengembalian hlm. 28
    council = Fraction(5, 12) * Fraction(3, 11)
    # Bagian II: QC; P(terlambat | kurir A) dan P(kurir A | terlambat)
    late_given_a = Fraction(25, 120)
    a_given_late = Fraction(25, 40)
    return {
        "ex-msp-04-03-001": f4(cd_given_ac),
        "ex-msp-04-03-002": f"{float(ac_given_cd):g}",
        "ex-msp-04-03-003": f4(council),
        "ex-msp-04-03-006": f"{f4(late_given_a)}, {float(a_given_late):g}",
        "msp-04-03-002": f"{float(Fraction(2, 10) / Fraction(5, 10)):g}",
        "msp-04-03-003": f"{float(Fraction(20, 100) / Fraction(40, 100)):g}",
        "msp-04-03-004": f4(Fraction(1, 2) * Fraction(1, 3)),
        "msp-04-03-006": f4(council),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)
    # Pohon keputusan mobil bekas (hlm. 24-25): cabang AC lalu CD
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")
    # simpul akar
    ax.text(0.6, 3.0, "Semua\nmobil", ha="center", va="center", fontsize=10, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#e5e7eb", edgecolor="#1f2937"))
    # cabang tingkat 1
    ax.plot([1.4, 3.4], [3.3, 4.8], color="#1f2937", lw=1.4)
    ax.plot([1.4, 3.4], [2.7, 1.2], color="#1f2937", lw=1.4)
    ax.text(2.4, 4.35, "AC  0,7", ha="center", fontsize=10)
    ax.text(2.4, 1.75, "tanpa AC  0,3", ha="center", fontsize=10)
    ax.text(3.9, 4.8, "AC", ha="center", va="center", fontsize=10,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#dbeafe", edgecolor="#1d4ed8"))
    ax.text(3.9, 1.2, "tanpa AC", ha="center", va="center", fontsize=10,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#fee2e2", edgecolor="#b91c1c"))
    # cabang tingkat 2 dari AC
    ax.plot([4.5, 6.6], [5.0, 5.5], color="#1d4ed8", lw=1.4)
    ax.plot([4.5, 6.6], [4.6, 4.1], color="#1d4ed8", lw=1.4)
    ax.text(5.5, 5.45, "CD  0,2857", ha="center", fontsize=10, color="#1d4ed8")
    ax.text(5.5, 4.05, "tanpa CD  0,7143", ha="center", fontsize=10, color="#1d4ed8")
    ax.text(8.3, 5.5, "P(AC dan CD) = 0,7 x 0,2857 = 0,2", ha="center", fontsize=10, fontweight="bold")
    ax.text(8.3, 4.1, "P(AC dan tanpa CD) = 0,5", ha="center", fontsize=10)
    # cabang tingkat 2 dari tanpa AC
    ax.plot([4.5, 6.6], [1.4, 1.9], color="#b91c1c", lw=1.4)
    ax.plot([4.5, 6.6], [1.0, 0.5], color="#b91c1c", lw=1.4)
    ax.text(5.5, 1.85, "CD  0,6667", ha="center", fontsize=10, color="#b91c1c")
    ax.text(5.5, 0.45, "tanpa CD  0,3333", ha="center", fontsize=10, color="#b91c1c")
    ax.text(8.3, 1.9, "P(tanpa AC dan CD) = 0,2", ha="center", fontsize=10)
    ax.text(8.3, 0.5, "P(tanpa AC dan tanpa CD) = 0,1", ha="center", fontsize=10)
    ax.set_title("Pohon keputusan mobil bekas (hlm. 24-25): bersyarat di cabang, gabungan di ujung", pad=12)
    fig.savefig(out / "peluang-pohon-keputusan.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
