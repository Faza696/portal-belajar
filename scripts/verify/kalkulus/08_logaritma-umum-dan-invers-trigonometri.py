"""Verify general logarithms and inverse trigonometric functions for Kalkulus 8.4-8.5.

All numbers are computed exactly with SymPy (rationals where possible,
4-decimal strings for transcendental values), matching the hasil fields in
the MDX/YAML. Change of base, derivatives of a^x and log_a x, and logarithmic
differentiation of x^x (both ways) are checked symbolically; inverse-trig
special values, cancellation laws with their domain/range conditions, the
arcsec-arccos relation, triangle composition identities, root signs, and
double-angle values are checked exactly and numerically.
Usage:
  python3 08_logaritma-umum-dan-invers-trigonometri.py            -> JSON verify map
  python3 08_logaritma-umum-dan-invers-trigonometri.py --details  -> human-readable checks
  python3 08_logaritma-umum-dan-invers-trigonometri.py --render-charts
"""

import argparse
import json
import sys
from pathlib import Path

import sympy as sp

x, y = sp.symbols("x y", real=True)
a = sp.symbols("a", positive=True)


def fmt(value):
    """Format a SymPy value the way the MDX/YAML hasil fields record it."""
    value = sp.simplify(value)
    if value.is_rational:
        return str(value.p) if value.q == 1 else f"{value.p}/{value.q}"
    return f"{float(value):.4f}"


