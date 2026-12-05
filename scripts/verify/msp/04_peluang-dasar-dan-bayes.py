"""Verifikasi subbab MSP 4.1-4.4: peluang dasar dan Bayes (Chapter 4, 36 hlm.)."""
import json
from fractions import Fraction
from pathlib import Path

def f4(fr):
    return f"{float(fr):.4f}"

def verify():
    # Contoh 1: kartu muka hlm. 6 dan empiris laki-laki mengambil statistika hlm. 7
    face = Fraction(12,52); emp = Fraction(84,439)
    # Contoh 2: gabungan dan marjinal kartu hlm. 15-16, aturan penjumlahan umum hlm. 20
    red_ace = Fraction(2,52); ace = Fraction(2,52)+Fraction(2,52)
    male_or_stat = Fraction(229,439)+Fraction(160,439)-Fraction(84,439)
    # Contoh 3: bersyarat AC/CD hlm. 23 dan Bayes pengeboran hlm. 34-35
    cd_given_ac = Fraction(2,10)/Fraction(7,10)  # 0.2/0.7
    bayes_oil = (Fraction(4,10)*Fraction(6,10))/((Fraction(4,10)*Fraction(6,10))+(Fraction(6,10)*Fraction(2,10)))
    # Soal tambahan
    med_bayes_num = Fraction(1,100)*Fraction(99,100)
    med_bayes = med_bayes_num/(med_bayes_num + Fraction(99,100)*Fraction(5,100))
    return {
        "ex-msp-04-01-001": f"{face}, {f4(emp)}",
        "ex-msp-04-01-002": f"{red_ace}, {ace}, {male_or_stat}",
        "ex-msp-04-01-003": f"{float(cd_given_ac):.4f}, {float(bayes_oil):.4f}",
        "msp-04-01-001": f4(Fraction(4,52)),
        "msp-04-01-002": f"{float(Fraction(26,52)):g}",
        "msp-04-01-003": f"{float(Fraction(3,10)+Fraction(4,10)):g}",
        "msp-04-01-004": f"{float(Fraction(2,10)/Fraction(5,10)):g}",
        "msp-04-01-005": f"{float(med_bayes):.4f}",
        "msp-04-01-007": f"{float(Fraction(5,12)*Fraction(3,11)):.4f}",
        "msp-04-01-008": f4(Fraction(39,52)),
        "msp-04-01-009": f4(Fraction(1,6)+Fraction(1,6)),
        "msp-04-01-010": f4(Fraction(1,2)*Fraction(1,3)),
        "msp-04-01-011": f"{float((Fraction(3,10)*Fraction(8,10))/((Fraction(3,10)*Fraction(8,10))+(Fraction(7,10)*Fraction(3,10)))):.4f}",
        "msp-04-01-012": f4(Fraction(160,439)),
        "msp-04-01-013": f"{float(Fraction(20,100)/Fraction(40,100)):g}",
        "msp-04-01-014": f"{float(1-Fraction(1,4)):g}",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)
    # Pohon Bayes pengeboran: prior -> likelihood -> posterior (diagram batang perbandingan prior vs posterior)
    fig, ax = plt.subplots(figsize=(8,4), layout="constrained")
    cats=["Berhasil (S)","Gagal (U)"]
    prior=[0.4,0.6]; post=[0.24/0.36,0.12/0.36]
    x=[0,1]
    ax.bar([i-0.2 for i in x], prior, width=0.4, color="#94a3b8", label="Prior")
    ax.bar([i+0.2 for i in x], post, width=0.4, color="#245ba8", label="Posterior sesudah uji rinci (D)")
    for i,v in enumerate(prior): ax.text(i-0.2, v+0.02, f"{v:.3f}", ha="center", fontsize=9)
    for i,v in enumerate(post): ax.text(i+0.2, v+0.02, f"{v:.3f}", ha="center", fontsize=9, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(cats); ax.set_ylim(0,0.78); ax.set_ylabel("Peluang")
    ax.legend(frameon=False); ax.grid(axis="y",alpha=.3); ax.set_axisbelow(True)
    ax.set_title("Teorema Bayes: prior 0,400 menjadi posterior 0,667 untuk sumur berhasil")
    fig.savefig(out/"peluang-bayes-minyak.png", dpi=160); plt.close(fig)
    # Tabel kontingensi kartu sebagai diagram batang gabungan
    fig, ax = plt.subplots(figsize=(8,4), layout="constrained")
    labels=["As merah","As hitam","Bukan as merah","Bukan as hitam"]
    vals=[2,2,24,24]
    bars=ax.bar(labels, vals, color=["#b91c1c","#1f2937","#fca5a5","#9ca3af"])
    ax.bar_label(bars, padding=3)
    ax.set_ylabel("Banyak kartu (dari 52)"); ax.set_ylim(0,27); ax.grid(axis="y",alpha=.3); ax.set_axisbelow(True)
    ax.set_title("Tabel kontingensi 52 kartu: warna melawan as (hlm. 10)")
    fig.savefig(out/"peluang-kontingensi-kartu.png", dpi=160); plt.close(fig)

if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--render-charts",action="store_true"); a=p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts: render_charts()
