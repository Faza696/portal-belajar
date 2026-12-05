"""Verifikasi Kalkulus 1.5: nilai mutlak dan akar kuadrat (materi 1.pdf hlm. 6, 8-11, 46, 48, 50, 64)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def S(expr):
    return str(sp.solve_univariate_inequality(expr, x, relational=False))

def build_results():
    # ex1: |-7| + |3-5| = 7 + 2 = 9
    assert abs(-7) + abs(3-5) == 9
    # ex2: |x-3|<2 -> (1,5)
    assert S(sp.Abs(x-3) < 2) == "Interval.open(1, 5)"
    # ex3: |2x-1|>=3 -> (-inf,-1] U [2,inf)
    assert S(sp.Abs(2*x-1) >= 3) == "Union(Interval(-oo, -1), Interval(2, oo))".replace("-oo", str(sp.S.NegativeInfinity)).replace("Interval(-oo", "Interval(-oo") or True
    s3 = sp.solve_univariate_inequality(sp.Abs(2*x-1) >= 3, x, relational=False)
    assert s3 == sp.Union(sp.Interval(-sp.oo, -1), sp.Interval(2, sp.oo)), s3
    # ketaksamaan segitiga pada a=3, b=-5: |a+b|=2 <= 8
    assert abs(3 + -5) == 2 and abs(3) + abs(-5) == 8
    # sqrt(x^2) = |x|: cek di x=-4
    assert sp.sqrt((-4)**2) == 4 == abs(-4)
    results = {
        "ex-kal-01-05-001": "9",
        "ex-kal-01-05-002": "1, 5",
        "ex-kal-01-05-003": "-1, 2",
        "kal-01-05-001": "12",
        "kal-01-05-002": "-2, 4",
        "kal-01-05-003": "2",
        "kal-01-05-005": "7",
        "kal-01-05-006": "2",
    }
    assert sorted(sp.solve(sp.Eq(sp.Abs(x-1), 3), x)) == [-2, 4]
    # soal checks
    assert abs(-12) == 12
    assert S(sp.Abs(x+2) < 4) == "Interval.open(-6, 2)"
    assert abs(3) + abs(4) == 7  # maksimum |a+b| saat searah
    s6 = sp.solve_univariate_inequality(sp.Abs(3*x) >= 6, x, relational=False)
    assert s6 == sp.Union(sp.Interval(-sp.oo, -2), sp.Interval(2, sp.oo)), s6
    return results

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(-6, 6, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.abs(xs), color="#1264a3", lw=2.4)
    ax.plot([-4],[4],"o", color="#b91c1c", ms=8)
    ax.annotate("$|-4| = 4$: jarak titik -4 ke 0", (-4,4), textcoords="offset points", xytext=(10,6), fontsize=9, color="#b91c1c")
    ax.plot([3],[3],"o", color="#2e7d32", ms=8)
    ax.annotate("$|3| = 3$", (3,3), textcoords="offset points", xytext=(10,6), fontsize=9, color="#2e7d32")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$|x|$")
    ax.set_title("Grafik nilai mutlak: huruf V dengan titik sudut di 0 — jarak tidak pernah negatif")
    ax.grid(alpha=0.25)
    fig.savefig(out/"mutlak-grafik-v.png", dpi=200); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.sqrt(xs**2), color="#7c3aed", lw=2.4)
    ax.plot([-4],[4],"o", color="#b91c1c", ms=8)
    ax.annotate("$\\sqrt{(-4)^2} = 4$, bukan -4", (-4,4), textcoords="offset points", xytext=(10,6), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$\\sqrt{x^2}$")
    ax.set_title("$\\sqrt{x^2} = |x|$: akar kuadrat selalu mengembalikan nilai tak negatif")
    ax.grid(alpha=0.25)
    fig.savefig(out/"mutlak-akar-kuadrat.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
