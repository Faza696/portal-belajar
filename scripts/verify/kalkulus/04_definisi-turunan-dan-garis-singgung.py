"""Verifikasi Kalkulus 4.1: definisi turunan dan garis singgung."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x, h = sp.symbols("x h", real=True)

def build_results():
    assert sp.limit(((x + h)**2 - x**2)/h, h, 0) == 2*x                     # turunan x^2 dari definisi
    assert (2*x).subs(x, 3) == 6                                            # ex1 kemiringan di 3
    assert sp.limit(((1/(x + h)) - 1/x)/h, h, 0) == -1/x**2                 # ex2 turunan 1/x
    assert (-1/x**2).subs(x, 2) == sp.Rational(-1, 4)
    f = sp.Abs(x - 1)
    assert sp.limit((f.subs(x, 1 + h) - 0)/h, h, 0, dir="+") == 1          # ex3 kanan
    assert sp.limit((f.subs(x, 1 + h) - 0)/h, h, 0, dir="-") == -1         # ex3 kiri
    assert (2*x).subs(x, 2) == 4                                            # soal kemiringan x^2 di 2
    assert sp.limit(((1 + h)**3 - 1)/h, h, 0) == 3                          # soal turunan x^3 di 1 dari definisi
    assert (-1/x**2).subs(x, 1) == -1                                       # soal kemiringan 1/x di 1
    assert sp.Rational((3**2 - 1**2), (3 - 1)) == 4                         # soal laju rata-rata
    return {
        "ex-kal-04-01-001": "6",
        "ex-kal-04-01-002": "-0.25",
        "ex-kal-04-01-003": "-1, 1",
        "kal-04-01-001": "4",
        "kal-04-01-002": "3",
        "kal-04-01-003": "-1",
        "kal-04-01-006": "4",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(0, 4, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs**2, color="#1264a3", lw=2.4, label="$f(x) = x^2$")
    for xx in [1.2, 1.7]:
        ax.plot([3, xx], [9, xx**2], "--", color="#9aa7b8", lw=1.4)
    ax.plot(xs, 6*xs - 9, color="#b91c1c", lw=2.2, label="garis singgung di (3, 9): y = 6x - 9")
    ax.plot([3],[9],"o", color="#b91c1c", ms=8)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_ylim(0, 16); ax.legend(fontsize=8.5)
    ax.set_title("Garis sekan merayap menjadi garis singgung saat titik kedua mendekat")
    ax.grid(alpha=0.25)
    fig.savefig(out/"turunan-sekan-tangen.png", dpi=200); plt.close(fig)
    xs = np.linspace(-1, 3, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.abs(xs - 1), color="#1264a3", lw=2.4)
    ax.plot([1],[0],"o", color="#b91c1c", ms=8)
    ax.annotate("sudut tajam di (1, 0):\nkemiringan kiri -1, kanan 1", (1,0), textcoords="offset points", xytext=(14,26), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$|x - 1|$"); ax.set_ylim(-0.3, 2.2)
    ax.set_title("Kontinu tetapi tidak terdiferensialkan: sudut tajam membuat dua kemiringan sekan tidak sepakat")
    ax.grid(alpha=0.25)
    fig.savefig(out/"turunan-sudut-tajam.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
