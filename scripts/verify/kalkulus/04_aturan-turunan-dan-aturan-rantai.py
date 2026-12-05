"""Verifikasi Kalkulus 4.2: aturan dasar, rantai, turunan trigonometri."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    d1 = sp.diff(3*x**4 - 5*x + 2, x)
    assert d1.subs(x, 1) == 7
    d2 = sp.diff((2*x + 1)**5, x)
    assert d2.subs(x, 0) == 10
    d3 = sp.diff(x**2 * sp.sin(x), x)
    assert sp.simplify(d3.subs(x, sp.pi) + sp.pi**2) == 0
    assert sp.N(d3.subs(x, sp.pi), 6) == sp.N(-sp.pi**2, 6)
    assert sp.diff(x**5, x).subs(x, 1) == 5
    assert sp.diff(x * sp.sin(x), x).subs(x, 0) == 0
    assert sp.diff((3*x - 1)**4, x).subs(x, 1) == 96
    assert sp.diff((x + 1)/(x - 1), x).subs(x, 2) == -2
    assert sp.diff(x**7, x).subs(x, 1) == 7
    return {
        "ex-kal-04-02-001": "7",
        "ex-kal-04-02-002": "10",
        "ex-kal-04-02-003": "-9.8696",
        "kal-04-02-001": "5",
        "kal-04-02-002": "0",
        "kal-04-02-003": "96",
        "kal-04-02-004": "-2",
        "kal-04-02-006": "7",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(-2.2, 2.2, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs**3 - 3*xs, color="#1264a3", lw=2.4, label="$f(x) = x^3 - 3x$")
    ax.plot(xs, 3*xs**2 - 3, color="#b91c1c", lw=2.2, label="$f'(x) = 3x^2 - 3$")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylim(-6, 6); ax.legend(fontsize=8.5)
    ax.set_title("Fungsi dan turunannya: f mendatar persis di tempat f' memotong nol (x = -1 dan x = 1)")
    ax.grid(alpha=0.25)
    fig.savefig(out/"turunan-fungsi-dan-turunan.png", dpi=200); plt.close(fig)
    xs = np.linspace(-1.5, 1.5, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, (2*xs + 1)**5, color="#1264a3", lw=2.4)
    ax.plot([0],[1],"o", color="#b91c1c", ms=8)
    ax.annotate("di x = 0: nilai 1, kemiringan 10\n(aturan rantai: 5(2x+1)^4 . 2)", (0,1), textcoords="offset points", xytext=(10,18), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$(2x + 1)^5$"); ax.set_ylim(-4, 26)
    ax.set_title("Fungsi majemuk Contoh 2: pangkat luar yang dikendarai fungsi linear di dalamnya")
    ax.grid(alpha=0.25)
    fig.savefig(out/"turunan-aturan-rantai.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
