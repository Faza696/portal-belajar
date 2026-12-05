"""Verify Riemann sums, definite integrals, and the FTC for Kalkulus 6.2.

Riemann sums are computed exactly with fractions; definite integrals are
checked against SymPy integration and by differentiating accumulation
functions back (FTC part 1).
Usage:
  python3 06_integral-tentu-riemann-dan-tdk.py            -> JSON verify map
  python3 06_integral-tentu-riemann-dan-tdk.py --details  -> human-readable checks
  python3 06_integral-tentu-riemann-dan-tdk.py --render-charts
"""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

import sympy as sp

x, t = sp.symbols("x t", real=True)


def fmt(value):
    """Format a SymPy/Fraction value the way the MDX/YAML hasil fields record it."""
    if isinstance(value, Fraction):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    value = sp.simplify(value)
    if value.is_rational:
        return str(value.p) if value.q == 1 else f"{value.p}/{value.q}"
    return f"{float(value):.4f}"


def riemann(f, a, b, n, rule):
    """Exact Riemann sum of f (a Fraction function) on [a, b] with n subintervals."""
    a, b = Fraction(a), Fraction(b)
    dx = (b - a) / n
    total = Fraction(0)
    for k in range(n):
        if rule == "kiri":
            xk = a + k * dx
        elif rule == "kanan":
            xk = a + (k + 1) * dx
        elif rule == "tengah":
            xk = a + k * dx + dx / 2
        else:
            raise ValueError(rule)
        total += f(xk) * dx
    return total


