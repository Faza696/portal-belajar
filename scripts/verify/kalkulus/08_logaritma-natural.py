"""Verifikasi Kalkulus 8.2: logaritma natural (Batch 7)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x, t = sp.symbols("x t", real=True)

def build_results():
    # ex1: d/dx ln(x^2+1) at x=1 -> 2x/(x^2+1) = 1
    assert sp.diff(sp.log(x**2 + 1), x).subs(x, 1) == 1
    # ex2: ln 8 = 3 ln 2
    assert abs(float(3*sp.log(2)) - 2.0794) < 5e-5
    # ex3: int_0^1 2x/(x^2+1) dx = ln 2
    v = sp.integrate(2*t/(t**2 + 1), (t, 0, 1))
    assert sp.simplify(v - sp.log(2)) == 0 and abs(float(v) - 0.6931) < 5e-5
    # sifat: ln(xy) = ln x + ln y pada contoh numerik
    assert sp.simplify(sp.log(6) - (sp.log(2) + sp.log(3))) == 0
    # soal: int_1^e dx/x = 1
    assert sp.integrate(1/t, (t, 1, sp.E)) == 1
    # soal: int_2^4 dx/x = ln 2
    assert sp.simplify(sp.integrate(1/t, (t, 2, 4)) - sp.log(2)) == 0
    return {
        "ex-kal-08-02-001": "1",
        "ex-kal-08-02-002": "2.0794",
        "ex-kal-08-02-003": "0.6931",
        "kal-08-02-003": "1",
        "kal-08-02-005": "0.6931",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(0.05, 6, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.log(xs), color="#1264a3", lw=2.4, label="$y = \\ln x$")
    xx = np.linspace(1, np.e, 100)
    ax.fill_between(xx, 0, 1/xx, color="#1264a3", alpha=0.3)
    ax.annotate("luas di bawah 1/t dari 1 ke e = ln e = 1", (1.15, 0.62), fontsize=9.5)
    ax.axhline(0, color="#37465b", lw=1.1); ax.axvline(0, color="#37465b", lw=1)
    ax.plot([1, np.e], [0, 0], "o", color="#b91c1c", ms=5)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_ylim(-1.6, 2); ax.legend(fontsize=9)
    ax.set_title("ln x sebagai luas akumulasi di bawah 1/t: ln 1 = 0, ln e = 1, tumbuh tanpa batas tetapi lambat")
    ax.grid(alpha=0.25)
    fig.savefig(out/"ln-grafik-akumulasi.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
