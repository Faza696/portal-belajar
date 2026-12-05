"""Verifikasi subbab MSP 3.4: statistik Excel dan ukuran populasi (Chapter 3 hlm. 39-50).

Semua angka contoh dan soal hitungan subbab ini dihitung ulang dari data sumber:
- Keluaran Descriptive Statistics Excel untuk harga rumah hlm. 41
  (2.000.000, 500.000, 300.000, 100.000, 100.000 dolar).
- Parameter populasi (mu, sigma^2, sigma, pembagi N) melawan statistik sampel
  (x-bar, S^2, S, pembagi n-1) pada data yang sama.
- Aturan empiris untuk skor SAT matematika (mu = 500, sigma = 90, hlm. 49).
- Aturan Chebyshev (1 - 1/k^2) untuk k = 2 dan k = 3 (hlm. 50).

Pakai --details untuk rincian langkah, --render-charts untuk menggambar ulang PNG.
"""
import json, math, statistics
from fractions import Fraction
from pathlib import Path

from scipy import stats

PRICES = [2_000_000, 500_000, 300_000, 100_000, 100_000]  # hlm. 9 dan 41


def fmt(v):
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else f"{float(v):g}"
    return f"{v:g}" if isinstance(v, float) else str(v)


def verify(details=False):
    n = len(PRICES)
    mean = Fraction(sum(PRICES), n)
    ss = sum((Fraction(x) - mean) ** 2 for x in PRICES)
    pop_var = ss / n
    samp_var = ss / (n - 1)
    pop_sd = math.sqrt(float(pop_var))
    samp_sd = math.sqrt(float(samp_var))
    se = samp_sd / math.sqrt(n)

    # Cek silang dengan pustaka statistik dan nilai tercetak pada keluaran Excel hlm. 41
    assert abs(statistics.mean(PRICES) - float(mean)) < 1e-9
    assert abs(statistics.pvariance(PRICES) - float(pop_var)) < 1e-3
    assert abs(statistics.variance(PRICES) - float(samp_var)) < 1e-3
    assert f"{se:.4f}" == "357770.8764"  # Standard Error tercetak di hlm. 41
    assert f"{stats.kurtosis(PRICES, bias=False):.9f}" == "4.130126953"  # Kurtosis hlm. 41
    assert f"{stats.skew(PRICES, bias=False):.9f}" == "2.006835938"  # Skewness hlm. 41
    assert samp_var / pop_var == Fraction(n, n - 1)  # rasio 5/4 untuk N = 5

    # Aturan empiris SAT hlm. 49: mu = 500, sigma = 90
    mu, sigma = 500, 90
    bands = [(mu - k * sigma, mu + k * sigma) for k in (1, 2, 3)]
    assert bands == [(410, 590), (320, 680), (230, 770)]
    exact = [stats.norm.cdf(k) - stats.norm.cdf(-k) for k in (1, 2, 3)]

    # Aturan Chebyshev hlm. 50: (1 - 1/k^2) untuk k > 1
    cheb = {k: Fraction(k * k - 1, k * k) for k in (2, 3, 4)}
    assert cheb[2] == Fraction(3, 4) and cheb[3] == Fraction(8, 9) and cheb[4] == Fraction(15, 16)

    # Latihan Bagian II (ex-msp-03-04-007): enam gudang sebagai populasi lengkap
    gudang = [4, 6, 8, 10, 12, 14]
    g_mu = Fraction(sum(gudang), len(gudang))
    g_ss = sum((Fraction(x) - g_mu) ** 2 for x in gudang)
    g_var = g_ss / len(gudang)
    g_sd = math.sqrt(float(g_var))
    assert g_mu == 9 and g_ss == 70 and g_var == Fraction(35, 3)
    assert f"{g_sd:.4f}" == "3.4157"
    assert f"{float(g_mu) - 2 * g_sd:.4f}" == "2.1687"
    assert f"{float(g_mu) + 2 * g_sd:.4f}" == "15.8313"
    # Rasio ragam sampel terhadap ragam populasi = N/(N-1) = 6/5
    assert (g_ss / (len(gudang) - 1)) / g_var == Fraction(6, 5)

    # Soal 003: populasi 4, 6, 8, 10, 12
    small = [4, 6, 8, 10, 12]
    sm = Fraction(sum(small), len(small))
    ss_small = sum((Fraction(x) - sm) ** 2 for x in small)
    pop_sd_small = math.sqrt(float(ss_small / len(small)))

    results = {
        # Contoh 1 (mudah): membaca keluaran Excel hlm. 41, mean dan jangkauan diverifikasi manual
        "ex-msp-03-04-001": f"{fmt(mean)}, {max(PRICES) - min(PRICES)}",
        # Contoh 2 (sedang): populasi melawan sampel pada harga rumah yang sama
        "ex-msp-03-04-002": f"{fmt(pop_var)}, {pop_sd:.4f}, {fmt(samp_var)}, {samp_sd:g}",
        # Contoh 3 (sedang): interval aturan empiris SAT hlm. 49
        "ex-msp-03-04-003": ", ".join(f"{a}, {b}" for a, b in bands),
        # Contoh 4 (ujian): Chebyshev k = 2 (75%) dan k = 3 (88,8889%), interval SAT mu +/- 2 sigma
        "ex-msp-03-04-004": f"{float(cheb[2] * 100):g}, {float(cheb[3] * 100):.4f}, {bands[1][0]}, {bands[1][1]}",
        # Latihan Bagian II: mu, sigma^2, sigma, batas bawah/atas Chebyshev k = 2
        "ex-msp-03-04-007": f"{fmt(g_mu)}, {float(g_var):.4f}, {g_sd:.4f}, {float(g_mu) - 2 * g_sd:.4f}, {float(g_mu) + 2 * g_sd:.4f}",
        # Soal hitungan
        "msp-03-04-003": f"{pop_sd_small:.4f}",
        "msp-03-04-004": f"{bands[1][0]}, {bands[1][1]}",
        "msp-03-04-005": f"{float(cheb[4] * 100):g}",
    }
    if details:
        print(f"mean = {fmt(mean)}, SS = {fmt(ss)}, N = {n}")
        print(f"sigma^2 = {fmt(pop_var)}, sigma = {pop_sd:.4f}")
        print(f"S^2 = {fmt(samp_var)}, S = {samp_sd:g}, SE = {se:.4f}")
        print(f"rasio S^2/sigma^2 = {samp_var / pop_var} = {float(samp_var / pop_var):g}")
        print(f"kurtosis Excel = {stats.kurtosis(PRICES, bias=False):.9f}, skewness = {stats.skew(PRICES, bias=False):.9f}")
        print(f"interval empiris SAT = {bands}")
        print(f"persentase normal eksak 1/2/3 sigma = {[f'{p * 100:.4f}' for p in exact]}")
        print(f"Chebyshev k=2,3,4 = {[f'{float(v * 100):.4f}%' for v in cheb.values()]}")
        print(f"soal 003: mean = {fmt(sm)}, SS = {fmt(ss_small)}, sigma = {pop_sd_small:.4f}")
    return results


