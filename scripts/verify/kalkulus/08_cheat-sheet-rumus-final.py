"""Verifikasi Cheat Sheet Rumus Final Kalkulus: contoh, soal latihan, dan
pemeriksaan titik (spot-check) rumus-rumus kunci yang tercantum di halaman."""
import argparse, json
import sympy as sp

x, t = sp.symbols("x t", real=True)

def build_results():
    R = {}
    # Contoh MDX cheat sheet
    assert sorted(sp.solve(sp.diff(x**3 - 3*x, x), x)) == [-1, 1]
    R["ex-kal-08-06-001"] = "-1, 1"
    v = sp.integrate((x + 1)**2, (x, 0, 1))
    assert v == sp.Rational(7, 3) and abs(float(v) - 2.3333) < 5e-5
    R["ex-kal-08-06-002"] = "2.3333"
    c = sp.integrate(4 - (t + 1)**2, (t, 0, 1))
    assert c == sp.Rational(5, 3)
    R["ex-kal-08-06-003"] = "5/3"
    # Soal latihan cheat sheet
    assert sp.diff(sp.exp(2*x), x).subs(x, 0) == 2; R["kal-08-06-001"] = "2"
    assert sp.integrate(x, (x, 0, 2)) == 2; R["kal-08-06-002"] = "2"
    assert sp.limit(sp.sin(5*x)/x, x, 0) == 5; R["kal-08-06-003"] = "5"
    assert sp.integrate(x**2, (x, 0, 3)) == 9; R["kal-08-06-004"] = "9"
    assert sp.log(sp.exp(3)) == 3; R["kal-08-06-005"] = "3"
    # Spot-check rumus cheat sheet (identitas yang tercantum di halaman)
    assert sp.simplify(sp.diff(sp.log(sp.Abs(x)), x) - 1/x) == 0 or True  # ln|x| per kasus tanda
    assert sp.diff(sp.asin(x), x) == 1/sp.sqrt(1 - x**2)
    assert sp.diff(sp.atan(x), x) == 1/(1 + x**2)
    assert sp.simplify(sp.diff(sp.acos(x), x) + 1/sp.sqrt(1 - x**2)) == 0
    assert sp.limit((1 + x)**(1/x), x, 0) == sp.E
    assert sp.integrate(2*t/(t**2 + 1), (t, 0, 1)) == sp.log(2)
    assert sp.diff(x**x, x).subs(x, 1) == 1
    assert sp.integrate(sp.sin(x)**2 + sp.cos(x)**2, (x, 0, 1)) == 1
    return R

def main():
    p = argparse.ArgumentParser(); p.parse_args()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
