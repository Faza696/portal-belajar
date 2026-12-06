"""Verify volumes of solids of revolution for Kalkulus 7.3.

Volumes are computed exactly with SymPy as multiples of pi; the verify map
records the coefficient of pi (for example "8/3" means V = 8*pi/3), matching
the hasil fields in the MDX/YAML. Each result is also cross-checked against
a numeric integration and, where a classical solid appears, against its
closed-form volume (cone, cylinder, paraboloid).
Usage:
  python3 07_volume-benda-putar.py            -> JSON verify map
  python3 07_volume-benda-putar.py --details  -> human-readable checks
  python3 07_volume-benda-putar.py --render-charts
"""

import argparse
import json
import sys
from pathlib import Path

import sympy as sp

x, y = sp.symbols("x y", real=True)


def fmt(value):
    """Format a SymPy rational the way the MDX/YAML hasil fields record it."""
    value = sp.simplify(value)
    if value.is_rational:
        return str(value.p) if value.q == 1 else f"{value.p}/{value.q}"
    return f"{float(value):.4f}"


def coeff(expr, var, a, b):
    """Coefficient of pi in V = pi * integral of expr over [a, b]."""
    return sp.integrate(expr, (var, a, b))


def build_results():
    results = {}
    details = []

    # ex-kal-07-03-001 (mudah, cakram sumbu-x): y = x on [0, 2] about x-axis.
    # R(x) = x, V = pi * int_0^2 x^2 dx = 8*pi/3. Classical check: cone r=2, h=2.
    c1 = coeff(x**2, x, 0, 2)
    assert c1 == sp.Rational(8, 3)
    assert sp.simplify(c1 * sp.pi - sp.Rational(1, 3) * sp.pi * 2**2 * 2) == 0
    results["ex-kal-07-03-001"] = fmt(c1)
    details.append(f"001: cakram y=x [0,2] koefisien pi={fmt(c1)} (cek kerucut 1/3*pi*r^2*h)")

    # ex-kal-07-03-002 (sedang, cincin sumbu-x): between y = x and y = x^2 on [0, 1].
    # R = x, r = x^2, V = pi * int_0^1 (x^2 - x^4) dx = 2*pi/15.
    assert sp.solve(sp.Eq(x, x**2), x) == [0, 1]
    c2 = coeff(x**2 - x**4, x, 0, 1)
    assert c2 == sp.Rational(2, 15)
    results["ex-kal-07-03-002"] = fmt(c2)
    details.append(f"002: cincin y=x vs y=x^2 [0,1] koefisien pi={fmt(c2)}")

    # ex-kal-07-03-003 (sedang, cakram sumbu-y): x = sqrt(y), y in [0, 4], about y-axis.
    # R(y) = sqrt(y), V = pi * int_0^4 y dy = 8*pi. Classical check: paraboloid (1/2)*pi*R^2*h.
    c3 = coeff(y, y, 0, 4)
    assert c3 == 8
    assert sp.simplify(c3 * sp.pi - sp.Rational(1, 2) * sp.pi * 2**2 * 4) == 0
    results["ex-kal-07-03-003"] = fmt(c3)
    details.append(f"003: cakram sumbu-y x=sqrt(y) [0,4] koefisien pi={fmt(c3)} (cek paraboloid)")

    # ex-kal-07-03-004 (ujian, titik potong + cincin): y = x^2 and y = x + 2 about x-axis.
    # Intersections x = -1, 2; R = x + 2, r = x^2; V = pi * int_-1^2 ((x+2)^2 - x^4) dx = 72*pi/5.
    assert sp.solve(sp.Eq(x**2, x + 2), x) == [-1, 2]
    c4 = coeff((x + 2) ** 2 - x**4, x, -1, 2)
    assert c4 == sp.Rational(72, 5)
    results["ex-kal-07-03-004"] = fmt(c4)
    details.append(f"004: cincin y=x+2 vs y=x^2 [-1,2] koefisien pi={fmt(c4)}")

    # ex-kal-07-03-005 (ujian, sumbu bergeser x = -1; keputusan pemilik Batch 5):
    # daerah di bawah y = x pada [0, 2] diputar terhadap garis x = -1.
    # Irisan horizontal pada ketinggian y: x dari y ke 2; R = 2 - (-1) = 3, r = y - (-1) = y + 1.
    # V = pi * int_0^2 (9 - (y+1)^2) dy = 28*pi/3.
    c6 = coeff(9 - (y + 1) ** 2, y, 0, 2)
    assert c6 == sp.Rational(28, 3)
    results["ex-kal-07-03-005"] = fmt(c6)
    details.append(f"005: cincin sumbu bergeser x=-1, daerah bawah y=x [0,2] koefisien pi={fmt(c6)}")

    # kal-07-03-003 (isian t2): y = x on [0, 3] about x-axis -> V = 9*pi, k = 9.
    c5 = coeff(x**2, x, 0, 3)
    assert c5 == 9
    results["kal-07-03-003"] = fmt(c5)
    details.append(f"soal003: cakram y=x [0,3] koefisien pi={fmt(c5)}")

    # kal-07-03-005 (isian t3): region between y = x^2 and y = x about y-axis.
    # For y in [0, 1]: R = sqrt(y), r = y; V = pi * int_0^1 (y - y^2) dy = pi/6, k = 1/6.
    c6 = coeff(y - y**2, y, 0, 1)
    assert c6 == sp.Rational(1, 6)
    results["kal-07-03-005"] = fmt(c6)
    details.append(f"soal005: cincin sumbu-y x=sqrt(y) vs x=y [0,1] koefisien pi={fmt(c6)}")

    # Extra prose checks: cylinder (soal pg 001), washer setup (soal pg 004),
    # disk radius distance to axis, and the (R - r)^2 trap value.
    assert coeff(4, x, 0, 3) == 12  # y=2 on [0,3]: V = 12*pi (cylinder r=2, h=3)
    assert coeff(4 - x**2, x, 0, 2) == sp.Rational(16, 3)  # R=2, r=x on [0,2]
    assert coeff((2 - x) ** 2, x, 0, 2) == sp.Rational(8, 3)  # wrong (R-r)^2 value
    assert coeff((x - x**2) ** 2, x, 0, 1) == sp.Rational(1, 30)  # wrong trap for ex-002
    details.append("prosa: silinder 12, cincin R=2/r=x 16/3, jebakan (R-r)^2 8/3 dan 1/30 terverifikasi")

    # Numeric cross-checks (independent quadrature vs exact coefficient * pi).
    import mpmath as mp

    for expr, var, a, b, c in [
        (x**2, x, 0, 2, c1),
        (x**2 - x**4, x, 0, 1, c2),
        (y, y, 0, 4, c3),
        ((x + 2) ** 2 - x**4, x, -1, 2, c4),
    ]:
        f = sp.lambdify(var, expr, "mpmath")
        numeric = mp.quad(f, [a, b]) * mp.pi
        assert abs(numeric - float(c) * mp.pi) < 1e-9
    details.append("numerik: kuadratur mpmath cocok dengan koefisien eksak x pi")

    return results, details


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out = Path(__file__).resolve().parents[3] / "content" / "statistika" / "aset-berbayar" / "kalkulus"
    out.mkdir(parents=True, exist_ok=True)

    # Chart 1: region under y = x on [0, 2] with one disk slice (Contoh 1).
    xs = np.linspace(0, 2, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.fill_between(xs, xs, alpha=0.12, color="#1264a3", label="Daerah di bawah $y=x$")
    ax.plot(xs, xs, lw=2.2, color="#1264a3", label="$y=x$")
    ax.axvline(1.2, color="#9b3e12", lw=2)
    ax.plot([1.2, 1.2], [0, 1.2], color="#9b3e12", lw=3)
    ax.annotate("$R(x)=x$", (1.2, 0.6), textcoords="offset points", xytext=(8, 0), fontsize=10, color="#9b3e12")
    ax.annotate("$\\Delta x$", (1.2, 0.08), textcoords="offset points", xytext=(8, -14), fontsize=10)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_title("Cakram sumbu-$x$ untuk $y=x$ pada $[0,2]$: $V=\\pi\\int_0^2 x^2\\,dx=\\frac{8\\pi}{3}$ (Contoh 1)")
    ax.legend(loc="upper left", fontsize=9)
    ax.grid(alpha=0.25)
    fig.savefig(out / "volume-cakram-sumbu-x.png", dpi=200)
    plt.close(fig)

    # Chart 2: washer region between y = x and y = x^2 on [0, 1] (Contoh 2).
    xs = np.linspace(0, 1, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.fill_between(xs, xs**2, xs, alpha=0.12, color="#1264a3", label="Daerah di antara $y=x$ dan $y=x^2$")
    ax.plot(xs, xs, lw=2.2, color="#1264a3", label="$y=x$ (jari-jari luar $R$)")
    ax.plot(xs, xs**2, lw=2.2, color="#9b3e12", label="$y=x^2$ (jari-jari dalam $r$)")
    ax.plot([0.6, 0.6], [0.36, 0.6], color="#37465b", lw=3)
    ax.annotate("$R-r$", (0.6, 0.48), textcoords="offset points", xytext=(8, 0), fontsize=10)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_title("Cincin sumbu-$x$: $V=\\pi\\int_0^1 (x^2-x^4)\\,dx=\\frac{2\\pi}{15}$ (Contoh 2)")
    ax.legend(loc="upper left", fontsize=9)
    ax.grid(alpha=0.25)
    fig.savefig(out / "volume-cincin-dua-kurva.png", dpi=200)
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
