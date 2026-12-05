"""Verifikasi subbab MSP 3.6: hubungan dua variabel dan etika (Chapter 3 hlm. 56-67).

Semua angka contoh dan soal hitungan subbab ini dihitung ulang dari data sumber:
- Kovarians sampel cov(X, Y) = sum((Xi - X-bar)(Yi - Y-bar)) / (n - 1) (hlm. 56),
  tanda kovarians (hlm. 57), dan koefisien korelasi r = cov(X, Y) / (Sx * Sy)
  (hlm. 58-59), dibaca lewat diagram pencar (hlm. 60).
- Contoh dosen hlm. 63 (nilai tes 1 melawan nilai tes 2) hanya mencetak
  r = 0,733 dan sumbu pencar 70-100; data mentahnya tidak tercetak, jadi
  contoh hitungan di portal memakai adaptasi berlabel di bawah ini.
- Bagian II portofolio memakai angka blueprint UTS (E(X) = 8%, Var(X) = 16;
  E(Y) = 12%, Var(Y) = 25; Cov(X, Y) = -4) untuk E(X + Y), Var(X + Y),
  dan sigma_{X+Y} (kovarians populasi, bukan sampel).

Pakai --details untuk rincian langkah, --render-charts untuk menggambar ulang PNG.
"""
import json, math
from fractions import Fraction
from pathlib import Path

# Adaptasi berlabel Contoh 1-2: jam belajar (X) melawan nilai kuis (Y), 5 siswa.
# Sumber hlm. 56-60 tidak mencetak dataset mentah berpasangan.
BELAJAR_X = [2, 4, 6, 8, 10]
BELAJAR_Y = [55, 65, 70, 85, 90]

# Adaptasi berlabel Contoh 4: harga (X, ribu rupiah) melawan unit terjual (Y).
HARGA_X = [10, 20, 30, 40, 50]
TERJUAL_Y = [90, 70, 55, 40, 25]

# Data pencar kovarians nol untuk grafik (pola U simetris, cov tepat 0).
NOL_X = [1, 2, 3, 4, 5, 6]
NOL_Y = [9, 4, 1, 1, 4, 9]

# Data jebakan korelasi untuk grafik: hubungan melengkung dan satu pencilan.
LENGKUNG_X = list(range(1, 11))
LENGKUNG_Y = [x * x for x in LENGKUNG_X]
PENCILAN_X = [1, 2, 3, 4, 5, 6, 7, 8, 20]
PENCILAN_Y = [5, 3, 6, 4, 5, 3, 6, 4, 20]

# Bagian II portofolio (blueprint UTS): kovarians populasi dua saham.
PORTO = {"EX": 8, "VarX": 16, "EY": 12, "VarY": 25, "Cov": -4}

# Soal YAML 003/005: empat pasangan kecil.
SOAL_X = [1, 2, 3, 4]
SOAL_Y = [2, 4, 5, 8]


def fmt(v):
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else f"{float(v):g}"
    return f"{v:g}" if isinstance(v, float) else str(v)


def sample_cov_corr(xs, ys):
    """Kovarians sampel (pembagi n - 1) dan koefisien korelasi Pearson."""
    n = len(xs)
    xb = Fraction(sum(xs), n)
    yb = Fraction(sum(ys), n)
    prod = sum((Fraction(x) - xb) * (Fraction(y) - yb) for x, y in zip(xs, ys))
    cov = prod / (n - 1)
    ssx = sum((Fraction(x) - xb) ** 2 for x in xs)
    ssy = sum((Fraction(y) - yb) ** 2 for y in ys)
    sx = math.sqrt(float(ssx / (n - 1)))
    sy = math.sqrt(float(ssy / (n - 1)))
    r = float(cov) / (sx * sy)
    return {"xb": xb, "yb": yb, "prod": prod, "cov": cov, "ssx": ssx, "ssy": ssy,
            "sx": sx, "sy": sy, "r": r}


