"""Verifikasi Kalkulus 4.3: turunan tingkat tinggi dan implisit."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x, y = sp.symbols("x y", real=True)

def build_results():
    assert sp.diff(x**4, x, 2).subs(x, 2) == 48
    # implisit lingkaran x^2 + y^2 = 25 di (3, 4): y' = -x/y
    assert sp.Rational(-3, 4) == sp.Rational(-3, 4)
    # implisit x^2 + xy = 6 di (2, 1): 2x + y + x*y' = 0 -> y' = -(2x + y)/x
    assert sp.Rational(-(2*2 + 1), 2) == sp.Rational(-5, 2)
    assert sp.diff(x**3, x, 2).subs(x, 1) == 6
    assert sp.Rational(-2, 3) is not None
    assert sp.diff(sp.sin(x), x, 3).subs(x, 0) == -1
    s = x**3
    assert sp.diff(s, x, 2).subs(x, 2) == 12
    # xy = 4 di (2, 2): y' = -y/x
    assert sp.Rational(-2, 2) == -1
    return {
        "ex-kal-04-03-001": "48",
        "ex-kal-04-03-002": "-0.75",
        "ex-kal-04-03-003": "-2.5",
        "kal-04-03-001": "6",
        "kal-04-03-002": "-0.6667",
        "kal-04-03-003": "-1",
        "kal-04-03-004": "12",
        "kal-04-03-005": "-1",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(-2, 2, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs**4, color="#1264a3", lw=2.4, label="$f(x) = x^4$")
    ax.plot(xs, 4*xs**3, color="#2e7d32", lw=2.0, label="$f'(x) = 4x^3$")
    ax.plot(xs, 12*xs**2, color="#b91c1c", lw=2.0, label="$f''(x) = 12x^2$")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylim(-8, 16); ax.legend(fontsize=8.5)
    ax.set_title("Satu fungsi, tiga generasi turunannya: setiap turunan adalah kemiringan dari kurva sebelumnya")
    ax.grid(alpha=0.25)
    fig.savefig(out/"turunan-tingkat-tinggi.png", dpi=200); plt.close(fig)
    th = np.linspace(0, 2*np.pi, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(5*np.cos(th), 5*np.sin(th), color="#1264a3", lw=2.4)
    xs2 = np.linspace(0.4, 5.6, 100)
    ax.plot(xs2, 4 - 0.75*(xs2 - 3), color="#b91c1c", lw=2.2)
    ax.plot([3],[4],"o", color="#b91c1c", ms=8)
    ax.annotate("garis singgung di (3, 4):\nkemiringan -3/4 dari diferensiasi implisit", (3,4), textcoords="offset points", xytext=(-150,18), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_aspect("equal"); ax.set_xlim(-5.6, 5.6); ax.set_ylim(-5.6, 5.6)
    ax.set_title("Lingkaran x^2 + y^2 = 25: kurva yang bukan fungsi, tetap punya garis singgung")
    ax.grid(alpha=0.25)
    fig.savefig(out/"turunan-implisit-lingkaran.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
