"""Verify antiderivatives, substitution, and initial conditions for Kalkulus 6.1.

Every claimed antiderivative is checked by differentiating it back with SymPy.
Usage:
  python3 06_integral-tak-tentu-dan-substitusi.py            -> JSON verify map
  python3 06_integral-tak-tentu-dan-substitusi.py --details  -> human-readable checks
  python3 06_integral-tak-tentu-dan-substitusi.py --render-charts
"""

import argparse
import json
import sys
from pathlib import Path

import sympy as sp

x, t = sp.symbols("x t", real=True)


def check_antiderivative(F, f, var=x):
    """Return True when F'(var) simplifies to f."""
    return sp.simplify(sp.diff(F, var) - f) == 0


def fmt(value):
    """Format a SymPy value the way the MDX/YAML hasil fields record it."""
    value = sp.simplify(value)
    if value.is_rational:
        return str(value.p) if value.q == 1 else f"{value.p}/{value.q}"
    return f"{float(value):.4f}"


def build_results():
    results = {}
    details = []

    # ex-kal-06-01-001 (mudah): integral of 3x^2 + 2x, F = x^3 + x^2, F(2) = 12.
    F1 = x**3 + x**2
    assert check_antiderivative(F1, 3 * x**2 + 2 * x)
    results["ex-kal-06-01-001"] = fmt(F1.subs(x, 2))
    details.append(f"001: F={F1}, F'={sp.diff(F1, x)}, F(2)={results['ex-kal-06-01-001']}")

    # ex-kal-06-01-002 (sedang, substitusi): integral of x(x^2+1)^3, F = (x^2+1)^4/8.
    F2 = (x**2 + 1) ** 4 / 8
    assert check_antiderivative(F2, x * (x**2 + 1) ** 3)
    results["ex-kal-06-01-002"] = fmt(F2.subs(x, 1) - F2.subs(x, 0))
    details.append(f"002: F={F2}, F'={sp.factor(sp.diff(F2, x))}, F(1)-F(0)={results['ex-kal-06-01-002']}")

    # ex-kal-06-01-003 (sedang, percepatan): a=6t, v(0)=2, s(0)=1 -> s(2)=13.
    v3 = 3 * t**2 + 2
    s3 = t**3 + 2 * t + 1
    assert sp.simplify(sp.diff(v3, t) - 6 * t) == 0
    assert sp.simplify(sp.diff(s3, t) - v3) == 0
    assert v3.subs(t, 0) == 2 and s3.subs(t, 0) == 1
    results["ex-kal-06-01-003"] = fmt(s3.subs(t, 2))
    details.append(f"003: v={v3}, s={s3}, s(2)={results['ex-kal-06-01-003']}")

    # ex-kal-06-01-004 (ujian): integral of (3x^2+1)*sqrt(x^3+x), F = (2/3)(x^3+x)^(3/2).
    F4 = sp.Rational(2, 3) * (x**3 + x) ** sp.Rational(3, 2)
    assert check_antiderivative(F4, (3 * x**2 + 1) * sp.sqrt(x**3 + x))
    results["ex-kal-06-01-004"] = fmt(F4.subs(x, 1) - F4.subs(x, 0))
    details.append(f"004: F={F4}, F(1)-F(0)={results['ex-kal-06-01-004']}")

    # kal-06-01-003 (isian t2): integral 0..2 of 3x^2 = 8.
    F5 = x**3
    assert check_antiderivative(F5, 3 * x**2)
    results["kal-06-01-003"] = fmt(F5.subs(x, 2) - F5.subs(x, 0))
    details.append(f"soal003: integral 0..2 3x^2 = {results['kal-06-01-003']}")

    # kal-06-01-005 (isian t3): F' = 2x+3, F(0)=5 -> F(2)=15.
    F6 = x**2 + 3 * x + 5
    assert check_antiderivative(F6, 2 * x + 3)
    assert F6.subs(x, 0) == 5
    results["kal-06-01-005"] = fmt(F6.subs(x, 2))
    details.append(f"soal005: F={F6}, F(2)={results['kal-06-01-005']}")

    # kal-06-01-007 (PG baru Batch 6, gaya latihan substitusi WA 25 Nov):
    # integral 0..1 2x*sqrt(x^2+1) dx = (2/3)(2 sqrt(2) - 1).
    val7 = sp.integrate(2 * x * sp.sqrt(x**2 + 1), (x, 0, 1))
    assert sp.simplify(val7 - sp.Rational(2, 3) * (2 * sp.sqrt(2) - 1)) == 0
    results["kal-06-01-007"] = fmt(val7)
    details.append(f"soal007: integral 0..1 2x sqrt(x^2+1) = {results['kal-06-01-007']}")

    # Extra prose checks used in the MDX (rules stated in the lesson).
    assert check_antiderivative(sp.sin(x), sp.cos(x))
    assert check_antiderivative(-sp.cos(x), sp.sin(x))
    assert check_antiderivative(x**6 / 6, x**5)
    assert check_antiderivative(sp.sin(x**2), 2 * x * sp.cos(x**2))
    assert check_antiderivative((x**2 + 1) ** 3 / 6, x * (x**2 + 1) ** 2)
    details.append("prosa: sin/cos, pangkat, 2x cos(x^2), x(x^2+1)^2 terverifikasi")

    return results, details


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content" / "statistika" / "aset-berbayar" / "kalkulus"
    out.mkdir(parents=True, exist_ok=True)

    # Chart 1: family of antiderivatives F = x^3 + x^2 + C (vertical shifts).
    xs = np.linspace(-1.6, 1.6, 400)
    base = xs**3 + xs**2
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    for C, color, label in [(-3, "#9b3e12", "C = -3"), (0, "#1264a3", "C = 0"), (3, "#2e7d32", "C = 3")]:
        ax.plot(xs, base + C, lw=2.2, color=color, label=f"$F(x)=x^3+x^2{'+' if C > 0 else ''}{C if C != 0 else ''}$" if C != 0 else "$F(x)=x^3+x^2$")
    ax.axhline(0, color="#37465b", lw=1)
    ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$F(x)$")
    ax.set_title("Keluarga antiturunan $f(x)=3x^2+2x$: kurva yang sama, digeser vertikal oleh $C$")
    ax.legend(loc="upper left", fontsize=9)
    ax.grid(alpha=0.25)
    fig.savefig(out / "antiturunan-keluarga-kurva.png", dpi=200)
    plt.close(fig)

    # Chart 2: substitution example integrand vs antiderivative on [0, 1.5].
    xs = np.linspace(0, 1.5, 400)
    integrand = xs * (xs**2 + 1) ** 3
    antideriv = (xs**2 + 1) ** 4 / 8
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.675), layout="constrained")
    ax1.plot(xs, integrand, lw=2.2, color="#9b3e12")
    ax1.fill_between(xs, integrand, alpha=0.15, color="#9b3e12")
    ax1.set_xlabel("$x$")
    ax1.set_ylabel("$f(x)$")
    ax1.set_title("Integran $f(x)=x(x^2+1)^3$")
    ax1.grid(alpha=0.25)
    ax2.plot(xs, antideriv, lw=2.2, color="#1264a3")
    ax2.scatter([0, 1], [1 / 8, 2], color="#1264a3", zorder=5)
    ax2.annotate("$F(0)=1/8$", (0, 1 / 8), textcoords="offset points", xytext=(8, 8), fontsize=9)
    ax2.annotate("$F(1)=2$", (1, 2), textcoords="offset points", xytext=(8, -14), fontsize=9)
    ax2.set_xlabel("$x$")
    ax2.set_ylabel("$F(x)$")
    ax2.set_title("Antiturunan $F(x)=(x^2+1)^4/8$ ($u=x^2+1$)")
    ax2.grid(alpha=0.25)
    fig.savefig(out / "substitusi-integran-antiturunan.png", dpi=200)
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
