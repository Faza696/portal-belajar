"""Verifikasi Kalkulus 5.1: ekstrem dan titik kritis."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    f = x**3 - 3*x
    crit = sp.solve(sp.diff(f, x), x)
    assert sorted(crit) == [-1, 1]
    vals = {c: f.subs(x, c) for c in [-2, -1, 1, 2]}
    assert max(vals.values()) == 2 and min(vals.values()) == -2          # ex1 di [-2, 2]
    g = x**2 - 4*x + 3
    assert sp.solve(sp.diff(g, x), x) == [2] and g.subs(x, 2) == -1      # ex2 minimum lokal
    h = x**3 - 3*x**2
    vals3 = {c: h.subs(x, c) for c in [0, 2, 3]}
    assert vals3 == {0: 0, 2: -4, 3: 0}                                   # ex3 di [0, 3]: maks 0, min -4
    assert sp.solve(sp.diff(x**2 - 6*x, x), x) == [3]                     # soal titik kritis
    f2 = {c: f.subs(x, c) for c in [0, 1, 2]}
    assert max(f2.values()) == 2                                         # soal maks di [0, 2]
    assert (1/x).subs(x, 1) == 1                                          # soal maks 1/x di [1, 3]
    return {
        "ex-kal-05-01-001": "2, -2",
        "ex-kal-05-01-002": "-1",
        "ex-kal-05-01-003": "0, -4",
        "kal-05-01-001": "3",
        "kal-05-01-002": "2",
        "kal-05-01-005": "1",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(-2, 2, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs**3 - 3*xs, color="#1264a3", lw=2.4)
    for xx, lab in [(-2, "ujung: -2"), (-1, "kritis: 2"), (1, "kritis: -2"), (2, "ujung: 2")]:
        ax.plot([xx],[xx**3 - 3*xx],"o", color="#b91c1c", ms=7)
        ax.annotate(lab, (xx, xx**3 - 3*xx), textcoords="offset points", xytext=(4,8), fontsize=8.5, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$x^3 - 3x$"); ax.set_ylim(-3.4, 3.4)
    ax.set_title("Ekstrem absolut di interval tertutup hanya bisa bersembunyi di titik kritis atau ujung")
    ax.grid(alpha=0.25)
    fig.savefig(out/"aplikasi-ekstrem-interval.png", dpi=200); plt.close(fig)
    xs = np.linspace(0, 3, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs**3 - 3*xs**2, color="#1264a3", lw=2.4)
    for xx in [0, 2, 3]:
        ax.plot([xx],[xx**3 - 3*xx**2],"o", color="#b91c1c", ms=7)
    ax.annotate("maks 0 (di dua tempat)", (2.2, 0.4), fontsize=9, color="#b91c1c")
    ax.annotate("min -4 di titik kritis x = 2", (1.1, -3.6), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$x^3 - 3x^2$"); ax.set_ylim(-5, 1.6)
    ax.set_title("Contoh 3: kandidat ekstrem di [0, 3] — titik kritis 0 dan 2, plus ujung 3")
    ax.grid(alpha=0.25)
    fig.savefig(out/"aplikasi-ekstrem-kandidat.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
