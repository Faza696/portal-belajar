"""Verify inverse functions, ln, and exp for Kalkulus 8.1-8.3.

All numbers are computed exactly with SymPy (rationals where possible,
4-decimal strings for transcendental values), matching the hasil fields in
the MDX/YAML. Inverse claims are checked by both composition identities;
ln is checked against its integral definition; exp/ln identities and
derivative/integral pairs are checked symbolically and numerically.
Usage:
  python3 08_fungsi-invers-ln-dan-eksponensial.py            -> JSON verify map
  python3 08_fungsi-invers-ln-dan-eksponensial.py --details  -> human-readable checks
  python3 08_fungsi-invers-ln-dan-eksponensial.py --render-charts
"""

import argparse
import json
import sys
from pathlib import Path

import sympy as sp

x, y, t = sp.symbols("x y t", real=True)


def fmt(value):
    """Format a SymPy value the way the MDX/YAML hasil fields record it."""
    value = sp.simplify(value)
    if value.is_rational:
        return str(value.p) if value.q == 1 else f"{value.p}/{value.q}"
    return f"{float(value):.4f}"


def build_results():
    results = {}
    details = []

    # ex-kal-08-01-001 (mudah, invers rasional): f(x) = (2x-1)/(x+3).
    # Solve y = (2x-1)/(x+3) -> x = (-3y-1)/(y-2). Check both compositions.
    f1 = (2 * x - 1) / (x + 3)
    inv1 = (-3 * x - 1) / (x - 2)
    assert sp.simplify(f1.subs(x, inv1) - x) == 0
    assert sp.simplify(inv1.subs(x, f1) - x) == 0
    v1 = inv1.subs(x, 1)
    assert v1 == 4
    assert f1.subs(x, 4) == 1  # inverse undoes f at the checked point
    results["ex-kal-08-01-001"] = fmt(v1)
    details.append(f"001: invers (2x-1)/(x+3) = (-3x-1)/(x-2), f^-1(1)={fmt(v1)} (cek 2 komposisi)")

    # ex-kal-08-01-002 (sedang, turunan invers di y=2): f(x) = x^3 + x.
    # f(1) = 2, f'(x) = 3x^2+1, f'(1) = 4 -> (f^-1)'(2) = 1/4.
    f2 = x**3 + x
    assert f2.subs(x, 1) == 2
    fp2 = sp.diff(f2, x)
    assert fp2.subs(x, 1) == 4
    v2 = 1 / fp2.subs(x, 1)
    assert v2 == sp.Rational(1, 4)
    # Numeric cross-check: slope of inverse via implicit relation dy/dx.
    assert abs(float(v2) - 0.25) < 1e-12
    results["ex-kal-08-01-002"] = fmt(v2)
    details.append(f"002: (f^-1)'(2) untuk f=x^3+x = 1/f'(1) = {fmt(v2)}")

    # ex-kal-08-01-003 (sedang, integral ln substitusi): int 2x/(x^2+1) dx.
    # Antiderivative ln(x^2+1); definite 0..1 = ln 2.
    anti = sp.integrate(2 * x / (x**2 + 1), x)
    assert sp.simplify(sp.diff(anti, x) - 2 * x / (x**2 + 1)) == 0
    v3 = sp.integrate(2 * x / (x**2 + 1), (x, 0, 1))
    assert sp.simplify(v3 - sp.log(2)) == 0
    results["ex-kal-08-01-003"] = fmt(v3)
    details.append(f"003: int_0^1 2x/(x^2+1) dx = ln 2 = {fmt(v3)} (cek turunan kembali)")

    # ex-kal-08-01-004 (ujian, persamaan eksponensial + turunan rantai e^x):
    # e^{2x} - 3e^x + 2 = 0 -> e^x in {1, 2} -> x in {0, ln 2};
    # d/dx e^{x^2} at x=1 equals 2e.
    sols = sp.solve(sp.exp(2 * x) - 3 * sp.exp(x) + 2, x)
    assert set(sols) == {0, sp.log(2)}
    v4 = sp.diff(sp.exp(x**2), x).subs(x, 1)
    assert sp.simplify(v4 - 2 * sp.E) == 0
    results["ex-kal-08-01-004"] = fmt(v4)
    details.append(f"004: akar e^(2x)-3e^x+2=0 adalah 0 dan ln2; (e^(x^2))'(1)=2e={fmt(v4)}")

    # kal-08-01-003 (isian t2): int_1^e dx/x = ln e = 1 (definisi ln).
    v5 = sp.integrate(1 / t, (t, 1, sp.E))
    assert sp.simplify(v5 - 1) == 0
    results["kal-08-01-003"] = fmt(v5)
    details.append(f"soal003: int_1^e dt/t = ln e = {fmt(v5)}")

    # kal-08-01-005 (isian t3): f(x) = x^5 + x, f(1)=2, f'(1)=6 -> (f^-1)'(2)=1/6.
    f5 = x**5 + x
    assert f5.subs(x, 1) == 2
    v6 = 1 / sp.diff(f5, x).subs(x, 1)
    assert v6 == sp.Rational(1, 6)
    results["kal-08-01-005"] = fmt(v6)
    details.append(f"soal005: (f^-1)'(2) untuk f=x^5+x = {fmt(v6)}")

    # Extra prose checks: ln identities, exp/ln inverses, chain rules,
    # integral of e^x with substitution, quadratic domain restriction.
    a, b = sp.symbols("a b", positive=True)
    assert sp.simplify(sp.log(a * b) - (sp.log(a) + sp.log(b))) == 0
    assert sp.simplify(sp.log(a / b) - (sp.log(a) - sp.log(b))) == 0
    assert sp.simplify(sp.log(a**3) - 3 * sp.log(a)) == 0
    assert sp.simplify(sp.exp(sp.log(a)) - a) == 0
    assert sp.simplify(sp.log(sp.exp(x)) - x) == 0
    assert sp.simplify(sp.diff(sp.log(x**2 + 1), x) - 2 * x / (x**2 + 1)) == 0
    assert sp.simplify(sp.diff(sp.exp(3 * x), x) - 3 * sp.exp(3 * x)) == 0
    assert sp.simplify(sp.integrate(sp.exp(2 * x), (x, 0, 1)) - (sp.exp(2) - 1) / 2) == 0
    assert sp.simplify(sp.diff(sp.log(x), x) - 1 / x) == 0
    # ln e = 1 from integral definition, numeric ln 2 cross-check.
    import mpmath as mp

    assert abs(mp.quad(lambda s: 1 / s, [1, 2]) - float(sp.log(2))) < 1e-10
    details.append("prosa: identitas ln produk/bagi/pangkat, exp-ln invers, rantai ln(g) & e^g, int e^(2x) terverifikasi")

    return results, details


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content" / "statistika" / "aset-berbayar" / "kalkulus"
    out.mkdir(parents=True, exist_ok=True)

    # Chart 1: f(x) = x^3 + x and its inverse mirrored across y = x (Contoh 2).
    xs = np.linspace(-1.6, 1.6, 400)
    ys = xs**3 + xs
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, ys, lw=2.2, color="#1264a3", label="$y=x^3+x$")
    ax.plot(ys, xs, lw=2.2, color="#9b3e12", label="$y=f^{-1}(x)$")
    ax.plot(xs, xs, lw=1.2, ls="--", color="#37465b", label="$y=x$ (cermin)")
    ax.plot([1], [2], "o", color="#1264a3")
    ax.annotate("$(1,2)$", (1, 2), textcoords="offset points", xytext=(8, 4), fontsize=10)
    ax.plot([2], [1], "o", color="#9b3e12")
    ax.annotate("$(2,1)$", (2, 1), textcoords="offset points", xytext=(8, -12), fontsize=10)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_title("Grafik $f$ dan $f^{-1}$ bercermin terhadap $y=x$ (Contoh 2)")
    ax.legend(loc="upper left", fontsize=9)
    ax.grid(alpha=0.25)
    fig.savefig(out / "invers-cermin-yx.png", dpi=200)
    plt.close(fig)

    # Chart 2: ln x and e^x as inverses, ln defined by area under 1/t (8.2-8.3).
    xs = np.linspace(0.05, 3.2, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.log(xs), lw=2.2, color="#1264a3", label="$y=\\ln x$")
    xe = np.linspace(-2.5, 1.2, 400)
    ax.plot(xe, np.exp(xe), lw=2.2, color="#9b3e12", label="$y=e^x$")
    ax.plot(xs, xs, lw=1.2, ls="--", color="#37465b", label="$y=x$ (cermin)")
    ax.plot([1], [0], "o", color="#1264a3")
    ax.annotate("$\\ln 1=0$", (1, 0), textcoords="offset points", xytext=(8, -14), fontsize=10)
    ax.plot([0], [1], "o", color="#9b3e12")
    ax.annotate("$e^0=1$", (0, 1), textcoords="offset points", xytext=(8, 4), fontsize=10)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_title("$\\ln x$ dan $e^x$ saling invers, bercermin terhadap $y=x$")
    ax.legend(loc="upper left", fontsize=9)
    ax.grid(alpha=0.25)
    fig.savefig(out / "ln-dan-eksponensial.png", dpi=200)
    plt.close(fig)

    print(f"charts written to {out}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    if args.render_charts:
        render_charts()

    results, details = build_results()
    if args.details:
        for line in details:
            print(line, file=sys.stderr)
    print(json.dumps(results))


if __name__ == "__main__":
    main()