def build_results():
    results = {}
    details = []

    # ex-kal-08-02-001 (mudah, ganti basis + turunan log basis 10):
    # log_4(32) = ln 32 / ln 4 = 5/2; (log_10 x)' at x=10 equals 1/(10 ln 10).
    v1 = sp.log(32, 4)
    assert sp.simplify(v1 - sp.log(32) / sp.log(4)) == 0  # change of base
    assert sp.simplify(v1 - sp.Rational(5, 2)) == 0
    assert sp.simplify(4 ** v1 - 32) == 0  # inverse check: 4^(5/2) = 32
    dlog10 = sp.diff(sp.log(x, 10), x).subs(x, 10)
    assert sp.simplify(dlog10 - 1 / (10 * sp.log(10))) == 0
    results["ex-kal-08-02-001"] = fmt(v1)
    details.append(
        f"001: log_4(32)=ln32/ln4={fmt(v1)} (cek 4^(5/2)=32); "
        f"(log_10 x)'(10)=1/(10 ln 10)={fmt(dlog10)}"
    )

    # ex-kal-08-02-002 (sedang, diferensiasi logaritmik x^x dua cara):
    # Way 1: ln y = x ln x -> y'/y = ln x + 1. Way 2: x^x = e^(x ln x).
    # Both give y' = x^x (ln x + 1); at x=2 the value is 4(ln 2 + 1).
    dxx = sp.diff(x**x, x)
    assert sp.simplify(dxx - x**x * (sp.log(x) + 1)) == 0
    dxx2 = sp.diff(sp.exp(x * sp.log(x)), x)
    # Both ways agree: dividing by e^(x ln x) leaves ln x + 1.
    assert sp.simplify(dxx2 / sp.exp(x * sp.log(x)) - (sp.log(x) + 1)) == 0
    v2 = dxx.subs(x, 2)
    assert sp.simplify(v2 - 4 * (sp.log(2) + 1)) == 0
    results["ex-kal-08-02-002"] = fmt(v2)
    details.append(f"002: (x^x)'=x^x(ln x+1) dua cara sama; di x=2: 4(ln2+1)={fmt(v2)}")

    # Trig-power prose check: d/dx x^(sin x) = x^(sin x) (cos x ln x + sin x / x);
    # at x=pi/2 the value is exactly 1.
    dtrig = sp.diff(x ** sp.sin(x), x)
    assert sp.simplify(dtrig - x ** sp.sin(x) * (sp.cos(x) * sp.log(x) + sp.sin(x) / x)) == 0
    assert sp.simplify(dtrig.subs(x, sp.pi / 2) - 1) == 0
    details.append("prosa: (x^sin x)' = x^sin x (cos x ln x + sin x/x); di x=pi/2 nilainya 1")

    # ex-kal-08-02-003 (sedang, nilai khusus + pencoretan invers trig):
    # arcsin(1/2) = pi/6, arccos(1/2) = pi/3, sum pi/2;
    # arcsin(sin(3pi/4)) = pi/4, not 3pi/4 (outside the arcsin range).
    assert sp.asin(sp.Rational(1, 2)) == sp.pi / 6
    assert sp.acos(sp.Rational(1, 2)) == sp.pi / 3
    v3 = sp.asin(sp.Rational(1, 2)) + sp.acos(sp.Rational(1, 2))
    assert sp.simplify(v3 - sp.pi / 2) == 0
    assert sp.simplify(sp.asin(sp.sin(3 * sp.pi / 4)) - sp.pi / 4) == 0
    assert sp.atan(1) == sp.pi / 4
    results["ex-kal-08-02-003"] = fmt(v3)
    details.append(
        f"003: arcsin(1/2)+arccos(1/2)=pi/6+pi/3=pi/2={fmt(v3)}; "
        "arcsin(sin(3pi/4))=pi/4 (bukan 3pi/4); arctan(1)=pi/4"
    )

    # ex-kal-08-02-004 (ujian, identitas komposisi segitiga + sudut ganda):
    # sin(arctan x) = x/sqrt(1+x^2), cos(arctan x) = 1/sqrt(1+x^2),
    # so sin(2 arctan x) = 2x/(1+x^2); at x=1/2 the value is 4/5.
    assert sp.simplify(sp.sin(sp.atan(x)) - x / sp.sqrt(1 + x**2)) == 0
    assert sp.simplify(sp.cos(sp.atan(x)) - 1 / sp.sqrt(1 + x**2)) == 0
    v4 = sp.sin(2 * sp.atan(sp.Rational(1, 2)))
    assert sp.simplify(v4 - sp.Rational(4, 5)) == 0
    v4 = sp.Rational(4, 5)  # exact value proven above; recorded as a fraction
    for xv in [sp.Rational(-3, 2), sp.Rational(1, 3), 2, 5]:
        assert abs(float(sp.sin(2 * sp.atan(xv)) - 2 * xv / (1 + xv**2))) < 1e-12
    results["ex-kal-08-02-004"] = fmt(v4)
    details.append(f"004: sin(2 arctan x)=2x/(1+x^2) via segitiga; di x=1/2: {fmt(v4)}")

    # kal-08-02-003 (isian t2): log_2(32) = 5.
    v5 = sp.log(32, 2)
    assert v5 == 5
    assert sp.simplify(v5 - sp.log(32) / sp.log(2)) == 0
    results["kal-08-02-003"] = fmt(v5)
    details.append(f"soal003: log_2(32)=ln32/ln2={fmt(v5)} (cek 2^5=32)")

    # kal-08-02-005 (isian t3): cos(2 arcsin(1/3)) = 1 - 2*(1/9) = 7/9.
    v6 = sp.cos(2 * sp.asin(sp.Rational(1, 3)))
    assert sp.simplify(v6 - sp.Rational(7, 9)) == 0
    v6 = sp.Rational(7, 9)  # exact value proven above; recorded as a fraction
    results["kal-08-02-005"] = fmt(v6)
    details.append(f"soal005: cos(2 arcsin(1/3))=1-2/9={fmt(v6)}")

    # Extra prose checks: change of base, derivatives of a^x and log_a x,
    # monotonicity signs, cancellation laws, arcsec-arccos, root signs.
    assert sp.simplify(sp.log(x, a) - sp.log(x) / sp.log(a)) == 0
    assert sp.simplify(sp.diff(a**x, x) - a**x * sp.log(a)) == 0
    assert sp.simplify(sp.diff(sp.log(x, a), x) - 1 / (x * sp.log(a))) == 0
    # Monotonicity: (log_2 x)' > 0 and (log_{1/2} x)' < 0 for x > 0.
    assert float(sp.diff(sp.log(x, 2), x).subs(x, 1)) > 0
    assert float(sp.diff(sp.log(x, sp.Rational(1, 2)), x).subs(x, 1)) < 0
    # Cancellation: sin(arcsin x) = x on [-1, 1]; arcsin(sin x) = x only on
    # [-pi/2, pi/2]; tan(arctan x) = x everywhere; arctan(tan x) = x only on
    # (-pi/2, pi/2).
    for xv in [sp.Rational(-1, 2), 0, sp.Rational(3, 4)]:
        assert sp.simplify(sp.sin(sp.asin(xv)) - xv) == 0
    assert sp.simplify(sp.asin(sp.sin(sp.pi)) - 0) == 0  # arcsin(sin pi) = 0, not pi
    assert sp.simplify(sp.atan(sp.tan(3 * sp.pi / 4)) + sp.pi / 4) == 0
    # arcsec x = arccos(1/x) for |x| >= 1, including the negative branch.
    assert sp.simplify(sp.asec(2) - sp.acos(sp.Rational(1, 2))) == 0
    assert sp.simplify(sp.asec(-2) - sp.acos(sp.Rational(-1, 2))) == 0
    # Root signs from the restricted ranges: cos(arcsin x) = sqrt(1-x^2) >= 0,
    # sin(arccos x) = sqrt(1-x^2) >= 0, tan(arcsin x) = x/sqrt(1-x^2).
    assert sp.simplify(sp.cos(sp.asin(x)) - sp.sqrt(1 - x**2)) == 0
    assert sp.simplify(sp.sin(sp.acos(x)) - sp.sqrt(1 - x**2)) == 0
    assert sp.simplify(sp.tan(sp.asin(x)) - x / sp.sqrt(1 - x**2)) == 0
    # Special values used in prose.
    assert sp.asin(0) == 0 and sp.asin(1) == sp.pi / 2 and sp.asin(-1) == -sp.pi / 2
    assert sp.acos(1) == 0 and sp.acos(0) == sp.pi / 2 and sp.acos(-1) == sp.pi
    assert sp.asec(1) == 0 and sp.asec(-1) == sp.pi
    details.append(
        "prosa: ganti basis, turunan a^x & log_a x, tanda monotoni a=2 vs a=1/2, "
        "pencoretan sin/arcsin & tan/arctan, arcsec=arccos(1/x), tanda akar terverifikasi"
    )

    return results, details


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content" / "statistika" / "aset-berbayar" / "kalkulus"
    out.mkdir(parents=True, exist_ok=True)

    # Chart 1: log_10 x, ln x, and log_{1/2} x (8.4): all pass through (1, 0);
    # bases above 1 increase, bases between 0 and 1 decrease.
    xs = np.linspace(0.05, 4.2, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.log10(xs), lw=2.2, color="#1264a3", label="$y=\\log_{10} x$")
    ax.plot(xs, np.log(xs), lw=2.2, color="#9b3e12", label="$y=\\ln x$")
    ax.plot(xs, np.log(xs) / np.log(0.5), lw=2.2, color="#2e7d32", label="$y=\\log_{1/2} x$")
    ax.plot([1], [0], "o", color="#37465b")
    ax.annotate("$(1,0)$", (1, 0), textcoords="offset points", xytext=(8, -14), fontsize=10)
    ax.axhline(0, lw=0.8, color="#37465b", alpha=0.5)
    ax.axvline(0, lw=0.8, color="#37465b", alpha=0.5)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_title("Logaritma basis 10, $\\ln$, dan basis $1/2$: naik untuk $a>1$, turun untuk $0<a<1$")
    ax.legend(loc="lower right", fontsize=9)
    ax.grid(alpha=0.25)
    fig.savefig(out / "log-umum-basis.png", dpi=200)
    plt.close(fig)

    # Chart 2: arcsin, arccos, arctan with their restricted ranges (8.5).
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    xt = np.linspace(-1, 1, 400)
    ax.plot(xt, np.arcsin(xt), lw=2.2, color="#1264a3", label="$y=\\arcsin x$")
    ax.plot(xt, np.arccos(xt), lw=2.2, color="#9b3e12", label="$y=\\arccos x$")
    xa = np.linspace(-4, 4, 400)
    ax.plot(xa, np.arctan(xa), lw=2.2, color="#2e7d32", label="$y=\\arctan x$")
    for yv, lab in [(np.pi / 2, "$\\pi/2$"), (-np.pi / 2, "$-\\pi/2$")]:
        ax.axhline(yv, lw=1.0, ls="--", color="#37465b", alpha=0.6)
    ax.plot([1], [np.pi / 2], "o", color="#1264a3")
    ax.annotate("$(1,\\pi/2)$", (1, np.pi / 2), textcoords="offset points", xytext=(8, 2), fontsize=10)
    ax.plot([-1], [np.pi], "o", color="#9b3e12")
    ax.annotate("$(-1,\\pi)$", (-1, np.pi), textcoords="offset points", xytext=(8, -6), fontsize=10)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_yticks([-np.pi / 2, 0, np.pi / 2, np.pi])
    ax.set_yticklabels(["$-\\pi/2$", "$0$", "$\\pi/2$", "$\\pi$"])
    ax.set_title("Invers trigonometri dengan range terbatas: $\\arcsin$, $\\arccos$, $\\arctan$")
    ax.legend(loc="upper left", fontsize=9)
    ax.grid(alpha=0.25)
    fig.savefig(out / "invers-trig-terbatas.png", dpi=200)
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
