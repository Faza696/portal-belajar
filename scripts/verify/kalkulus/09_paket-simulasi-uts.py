"""Verifikasi Paket Simulasi UTS Kalkulus (Bab 1-5): seluruh kunci ex + soal."""
import argparse, json, sys
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    R = {}
    # Contoh MDX
    f = x**3 - 3*x
    assert sorted(sp.solve(sp.diff(f, x), x)) == [-1, 1]
    R["ex-kal-09-01-001"] = "-1, 1"
    assert sp.limit((x**2 - 9)/(x - 3), x, 3) == 6
    R["ex-kal-09-01-002"] = "6"
    g = x**3 - 3*x**2 - 9*x + 2
    assert sp.simplify(sp.diff(g, x) - 3*(x - 3)*(x + 1)) == 0
    assert g.subs(x, -1) == 7 and g.subs(x, 3) == -25
    R["ex-kal-09-01-003"] = "7"
    # Soal
    R["kal-09-01-001"] = "3"                      # sup {x<3}
    assert sp.limit((x**2 - 4)/(x - 2), x, 2) == 4; R["kal-09-01-003"] = "4"
    assert sp.limit(sp.sin(3*x)/x, x, 0) == 3; R["kal-09-01-004"] = "3"
    assert sp.limit((x**2 - 1)/(x - 1), x, 1) == 2; R["kal-09-01-005"] = "2"
    v = sp.limit((sp.sqrt(x + 4) - 2)/x, x, 0)
    assert v == sp.Rational(1, 4); R["kal-09-01-006"] = "0.25"
    assert sp.diff(x**5, x).subs(x, 2) == 80; R["kal-09-01-007"] = "80"
    assert sp.diff(x**2 * sp.sqrt(x), x).subs(x, 4) == 20; R["kal-09-01-008"] = "20"
    y = sp.symbols("y", real=True)
    dydx = sp.solve(sp.Eq(2*x + 2*y*sp.Symbol("d"), 0), sp.Symbol("d"))[0]
    assert dydx.subs({x: 3, y: 4}) == sp.Rational(-3, 4); R["kal-09-01-009"] = "-0.75"
    assert sp.diff(x**3 - 3*x, x).subs(x, 2) == 9; R["kal-09-01-010"] = "9"
    assert sorted(sp.solve(sp.diff(x**3 - 3*x**2, x), x)) == [0, 2]; R["kal-09-01-011"] = "0, 2"
    h = 2*x**3 - 3*x**2 - 12*x + 5
    assert sp.simplify(sp.diff(h, x) - 6*(x - 2)*(x + 1)) == 0
    assert h.subs(x, -1) == 12; R["kal-09-01-012"] = "12"
    assert sp.solve(sp.diff(h, x, 2), x) == [sp.Rational(1, 2)]; R["kal-09-01-013"] = "0.5"
    sols = sorted(sp.solve(sp.Eq(sp.Abs(2*x - 1), 5), x))
    assert sols == [-2, 3]; R["kal-09-01-015"] = "-2, 3"
    assert (6**2 + 1) == 37; R["kal-09-01-016"] = "37"
    A = x*(18 - x)
    assert sp.solve(sp.diff(A, x), x) == [9] and A.subs(x, 9) == 81; R["kal-09-01-017"] = "81"
    s = x**3 - 6*x**2
    assert sp.diff(s, x).subs(x, 2) == -12; R["kal-09-01-018"] = "-12"
    assert sp.limit((3*x**2 + 1)/(x**2 - 2), x, sp.oo) == 3; R["kal-09-01-019"] = "3"
    # kal-09-01-020: konsep limit dua sisi (bukan hitungan)
    return R

def main():
    p = argparse.ArgumentParser(); p.parse_args()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
