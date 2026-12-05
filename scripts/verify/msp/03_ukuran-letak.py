"""Verifikasi subbab MSP 3.2: ukuran letak (Chapter 3 hlm. 11-16).

Hasil pecahan B-3 dari 03_ukuran-pemusatan-dan-letak.py: kunci kuartil/desil/
persentil dipindah ke sini; kunci pemusatan pindah ke 03_ukuran-pemusatan.py.
"""
import json, math
from fractions import Fraction
from pathlib import Path

def fmt(v):
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else str(float(v))
    return f"{v:g}" if isinstance(v, float) else str(v)

def join(*vals):
    return ", ".join(fmt(v) for v in vals)

def position_value(sorted_data, pos):
    # Aturan dosen (hlm. 13): bulat -> nilai itu; x.5 -> rata-rata dua nilai; lain -> bulatkan ke bilangan bulat terdekat
    pos = Fraction(pos)
    if pos.denominator == 1:
        return Fraction(sorted_data[int(pos) - 1])
    if pos.denominator == 2:
        lo = sorted_data[int(pos) - 1]; hi = sorted_data[int(pos)]
        return Fraction(lo + hi, 2)
    return Fraction(sorted_data[int(math.floor(float(pos) + 0.5)) - 1])

def quartile(sorted_data, i):
    return position_value(sorted_data, Fraction(i * (len(sorted_data) + 1), 4))

def decile(sorted_data, i):
    return position_value(sorted_data, Fraction(i * (len(sorted_data) + 1), 10))

def percentile(sorted_data, i):
    return position_value(sorted_data, Fraction(i * (len(sorted_data) + 1), 100))

def verify():
    # Contoh 1 (mudah): data 7 nilai, semua posisi bulat (Aturan 1)
    d1 = [4, 6, 8, 10, 12, 14, 16]
    q1_1 = quartile(d1, 1); q2_1 = quartile(d1, 2); q3_1 = quartile(d1, 3)
    # Contoh 2 (sedang): data 12 nilai, posisi bukan bulat/bukan setengah (Aturan 3)
    d2 = [5, 8, 11, 13, 16, 18, 21, 24, 27, 30, 34, 38]
    p70 = percentile(d2, 70); d3 = decile(d2, 3)
    # Contoh 3 (ujian): kuartil hlm. 14
    qd = [11, 12, 13, 16, 16, 17, 18, 21, 22]
    q1 = quartile(qd, 1); q2 = quartile(qd, 2); q3 = quartile(qd, 3)
    # Bagian II: QC e-commerce, waktu pengiriman 9 pesanan (hari)
    qc = [1, 2, 2, 3, 4, 5, 6, 8, 12]
    qc_p80 = percentile(qc, 80); qc_q3 = quartile(qc, 3)
    # Soal YAML
    s_q3 = quartile([2, 4, 6, 8, 10, 12, 14], 3)
    qd2 = [5, 7, 8, 10, 12, 14, 15, 18, 20]
    s_q1 = quartile(qd2, 1)
    s_d5 = decile(qd, 5)
    s_p80 = percentile(qd, 80)
    d3data = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25]
    s_p30 = percentile(d3data, 30)
    return {
        "ex-msp-03-02-001": join(q1_1, q2_1, q3_1),
        "ex-msp-03-02-002": join(p70, d3),
        "ex-msp-03-02-003": join(q1, q2, q3),
        "ex-msp-03-02-006": join(qc_p80, qc_q3),
        "msp-03-02-002": fmt(s_q3),
        "msp-03-02-003": fmt(s_q1),
        "msp-03-02-004": fmt(s_d5),
        "msp-03-02-005": fmt(s_p80),
        "msp-03-02-006": fmt(s_p30),
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)
    data = [11, 12, 13, 16, 16, 17, 18, 21, 22]
    fig, ax = plt.subplots(figsize=(8.5, 3.4), layout="constrained")
    ax.plot(data, [1] * len(data), "o", color="#245ba8", markersize=9)
    for x, label, color in [(12.5, "Q1 = 12,5", "#b91c1c"), (16, "Q2 = 16", "#15803d"), (19.5, "Q3 = 19,5", "#7c3aed")]:
        ax.axvline(x, color=color, ls="--", label=label)
    ax.set_yticks([]); ax.legend(fontsize=9, loc="upper left"); ax.grid(axis="x", alpha=.3)
    ax.set_title("Posisi kuartil data hlm. 14 (n = 9): Q1, Q2, Q3 membagi data menjadi empat ruas")
    fig.savefig(out / "letak-posisi-kuartil.png", dpi=160); plt.close(fig)

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts: render_charts()