def verify(details=False):
    # Contoh 1-2: jam belajar melawan nilai kuis
    b = sample_cov_corr(BELAJAR_X, BELAJAR_Y)
    assert b["xb"] == 6 and b["yb"] == 73
    assert b["prod"] == 180 and b["cov"] == 45
    assert b["ssx"] == 40 and b["ssy"] == 830
    assert f"{b['sx']:.4f}" == "3.1623" and f"{b['sy']:.4f}" == "14.4049"
    assert f"{b['r']:.4f}" == "0.9879"
    assert b["cov"] > 0  # bergerak searah (hlm. 57)

    # Contoh 4: harga melawan unit terjual (kovarians negatif)
    h = sample_cov_corr(HARGA_X, TERJUAL_Y)
    assert h["prod"] == -1600 and h["cov"] == -400
    assert h["ssx"] == 1000 and h["ssy"] == 2570
    assert f"{h['sx']:.4f}" == "15.8114" and f"{h['sy']:.4f}" == "25.3476"
    assert f"{h['r']:.4f}" == "-0.9981"
    assert h["cov"] < 0  # bergerak berlawanan arah (hlm. 57)

    # Pencar kovarians nol (grafik): pola U simetris -> produk simpangan berjumlah 0
    nol = sample_cov_corr(NOL_X, NOL_Y)
    assert nol["prod"] == 0 and nol["cov"] == 0 and nol["r"] == 0.0

    # Jebakan korelasi (grafik): r tinggi pada hubungan melengkung dan pencilan
    lengkung = sample_cov_corr(LENGKUNG_X, LENGKUNG_Y)
    assert f"{lengkung['r']:.4f}" == "0.9746"  # r tinggi, tetapi hubungannya melengkung
    pencilan = sample_cov_corr(PENCILAN_X, PENCILAN_Y)
    pencilan_tanpa = sample_cov_corr(PENCILAN_X[:8], PENCILAN_Y[:8])
    assert f"{pencilan['r']:.4f}" == "0.8935"        # dengan satu titik jauh (20, 20)
    assert f"{pencilan_tanpa['r']:.4f}" == "0.0000"  # tanpa titik itu, tidak ada pola sama sekali

    # Bagian II portofolio: E(X + Y), Var(X + Y) = VarX + VarY + 2 Cov, sigma
    e_sum = PORTO["EX"] + PORTO["EY"]
    var_sum = PORTO["VarX"] + PORTO["VarY"] + 2 * PORTO["Cov"]
    assert e_sum == 20 and var_sum == 33
    assert f"{math.sqrt(var_sum):.4f}" == "5.7446"
    # Pembanding: bila Cov = 0, Var(X + Y) = 41 (lebih besar) -> diversifikasi
    assert PORTO["VarX"] + PORTO["VarY"] == 41

    # Soal YAML 003 (kovarians) dan 005 (korelasi) dari empat pasangan kecil
    s = sample_cov_corr(SOAL_X, SOAL_Y)
    assert s["prod"] == Fraction(19, 2) and s["cov"] == Fraction(19, 6)
    assert f"{float(s['cov']):.4f}" == "3.1667"
    assert s["ssx"] == 5 and s["ssy"] == Fraction(75, 4)
    assert f"{s['sx']:.4f}" == "1.2910" and f"{s['sy']:.4f}" == "2.5000"
    assert f"{s['r']:.4f}" == "0.9812"

    results = {
        # Contoh 1 (mudah): kovarians sampel jam belajar melawan nilai
        "ex-msp-03-06-001": f"{fmt(b['cov'])}",
        # Contoh 2 (sedang): Sx, Sy, dan r dari data yang sama
        "ex-msp-03-06-002": f"{b['sx']:.4f}, {b['sy']:.4f}, {b['r']:.4f}",
        # Contoh 3 (sedang): membaca r dosen hlm. 63 (0,733) - kualitatif, tanpa hitungan baru
        "ex-msp-03-06-003": "0.733",
        # Contoh 4 (ujian): kovarians dan r harga melawan unit terjual
        "ex-msp-03-06-004": f"{fmt(h['cov'])}, {h['r']:.4f}",
        # Latihan Bagian II portofolio: E(X + Y), Var(X + Y), sigma_{X+Y}
        "ex-msp-03-06-007": f"{e_sum}, {var_sum}, {math.sqrt(var_sum):.4f}",
        # Soal hitungan
        "msp-03-06-003": f"{float(s['cov']):.4f}",
        "msp-03-06-005": f"{s['r']:.4f}",
    }
    if details:
        print(f"belajar: X-bar = {fmt(b['xb'])}, Y-bar = {fmt(b['yb'])}, jumlah produk = {fmt(b['prod'])}")
        print(f"cov = {fmt(b['cov'])}, Sx = {b['sx']:.4f}, Sy = {b['sy']:.4f}, r = {b['r']:.4f}")
        print(f"harga: cov = {fmt(h['cov'])}, Sx = {h['sx']:.4f}, Sy = {h['sy']:.4f}, r = {h['r']:.4f}")
        print(f"nol: cov = {fmt(nol['cov'])}, r = {nol['r']}")
        print(f"lengkung r = {lengkung['r']:.4f}; pencilan r = {pencilan['r']:.4f}, tanpa pencilan r = {pencilan_tanpa['r']:.4f}")
        print(f"portofolio: E = {e_sum}, Var = {var_sum}, sigma = {math.sqrt(var_sum):.4f}")
        print(f"soal: cov = {float(s['cov']):.4f}, r = {s['r']:.4f}")
    return results


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # 1. Tiga diagram pencar: kovarians positif, negatif, dan nol (hlm. 57 dan 60)
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.6), layout="constrained")
    panels = [
        (BELAJAR_X, BELAJAR_Y, "Kovarians positif\n(jam belajar vs nilai)", "cov = 45, r = 0,9879"),
        (HARGA_X, TERJUAL_Y, "Kovarians negatif\n(harga vs unit terjual)", "cov = -400, r = -0,9981"),
        (NOL_X, NOL_Y, "Kovarians nol\n(pola U simetris)", "cov = 0, r = 0"),
    ]
    for ax, (xs, ys, title, note) in zip(axes, panels):
        ax.scatter(xs, ys, color="#245ba8", s=55, zorder=3)
        ax.set_title(title, fontsize=10, fontweight="bold")
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.grid(alpha=0.3)
        ax.annotate(note, (0.04, 0.94), xycoords="axes fraction", fontsize=8, va="top")
    fig.suptitle("Tanda kovarians terlihat dari arah awan titik", fontweight="bold")
    fig.savefig(out / "pencar-kovarians-tanda.png", dpi=160)
    plt.close(fig)

    # 2. Jebakan korelasi: r tinggi bukan bukti hubungan lurus atau sebab-akibat
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.0), layout="constrained")
    lengkung = sample_cov_corr(LENGKUNG_X, LENGKUNG_Y)
    pencilan = sample_cov_corr(PENCILAN_X, PENCILAN_Y)
    pencilan_tanpa = sample_cov_corr(PENCILAN_X[:8], PENCILAN_Y[:8])
    axes[0].scatter(LENGKUNG_X, LENGKUNG_Y, color="#245ba8", s=55, zorder=3)
    axes[0].plot(LENGKUNG_X, LENGKUNG_Y, color="#b91c1c", lw=1.2, ls="--")
    axes[0].set_title(f"Hubungan melengkung, tetapi r = {lengkung['r']:.4f}".replace(".", ","),
                      fontsize=10, fontweight="bold")
    axes[0].set_xlabel("X")
    axes[0].set_ylabel("Y = X kuadrat")
    axes[0].grid(alpha=0.3)
    axes[1].scatter(PENCILAN_X[:8], PENCILAN_Y[:8], color="#245ba8", s=55, zorder=3,
                    label=f"8 titik biasa (r = {pencilan_tanpa['r']:.4f})".replace(".", ","))
    axes[1].scatter([20], [20], color="#b91c1c", s=80, zorder=4,
                    label=f"1 titik jauh (r menjadi {pencilan['r']:.4f})".replace(".", ","))
    axes[1].set_title("Satu pencilan menciptakan korelasi semu", fontsize=10, fontweight="bold")
    axes[1].set_xlabel("X")
    axes[1].set_ylabel("Y")
    axes[1].grid(alpha=0.3)
    axes[1].legend(fontsize=8, loc="upper left")
    fig.suptitle("Korelasi tinggi tidak membuktikan hubungan lurus, apalagi sebab-akibat",
                 fontweight="bold")
    fig.savefig(out / "jebakan-korelasi.png", dpi=160)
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
