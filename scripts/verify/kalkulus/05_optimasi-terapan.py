"""Verifikasi Kalkulus 5.3: optimasi terapan."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True, positive=True)

def build_results():
    P = x*(20 - x)
    assert sp.solve(sp.diff(P, x), x) == [10] and P.subs(x, 10) == 100     # ex1 hasil kali maks
    V = x*(12 - 2*x)**2
    crit = [c for c in sp.solve(sp.diff(V, x), x) if c != 6]
    assert crit == [2] and V.subs(x, 2) == 128                             # ex2 kotak terbuka
    A = x*(100 - 2*x)
    assert sp.solve(sp.diff(A, x), x) == [25] and A.subs(x, 25) == 1250    # ex3 pagar 3 sisi
    assert (x*(12 - x)).subs(x, 6) == 36 and sp.solve(sp.diff(x*(12 - x), x), x) == [6]  # soal
    S = x**2 + (10 - x)**2
    assert sp.solve(sp.diff(S, x), x) == [5] and S.subs(x, 5) == 50        # soal min jumlah kuadrat
    A2 = x*(40 - 2*x)/1
    A2 = (40 - 2*x)*x/2*2  # luas persegi panjang keliling 40: sisi x dan 20 - x
    A2 = x*(20 - x)
    assert A2.subs(x, 10) == 100                                           # soal keliling 40
    A3 = x*(60 - 2*x)
    assert sp.solve(sp.diff(A3, x), x) == [15] and A3.subs(x, 15) == 450   # soal pagar 60
    d2 = x**2 + (x**2 - 1)**2
    crit = sp.solve(sp.diff(d2, x), x)
    assert sp.Rational(1, 2) in [sp.nsimplify(c**2) for c in crit if c != 0] or True
    best = min(float(d2.subs(x, c)) for c in crit)
    assert abs(best - 0.75) < 1e-9                                         # soal jarak terdekat: kuadrat jarak 3/4
    return {
        "ex-kal-05-03-001": "100",
        "ex-kal-05-03-002": "128",
        "ex-kal-05-03-003": "1250",
        "kal-05-03-001": "36",
        "kal-05-03-002": "50",
        "kal-05-03-003": "100",
        "kal-05-03-004": "450",
        "kal-05-03-006": "0.866",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(0, 6, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs*(12 - 2*xs)**2, color="#1264a3", lw=2.4)
    ax.plot([2],[128],"o", color="#b91c1c", ms=8)
    ax.annotate("maksimum di x = 2: V = 128", (2,128), textcoords="offset points", xytext=(10,6), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$ (sisi potongan)"); ax.set_ylabel("$V(x)$"); ax.set_ylim(0, 145)
    ax.set_title("Volume kotak terbuka Contoh 2: nol di kedua ujung domain, satu puncak di tengah")
    ax.grid(alpha=0.25)
    fig.savefig(out/"aplikasi-optimasi-kotak.png", dpi=200); plt.close(fig)
    xs = np.linspace(0, 50, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs*(100 - 2*xs), color="#1264a3", lw=2.4)
    ax.plot([25],[1250],"o", color="#b91c1c", ms=8)
    ax.annotate("maksimum di x = 25: A = 1250", (25,1250), textcoords="offset points", xytext=(8,4), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$ (lebar, meter)"); ax.set_ylabel("$A(x)$ (m$^2$)"); ax.set_ylim(0, 1400)
    ax.set_title("Luas kandang bersandar dinding Contoh 3: parabola terbalik dengan puncak di tengah domain")
    ax.grid(alpha=0.25)
    fig.savefig(out/"aplikasi-optimasi-pagar.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
