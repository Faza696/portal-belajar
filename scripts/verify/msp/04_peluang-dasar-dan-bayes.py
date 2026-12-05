"""Verifikasi subbab MSP 4.4: Teorema Bayes (Chapter 4 hlm. 30-36).

Hasil pecahan B-5: skrip lama memuat seluruh Bab 4; kini hanya kunci Bayes.
Kunci 4.1-4.3 pindah ke skrip masing-masing. Slug subbab lama
`peluang-dasar-dan-bayes` dipertahankan sebagai slug 4.4.
"""
import json
from fractions import Fraction
from pathlib import Path


def f4(fr):
    return f"{float(fr):.4f}"


def bayes(priors, likelihoods, i):
    joints = [p * l for p, l in zip(priors, likelihoods)]
    return joints[i] / sum(joints)


def verify():
    # Contoh 1 (mudah): dua mesin sama besar, cacat 0,1 vs 0,3
    easy = bayes([Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 10), Fraction(3, 10)], 0)
    # Contoh 2 (sedang): sumur minyak hlm. 34-35
    oil = bayes([Fraction(4, 10), Fraction(6, 10)], [Fraction(6, 10), Fraction(2, 10)], 0)
    oil_u = bayes([Fraction(4, 10), Fraction(6, 10)], [Fraction(6, 10), Fraction(2, 10)], 1)
    # Contoh 3 (ujian): tes penyakit, prevalensi 0,01
    med = bayes([Fraction(1, 100), Fraction(99, 100)], [Fraction(99, 100), Fraction(5, 100)], 0)
    # Bagian II: dua gudang e-commerce; P(G1)=0,6, P(G2)=0,4; terlambat 0,05 vs 0,15
    g2 = bayes([Fraction(6, 10), Fraction(4, 10)], [Fraction(5, 100), Fraction(15, 100)], 1)
    g1 = bayes([Fraction(6, 10), Fraction(4, 10)], [Fraction(5, 100), Fraction(15, 100)], 0)
    # Soal 004: mesin A prior 0,3 likelihood 0,8 vs B 0,7 / 0,3
    machine = bayes([Fraction(3, 10), Fraction(7, 10)], [Fraction(8, 10), Fraction(3, 10)], 0)
    # Soal 006: tiga penyebab, prior 0,5/0,3/0,2 likelihood 0,1/0,2/0,4
    three = bayes(
        [Fraction(5, 10), Fraction(3, 10), Fraction(2, 10)],
        [Fraction(1, 10), Fraction(2, 10), Fraction(4, 10)],
        0,
    )
    return {
        "ex-msp-04-04-001": f"{float(easy):g}",
        "ex-msp-04-04-002": f4(oil),
        "ex-msp-04-04-003": f4(med),
        "ex-msp-04-04-006": f"{f4(g2)}, {f4(g1)}",
        "msp-04-04-002": f4(oil_u),
        "msp-04-04-004": f4(machine),
        "msp-04-04-005": f4(med),
        "msp-04-04-006": f4(three),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    cats = ["Berhasil (S)", "Gagal (U)"]
    prior = [0.4, 0.6]
    post = [0.24 / 0.36, 0.12 / 0.36]
    x = [0, 1]
    ax.bar([i - 0.2 for i in x], prior, width=0.4, color="#94a3b8", label="Prior")
    ax.bar([i + 0.2 for i in x], post, width=0.4, color="#245ba8", label="Posterior sesudah uji rinci (D)")
    for i, v in enumerate(prior):
        ax.text(i - 0.2, v + 0.02, f"{v:.3f}", ha="center", fontsize=9)
    for i, v in enumerate(post):
        ax.text(i + 0.2, v + 0.02, f"{v:.3f}", ha="center", fontsize=9, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(cats)
    ax.set_ylim(0, 0.78)
    ax.set_ylabel("Peluang")
    ax.legend(frameon=False)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    ax.set_title("Teorema Bayes: prior 0,400 menjadi posterior 0,667 untuk sumur berhasil")
    fig.savefig(out / "peluang-bayes-minyak.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