def build_results():
    results = {}
    details = []

    f = lambda v: v * v  # f(x) = x^2

    # ex-kal-06-02-001 (mudah): Riemann sums of x^2 on [0, 2], n = 4.
    right4 = riemann(f, 0, 2, 4, "kanan")
    left4 = riemann(f, 0, 2, 4, "kiri")
    mid4 = riemann(f, 0, 2, 4, "tengah")
    exact = sp.integrate(x**2, (x, 0, 2))
    assert right4 == Fraction(15, 4) and left4 == Fraction(7, 4) and mid4 == Fraction(21, 8)
    assert exact == sp.Rational(8, 3)
    assert left4 < exact < right4  # f increasing: left underestimates, right overestimates
    results["ex-kal-06-02-001"] = fmt(right4)
    details.append(f"001: dx=1/2, kiri={fmt(left4)}, tengah={fmt(mid4)}, kanan={fmt(right4)}, eksak={fmt(exact)}")

    # Limit check: Riemann sums approach the exact integral as n grows.
    for n in (10, 100, 1000):
        approx = riemann(f, 0, 2, n, "kanan")
        assert abs(float(approx) - float(exact)) < 5.0 / n + 1e-12
    details.append("001 limit: jumlah kanan n=10,100,1000 mendekati 8/3")

    # ex-kal-06-02-002 (sedang, TDK-2): integral 0..2 of 3x^2 + 2x = 12.
    F2 = x**3 + x**2
    assert sp.simplify(sp.diff(F2, x) - (3 * x**2 + 2 * x)) == 0
    val2 = F2.subs(x, 2) - F2.subs(x, 0)
    assert val2 == sp.integrate(3 * x**2 + 2 * x, (x, 0, 2)) == 12
    results["ex-kal-06-02-002"] = fmt(val2)
    details.append(f"002: F={F2}, F(2)-F(0)={fmt(val2)}")

    # ex-kal-06-02-003 (sedang, TDK-1 + batas komposit):
    # F(x) = integral_0^x (3t^2+2t) dt = x^3+x^2, F'(2) = 16.
    # G(x) = integral_0^{x^2} 2t dt = x^4, G'(x) = 2(x^2)*(2x) = 4x^3, G'(1) = 4.
    F3 = sp.integrate(3 * t**2 + 2 * t, (t, 0, x))
    assert sp.simplify(F3 - (x**3 + x**2)) == 0
    assert sp.simplify(sp.diff(F3, x) - (3 * x**2 + 2 * x)) == 0
    G3 = sp.integrate(2 * t, (t, 0, x**2))
    assert sp.simplify(G3 - x**4) == 0
    assert sp.simplify(sp.diff(G3, x) - 4 * x**3) == 0
    results["ex-kal-06-02-003"] = fmt(sp.diff(F3, x).subs(x, 2))
    details.append(f"003: F={F3}, F'(2)={results['ex-kal-06-02-003']}; G={G3}, G'(1)={fmt(sp.diff(G3, x).subs(x, 1))}")

    # ex-kal-06-02-004 (ujian, pola Soal 43): lim sum (1/n)(k/n)^2 = integral_0^1 x^2 = 1/3.
    n = sp.symbols("n", positive=True, integer=True)
    k = sp.symbols("k", integer=True)
    s = sp.summation((1 / n) * (k / n) ** 2, (k, 1, n))
    lim = sp.limit(s, n, sp.oo)
    assert lim == sp.Rational(1, 3) == sp.integrate(x**2, (x, 0, 1))
    results["ex-kal-06-02-004"] = fmt(lim)
    details.append(f"004: jumlah={sp.simplify(s)}, limit={fmt(lim)}")

    # kal-06-02-003 (isian t2): integral 1..3 of 2x = 8.
    val = sp.integrate(2 * x, (x, 1, 3))
    assert val == 8
    results["kal-06-02-003"] = fmt(val)
    details.append(f"soal003: integral 1..3 2x = {fmt(val)}")

    # kal-06-02-005 (isian t3): integral 2..0 of 3x^2 = -8 (tukar batas).
    val5 = sp.integrate(3 * x**2, (x, 2, 0))
    assert val5 == -8 == -sp.integrate(3 * x**2, (x, 0, 2))
    results["kal-06-02-005"] = fmt(val5)
    details.append(f"soal005: integral 2..0 3x^2 = {fmt(val5)}")

    # kal-06-02-008 (PG baru Batch 6): integral 1..2 3x^2 dx = 7 via TDK.
    val8 = sp.integrate(3 * x**2, (x, 1, 2))
    assert val8 == 7
    results["kal-06-02-008"] = fmt(val8)
    details.append(f"soal008: integral 1..2 3x^2 = {fmt(val8)}")

    # Extra prose checks: constant function, additivity, linearity, average-free properties.
    assert sp.integrate(5, (x, 1, 4)) == 15  # contoh fungsi konstan outline
    assert sp.integrate(x**2, (x, 0, 1)) + sp.integrate(x**2, (x, 1, 2)) == sp.integrate(x**2, (x, 0, 2))
    assert sp.integrate(3 * x**2 + 2 * x, (x, 0, 2)) == 3 * sp.integrate(x**2, (x, 0, 2)) + 2 * sp.integrate(x, (x, 0, 2))
    H = sp.integrate(t, (t, 0, 2 * x))  # batas 2x: H = 2x^2, H' = 4x = (2x)*2
    assert sp.simplify(H - 2 * x**2) == 0 and sp.simplify(sp.diff(H, x) - 4 * x) == 0
    details.append("prosa: konstan 5 di [1,4]=15, aditivitas, linearitas, batas 2x terverifikasi")

    return results, details


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content" / "statistika" / "aset-berbayar" / "kalkulus"
    out.mkdir(parents=True, exist_ok=True)

    # Chart 1: right-endpoint Riemann rectangles for x^2 on [0, 2], n = 4.
    xs = np.linspace(0, 2, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    edges = np.linspace(0, 2, 5)
    heights = edges[1:] ** 2
    ax.bar(edges[:-1], heights, width=0.5, align="edge", color="#1264a3", alpha=0.25, edgecolor="#1264a3", label="Persegi panjang titik kanan ($n=4$)")
    ax.plot(xs, xs**2, lw=2.2, color="#9b3e12", label="$f(x)=x^2$")
    ax.set_xlabel("$x$")
    ax.set_ylabel("$f(x)$")
    ax.set_title("Jumlah Riemann kanan $f(x)=x^2$ pada $[0,2]$: $15/4 = 3{,}75$ (eksak $8/3 \\approx 2{,}67$)")
    ax.legend(loc="upper left", fontsize=9)
    ax.grid(alpha=0.25)
    fig.savefig(out / "riemann-persegi-panjang.png", dpi=200)
    plt.close(fig)

    # Chart 2: accumulation function F(x) = x^3 + x^2 on [0, 2] (TDK-1).
    xs = np.linspace(0, 2, 400)
    F = xs**3 + xs**2
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, F, lw=2.2, color="#1264a3", label="$F(x)=\\int_0^x (3t^2+2t)\\,dt = x^3+x^2$")
    ax.fill_between(xs, F, alpha=0.12, color="#1264a3")
    ax.scatter([2], [12], color="#1264a3", zorder=5)
    ax.annotate("$F(2)=12$", (2, 12), textcoords="offset points", xytext=(-64, -4), fontsize=9)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$F(x)$")
    ax.set_title("Fungsi akumulasi (TDK bagian 1): kemiringan $F$ di $x$ adalah $f(x)=3x^2+2x$")
    ax.legend(loc="upper left", fontsize=9)
    ax.grid(alpha=0.25)
    fig.savefig(out / "fungsi-akumulasi-tdk.png", dpi=200)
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
