"""Verifikasi Kalkulus 1.4: interval dan pertidaksamaan (materi 1.pdf hlm. 7-8, 46-47, 49, 64)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def S(expr):
    return str(sp.solve_univariate_inequality(expr, x, relational=False))

def build_results():
    # mudah: 3x-5<10 -> x<5
    assert S(3*x-5 < 10) == "Interval.open(-oo, 5)"
    # sedang: x^2-5x+6<0 -> (2,3)
    assert S(x**2-5*x+6 < 0) == "Interval.open(2, 3)"
    # ujian: (x-1)/(x+2)>=0 -> (-inf,-2) U [1,inf)
    s = S((x-1)/(x+2) >= 0)
    assert s == "Union(Interval.open(-oo, -2), Interval(1, oo))", s
    results = {
        "ex-kal-01-04-001": "5",
        "ex-kal-01-04-002": "2, 3",
        "ex-kal-01-04-003": "-2, 1",
        "kal-01-04-001": "3",
        "kal-01-04-003": "2",
        "kal-01-04-004": "4",
        "kal-01-04-006": "4",
    }
    # soal checks
    assert S(2*x+4 >= 10) == "Interval(3, oo)"
    assert S(x**2-4 > 0) == "Union(Interval.open(-oo, -2), Interval.open(2, oo))"
    assert S((x-1)*(x-4) <= 0) == "Interval(1, 4)"
    inter = sp.Interval(1, 6).intersect(sp.Interval.open(3, 9))
    assert inter == sp.Interval.Lopen(3, 6)
    # bilangan bulat terkecil di (3,6] adalah 4
    assert min(n for n in range(-10, 20) if n in inter) == 4
    # rasional (x+3)/(x-2): tak terdefinisi di x=2
    assert sp.singularities((x+3)/(x-2), x) == {2}
    return results

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    # 1: tabel tanda kuadrat x^2-5x+6
    xs = np.linspace(0.5, 4.5, 400); ys = xs**2 - 5*xs + 6
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, ys, color="#1264a3", lw=2.2)
    mask = (xs > 2) & (xs < 3)
    ax.fill_between(xs[mask], ys[mask], 0, color="#b91c1c", alpha=0.18)
    for v in (2, 3):
        ax.plot([v],[0],"o", color="#b91c1c", ms=7)
    ax.axhline(0, color="#37465b", lw=1)
    ax.annotate("negatif pada (2, 3):\ndaerah penyelesaian $x^2-5x+6<0$", (2.5, -0.35), ha="center", color="#b91c1c", fontsize=9)
    ax.annotate("positif", (1.0, 1.6), fontsize=9); ax.annotate("positif", (4.0, 1.6), fontsize=9)
    ax.set_xlabel("$x$"); ax.set_ylabel("$x^2-5x+6$")
    ax.set_title("Tanda kuadrat berubah hanya di akar 2 dan 3: positif, negatif, positif")
    ax.grid(alpha=0.25)
    fig.savefig(out/"pertidaksamaan-tanda-kuadrat.png", dpi=200); plt.close(fig)
    # 2: garis bilangan penyelesaian rasional (-inf,-2) U [1,inf)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot([-6,-2],[0,0], color="#1264a3", lw=6, solid_capstyle="butt")
    ax.plot([1,6],[0,0], color="#1264a3", lw=6, solid_capstyle="butt")
    ax.plot([-2],[0],"o", ms=13, mfc="white", mec="#b91c1c", mew=2)
    ax.annotate("-2: penyebut nol,\ndikeluarkan (lingkaran kosong)", (-2,0), textcoords="offset points", xytext=(0,14), ha="center", fontsize=9, color="#b91c1c")
    ax.plot([1],[0],"o", ms=11, color="#2e7d32")
    ax.annotate("1: pembilang nol,\ndimasukkan (titik penuh)", (1,0), textcoords="offset points", xytext=(0,-46), ha="center", fontsize=9, color="#2e7d32")
    ax.set_xlim(-6.5,6.5); ax.set_ylim(-0.7,0.7); ax.set_yticks([])
    ax.set_title("Penyelesaian $(x-1)/(x+2) \\geq 0$: $(-\\infty, -2) \\cup [1, \\infty)$")
    ax.grid(alpha=0.2, axis="x")
    fig.savefig(out/"pertidaksamaan-garis-rasional.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
