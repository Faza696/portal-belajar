"""Verifikasi subbab MSP 5.2: kovarians, korelasi, kombinasi linear.

Sumber: Chapter 5.pdf hlm. 12-21 (Levine 5e). Catatan koreksi deck:
hlm. 21 menulis sigma_Y = 193,21 (salah cetak; benar 193,71 seperti
hlm. 16), sehingga sigma_P deck 133,04 ikut salah — nilai terkoreksi
sigma_P = 133,30. Koefisien korelasi rho_XY tidak ada di deck; di sini
dihitung sebagai turunan rho = sigma_XY / (sigma_X * sigma_Y).
"""
import json
import math
from fractions import Fraction
from pathlib import Path


def f4(x):
    return f"{float(x):.4f}"


def verify():
    # Contoh Investment Returns (hlm. 14-17): return per $1000
    # kondisi: resesi (0,2), stabil (0,5), ekspansi (0,3)
    xs = [Fraction(-25), Fraction(50), Fraction(100)]
    ys = [Fraction(-200), Fraction(60), Fraction(350)]
    ps = [Fraction(2, 10), Fraction(5, 10), Fraction(3, 10)]
    ex = sum(x * p for x, p in zip(xs, ps))
    ey = sum(y * p for y, p in zip(ys, ps))
    varx = sum((x - ex) ** 2 * p for x, p in zip(xs, ps))
    vary = sum((y - ey) ** 2 * p for y, p in zip(ys, ps))
    cov = sum((x - ex) * (y - ey) * p for x, y, p in zip(xs, ys, ps))
    sdx, sdy = math.sqrt(float(varx)), math.sqrt(float(vary))
    rho = float(cov) / (sdx * sdy)  # turunan, tidak tampil di deck
    # Jumlah dua variabel acak (hlm. 18)
    e_sum = ex + ey
    var_sum = varx + vary + 2 * cov
    # Portofolio w = 0,4 di X (hlm. 20-21), terkoreksi
    w = Fraction(4, 10)
    e_p = w * ex + (1 - w) * ey
    var_p = w * w * varx + (1 - w) ** 2 * vary + 2 * w * (1 - w) * cov
    # Blueprint UTS Bagian II.1: E(X)=8, Var=16; E(Y)=12, Var=25; Cov=-4
    bp_var = 16 + 25 + 2 * (-4)
    assert float(cov) == 8250 and float(e_p) == 77
    assert f4(rho) == "0.9835" and f4(math.sqrt(float(var_p))) == "133.3004"
    return {
        "ex-msp-05-02-001": f"{float(ex):g}, {float(ey):g}",
        "ex-msp-05-02-002": f"{f4(sdx)}, {f4(sdy)}, {float(cov):g}",
        "ex-msp-05-02-003": f"{float(e_p):g}, {f4(math.sqrt(float(var_p)))}",
        "ex-msp-05-02-006": f"{8 + 12:g}, {bp_var:g}, {f4(math.sqrt(bp_var))}",
        "msp-05-02-003": f"{8 + 12:g}",
        "msp-05-02-004": f"{bp_var:g}",
        "msp-05-02-005": f4(math.sqrt(float(var_p))),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # PNG 1: return dua dana per kondisi ekonomi (hlm. 14)
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    cond = ["Resesi\n(p=0,2)", "Stabil\n(p=0,5)", "Ekspansi\n(p=0,3)"]
    x = np.arange(3)
    ax.bar(x - 0.2, [-25, 50, 100], width=0.4, label="Dana Pasif X", color="#2563eb")
    ax.bar(x + 0.2, [-200, 60, 350], width=0.4, label="Dana Agresif Y", color="#f59e0b")
    ax.axhline(0, color="#111827", lw=1)
    ax.set_xticks(x, cond)
    ax.set_ylabel("Return per $1000")
    ax.set_title("Investment Returns (hlm. 14): kedua dana naik-turun bersama")
    ax.legend()
    fig.savefig(out / "kovarians-portofolio.png", dpi=160)
    plt.close(fig)

    # PNG 2: sigma_{X+Y} sebagai fungsi korelasi (turunan)
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    rho = np.linspace(-1, 1, 201)
    varx, vary = 1875.0, 37525.0
    sd_sum = np.sqrt(varx + vary + 2 * rho * math.sqrt(varx * vary))
    ax.plot(rho, sd_sum, color="#2563eb", lw=2)
    ax.axvline(0.9835, color="#dc2626", ls="--", lw=1.4)
    ax.plot([0.9835], [math.sqrt(55900.0)], "o", color="#dc2626")
    ax.annotate("contoh deck: rho=0,9835\nsigma(X+Y)=236,43", xy=(0.9835, 236.43),
                xytext=(-0.75, 260), fontsize=10,
                arrowprops=dict(arrowstyle="->", color="#dc2626"))
    ax.set_xlabel("Korelasi rho_XY (turunan dari kovarians)")
    ax.set_ylabel("sigma_{X+Y}")
    ax.set_title("Ragam jumlah membesar saat kedua variabel bergerak searah")
    fig.savefig(out / "ragam-jumlah-korelasi.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
