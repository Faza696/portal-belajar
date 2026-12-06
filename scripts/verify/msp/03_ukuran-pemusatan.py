"""Verifikasi subbab MSP 3.1: ukuran pemusatan (Chapter 3 hlm. 1-10, 17-20).

Hasil pecahan B-3 dari 03_ukuran-pemusatan-dan-letak.py: kunci contoh dan soal
pemusatan dipindah ke sini; kunci letak pindah ke 03_ukuran-letak.py.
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

def mean(data):
    return Fraction(sum(data), len(data))

def median(sorted_data):
    n = len(sorted_data)
    if n % 2 == 1:
        return Fraction(sorted_data[n // 2])
    return Fraction(sorted_data[n // 2 - 1] + sorted_data[n // 2], 2)

def mode(data):
    counts = {}
    for x in data:
        counts[x] = counts.get(x, 0) + 1
    top = max(counts.values())
    return [x for x, c in counts.items() if c == top]

def verify():
    # Contoh 1 (mudah): data slide hlm. 5
    d1 = [1, 2, 3, 4, 5]; d2 = [1, 2, 3, 4, 10]
    mean1 = mean(d1); mean2 = mean(d2); med2 = median(sorted(d2))
    # Contoh 2 (sedang): harga rumah hlm. 9 (dalam dolar)
    houses = [100000, 100000, 300000, 500000, 2000000]
    h_mean = mean(houses); h_med = median(sorted(houses)); h_mode = Fraction(mode(houses)[0])
    # Contoh 3 (ujian): investasi dua tahun hlm. 18-19, $100.000 -> $50.000 -> $100.000
    r1 = Fraction(-1, 2); r2 = Fraction(1, 1)
    arith = (r1 + r2) / 2
    geo = math.sqrt(float((1 + r1) * (1 + r2))) - 1
    # Bagian II: QC e-commerce, waktu pengiriman 7 pesanan (hari)
    qc = [2, 3, 3, 4, 5, 6, 25]
    qc_mean = mean(qc); qc_med = median(sorted(qc)); qc_mode = Fraction(mode(qc)[0])
    # Soal YAML
    s_modus = Fraction(mode([3, 5, 3, 7, 3, 9])[0])
    s_mean = mean([2, 4, 6, 8, 10])
    s_median = median([4, 8, 15, 16, 23, 42])
    geo_soal = math.sqrt(1.2 * 0.9) - 1
    # Soal baru t3: mean 6 nilai = 10, nilai 25 diganti 7 -> mean baru
    total_lama = 6 * 10
    mean_baru = Fraction(total_lama - 25 + 7, 6)
    return {
        "ex-msp-03-01-001": join(mean1, mean2, med2),
        "ex-msp-03-01-002": join(h_mean, h_med, h_mode),
        "ex-msp-03-01-003": f"{fmt(arith)}, {geo:g}",
        "ex-msp-03-01-006": f"{float(qc_mean):.4f}, {fmt(qc_med)}, {fmt(qc_mode)}",
        "msp-03-01-001": fmt(s_modus),
        "msp-03-01-002": fmt(s_mean),
        "msp-03-01-003": fmt(s_median),
        "msp-03-01-005": f"{geo_soal:.4f}",
        "msp-03-01-006": fmt(mean_baru),
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained")
    for ax, data, title in [(axes[0], [1, 2, 3, 4, 5], "Tanpa pencilan"), (axes[1], [1, 2, 3, 4, 10], "Satu pencilan (10)")]:
        ax.plot(data, [1] * len(data), "o", color="#245ba8", markersize=9)
        m = sum(data) / len(data); med = sorted(data)[len(data) // 2]
        ax.axvline(m, color="#b91c1c", ls="--", label=f"Mean = {m:g}")
        ax.axvline(med, color="#15803d", ls=":", lw=2.5, label=f"Median = {med:g}")
        ax.set_yticks([]); ax.set_title(title); ax.legend(fontsize=8); ax.grid(axis="x", alpha=.3)
    fig.suptitle("Mean tertarik pencilan, median bertahan", fontweight="bold")
    fig.savefig(out / "pemusatan-mean-median-pencilan.png", dpi=160); plt.close(fig)
    houses = [100000, 100000, 300000, 500000, 2000000]
    fig, ax = plt.subplots(figsize=(8, 3.8), layout="constrained")
    ax.plot(houses, [1] * 5, "o", color="#245ba8", markersize=10)
    for x in houses: ax.annotate(f"${x:,}", (x, 1), textcoords="offset points", xytext=(0, 10), ha="center", fontsize=8)
    ax.axvline(600000, color="#b91c1c", ls="--", label="Mean = $600,000")
    ax.axvline(300000, color="#15803d", ls=":", lw=2.5, label="Median = $300,000")
    ax.set_yticks([]); ax.legend(fontsize=9); ax.grid(axis="x", alpha=.3)
    ax.set_title("Harga rumah (hlm. 9): mean, median, modus = $100,000")
    fig.savefig(out / "pemusatan-harga-rumah.png", dpi=160); plt.close(fig)

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts: render_charts()
