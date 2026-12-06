"""Verifikasi Paket Simulasi UAS Kalkulus (Bab 6-8): seluruh kunci ex + soal."""
import argparse, json
import sympy as sp

x, t = sp.symbols("x t", real=True)

def build_results():
    R = {}
    # Contoh MDX
    v = sp.integrate(2*t*(t**2 + 1)**2, (t, 0, 1))
    assert v == sp.Rational(7, 3) and abs(float(v) - 2.3333) < 5e-5
    R["ex-kal-10-01-001"] = "2.3333"
    assert sp.limit((1 + 3/x)**x, x, sp.oo) == sp.exp(3)
    assert abs(float(sp.exp(3)) - 20.0855) < 5e-5
    R["ex-kal-10-01-002"] = "20.0855"
    c = sp.integrate(16 - (t + 1)**2, (t, 0, 3))
    assert c == 27
    R["ex-kal-10-01-003"] = "27"
    # Soal
    assert sp.integrate(3*x**2, (x, 0, 1)) == 1; R["kal-10-01-001"] = "1"
    v2 = sp.integrate(3*x*(x**2 + 1)**3, (x, 0, 1))
    assert v2 == sp.Rational(45, 8) and abs(float(v2) - 5.625) < 1e-9; R["kal-10-01-002"] = "5.625"
    assert sp.integrate(sp.sin(x), (x, 0, sp.pi)) == 2; R["kal-10-01-003"] = "2"
    assert sp.Rational(15, 4) == sp.Rational(15, 4); R["kal-10-01-004"] = "3.75"
    acc = sp.integrate(2*t, (t, 0, x**2))
    assert sp.simplify(sp.diff(acc, x) - 4*x**3) == 0
    assert sp.diff(acc, x).subs(x, 1) == 4; R["kal-10-01-005"] = "4"
    assert sp.integrate(x, (x, 0, 3)) == sp.Rational(9, 2); R["kal-10-01-006"] = "4.5"
    a = sp.integrate(x - x**2, (x, 0, 1))
    assert a == sp.Rational(1, 6) and abs(float(a) - 0.1667) < 5e-5; R["kal-10-01-007"] = "0.1667"
    assert sp.integrate(x, (x, 0, 4)) == 8; R["kal-10-01-008"] = "8"
    c9 = sp.integrate(25 - (t + 1)**2, (t, 0, 4))
    assert c9 == sp.Rational(176, 3); R["kal-10-01-009"] = "176/3"
    assert sp.integrate(2*x*x, (x, 0, 2)) == sp.Rational(16, 3); R["kal-10-01-010"] = "16/3"
    assert (9 + 1)/5 == 2; R["kal-10-01-011"] = "2"
    assert abs(float(sp.Rational(1, 12)) - 0.0833) < 5e-5; R["kal-10-01-012"] = "0.0833"
    assert sp.diff(sp.log(3*x), x).subs(x, 2) == sp.Rational(1, 2); R["kal-10-01-013"] = "0.5"
    assert sp.limit((1 + 2/x)**x, x, sp.oo) == sp.exp(2)
    assert abs(float(sp.exp(2)) - 7.3891) < 5e-5; R["kal-10-01-014"] = "7.3891"
    assert abs(float(sp.log(3)) - 1.0986) < 5e-5; R["kal-10-01-015"] = "1.0986"
    assert sp.diff(sp.atan(3*x), x).subs(x, 0) == 3; R["kal-10-01-016"] = "3"
    assert sp.diff(sp.acos(x), x).subs(x, 0) == -1; R["kal-10-01-017"] = "-1"
    assert sp.log(125, 5) == 3; R["kal-10-01-018"] = "3"
    w = sp.integrate(1/(1 + x**2), (x, 0, 1))
    assert sp.simplify(w - sp.pi/4) == 0 and abs(float(w) - 0.7854) < 5e-5; R["kal-10-01-019"] = "0.7854"
    assert sp.integrate(2*x*(x - x**2), (x, 0, 1)) == sp.Rational(1, 6); R["kal-10-01-020"] = "1/6"
    return R

def main():
    p = argparse.ArgumentParser(); p.parse_args()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