def render_charts():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # 1. Kurva normal aturan empiris untuk SAT (mu = 500, sigma = 90), hlm. 47-49
    mu, sigma = 500, 90
    x = np.linspace(mu - 3.6 * sigma, mu + 3.6 * sigma, 600)
    y = stats.norm.pdf(x, mu, sigma)
    fig, ax = plt.subplots(figsize=(9, 4.2), layout="constrained")
    ax.plot(x, y, color="#245ba8", lw=2)
    bands = [
        (3, "99,7% (mu +/- 3 sigma)", "#c7d8f2"),
        (2, "95% (mu +/- 2 sigma)", "#8fb0e0"),
        (1, "68% (mu +/- 1 sigma)", "#245ba8"),
    ]
    for k, label, color in bands:
        mask = (x >= mu - k * sigma) & (x <= mu + k * sigma)
        ax.fill_between(x[mask], y[mask], color=color, alpha=0.85, label=label)
    for k in (1, 2, 3):
        for edge in (mu - k * sigma, mu + k * sigma):
            ax.axvline(edge, color="#444444", lw=0.8, ls="--")
            ax.annotate(f"{edge}", (edge, 0.00012), ha="center", fontsize=8, rotation=90)
    ax.axvline(mu, color="#b91c1c", lw=1.5)
    ax.annotate("mu = 500", (mu, max(y) * 0.92), ha="center", fontsize=9, color="#b91c1c")
    ax.set_xlabel("Skor SAT matematika")
    ax.set_ylabel("Kepadatan")
    ax.set_title("Aturan empiris untuk skor SAT (mu = 500, sigma = 90)", fontweight="bold")
    ax.legend(loc="upper left", fontsize=8)
    ax.grid(axis="y", alpha=0.3)
    fig.savefig(out / "aturan-empiris-kurva-normal.png", dpi=160)
    plt.close(fig)

    # 2. Jaminan Chebyshev melawan aturan empiris pada k = 1, 2, 3 (hlm. 50 melawan 47-48)
    ks = [1, 2, 3]
    cheb_pct = [max(0.0, float(Fraction(k * k - 1, k * k) * 100)) for k in ks]
    emp_pct = [float((stats.norm.cdf(k) - stats.norm.cdf(-k)) * 100) for k in ks]
    fig, ax = plt.subplots(figsize=(8.5, 4.2), layout="constrained")
    pos = np.arange(len(ks))
    w = 0.36
    b1 = ax.bar(pos - w / 2, cheb_pct, w, color="#b91c1c", label="Chebyshev (jaminan minimum, sebaran apa pun)")
    b2 = ax.bar(pos + w / 2, emp_pct, w, color="#245ba8", label="Aturan empiris (sebaran lonceng saja)")
    for bars in (b1, b2):
        for rect in bars:
            h = rect.get_height()
            label = f"{h:.2f}%".replace(".", ",") if h > 0 else "0% (tidak ada jaminan)"
            ax.annotate(label, (rect.get_x() + rect.get_width() / 2, h + 1.5),
                        ha="center", fontsize=8)
    ax.set_xticks(pos, [f"k = {k} (mu +/- {k} sigma)" for k in ks])
    ax.set_ylabel("Persentase data di dalam interval (%)")
    ax.set_ylim(0, 112)
    ax.set_title("Chebyshev melawan aturan empiris", fontweight="bold")
    ax.legend(fontsize=8, loc="upper left")
    ax.grid(axis="y", alpha=0.3)
    fig.savefig(out / "chebyshev-vs-empiris.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--details", action="store_true")
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify(details=a.details)))
    if a.render_charts:
        render_charts()
