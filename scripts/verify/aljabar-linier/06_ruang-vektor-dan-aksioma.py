"""Verifikasi angka subbab AL 6.1 ruang vektor dan sepuluh aksioma.

Semua hitungan memakai Fraction (eksak). Skrip memeriksa:
- sepuluh aksioma pada contoh numerik R^2, R^3, M_2x2, dan P_2 (operasi standar),
- penyangkal sumber: Z (skalar 1/3), N (tanpa identitas aditif), selang [0,1],
  matriks 2x2 berentri kanan bawah tetap 2, dan operasi skalar tak standar
  k(u1,u2,u3) = (k*u1, 0, k*u3) dari Kuis II A.2,
- teorema turunan 0*v = 0 dan (-1)*v = -v pada contoh.

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan), --render-charts (dua PNG editorial).
"""

import argparse
import json
from fractions import Fraction
from pathlib import Path

F = Fraction


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def mul(k, u):
    return tuple(k * a for a in u)


def neg(u):
    return tuple(-a for a in u)


def zero(n):
    return tuple(F(0) for _ in range(n))


def check_standard_axioms(samples, scalars, dim):
    """Periksa 10 aksioma operasi standar pada sampel vektor (koordinat).

    Ketertutupan (aksioma 1-2) diperiksa sebagai "hasil operasi tetap
    berupa vektor berdimensi sama dengan entri rasional eksak" — untuk
    ruang penuh R^n, M_2x2, P_2 memang itulah sifat pendefinisinya.
    Uji ketertutupan yang substantif (himpunan bagian sejati) ada di
    skrip subruang 06_subruang-vektor.py, yang memakai predikat himpunan.
    """
    u, v, w = samples
    k, l = scalars
    checks = {
        "1 tertutup tambah": len(add(u, v)) == dim
        and all(isinstance(x, Fraction) for x in add(u, v)),
        "2 tertutup skalar": len(mul(k, u)) == dim
        and all(isinstance(x, Fraction) for x in mul(k, u)),
        "3 komutatif": add(u, v) == add(v, u),
        "4 asosiatif": add(add(u, v), w) == add(u, add(v, w)),
        "5 nol": add(u, zero(dim)) == u and add(zero(dim), u) == u,
        "6 invers": add(u, neg(u)) == zero(dim),
        "7 distribusi skalar": mul(k, add(u, v)) == add(mul(k, u), mul(k, v)),
        "8 distribusi vektor": mul(k + l, u) == add(mul(k, u), mul(l, u)),
        "9 asosiatif skalar": mul(k, mul(l, u)) == mul(k * l, u),
        "10 identitas skalar": mul(F(1), u) == u,
    }
    return checks


def nonstandard_mul(k, u):
    """Operasi skalar tak standar Kuis II A.2: k(u1,u2,u3) = (k*u1, 0, k*u3)."""
    return (k * u[0], F(0), k * u[2])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    details = {}

    # --- Contoh 1 (mudah): operasi R^2 standar ---
    u1, v1 = (F(2), F(-1)), (F(3), F(4))
    s1 = add(u1, v1)
    assert s1 == (F(5), F(3)) and add(v1, u1) == s1
    assert mul(F(3), u1) == (F(6), F(-3))
    details["ex-al-06-01-001"] = {"u+v": s1, "3u": mul(F(3), u1)}

    # --- Contoh 2 (sedang): 10 aksioma R^2 pada sampel + asosiatif ---
    samples2 = ((F(1), F(2)), (F(3), F(-1)), (F(-2), F(5)))
    checks2 = check_standard_axioms(samples2, (F(2), F(-3)), 2)
    assert all(checks2.values()), checks2
    assoc = add(add(samples2[0], samples2[1]), samples2[2])
    assert assoc == (F(2), F(6))
    details["ex-al-06-01-002"] = {"aksioma R2": checks2, "(u+v)+w": assoc}

    # R^3, M_2x2 (koordinat entri (1,1),(1,2),(2,1),(2,2)), P_2 (koefisien x^2,x,1)
    checks3 = check_standard_axioms(
        ((F(1), F(-2), F(3)), (F(0), F(5), F(-1)), (F(2), F(2), F(2))), (F(1, 2), F(4)), 3)
    assert all(checks3.values())
    checks_m = check_standard_axioms(
        ((F(1), F(2), F(3), F(4)), (F(-1), F(0), F(2), F(1)), (F(5), F(-3), F(1), F(0))),
        (F(3), F(-1, 2)), 4)
    assert all(checks_m.values())
    # Ketertutupan M_2x2 dibuktikan silang dengan operasi matriks sympy:
    # penjumlahan dan perkalian skalar pada tupel koordinat harus sama
    # dengan operasi pada matriks 2x2 yang bersangkutan.
    from sympy import Matrix as _Matrix
    _m1 = _Matrix(2, 2, [1, 2, 3, 4])
    _m2 = _Matrix(2, 2, [-1, 0, 2, 1])
    _flat = lambda m: tuple(F(int(x)) for row in m.tolist() for x in row)
    assert _flat(_m1 + _m2) == add((F(1), F(2), F(3), F(4)), (F(-1), F(0), F(2), F(1)))
    assert _flat(F(3) * _m1) == mul(F(3), (F(1), F(2), F(3), F(4)))
    checks_p = check_standard_axioms(
        ((F(3), F(2), F(5)), (F(1), F(-1), F(0)), (F(0), F(4), F(-2))), (F(-2), F(1, 3)), 3)
    assert all(checks_p.values())
    details["ruang baku"] = {"R3": checks3, "M2x2": checks_m, "P2": checks_p}

    # Teorema turunan pada contoh R^2
    u = (F(7), F(-4))
    assert mul(F(0), u) == zero(2)
    assert mul(F(-1), u) == neg(u)
    details["teorema turunan"] = {"0u": mul(F(0), u), "(-1)u": mul(F(-1), u)}

    # --- Contoh 3 (sedang): entri kanan bawah tetap 2 ---
    # A = [[1,0],[0,2]], B = [[0,1],[1,2]] -> A+B entri (2,2) = 4 (keluar himpunan)
    a = (F(1), F(0), F(0), F(2))
    b = (F(0), F(1), F(1), F(2))
    s3 = add(a, b)
    assert s3 == (F(1), F(1), F(1), F(4)) and s3[3] == F(4) != F(2)
    assert zero(4)[3] != F(2)  # matriks nol tidak anggota -> aksioma 5 gagal
    assert mul(F(3), a)[3] == F(6) != F(2)  # 3A entri (2,2) = 6 -> aksioma 2 gagal
    details["ex-al-06-01-003"] = {"A+B": s3, "3A": mul(F(3), a)}

    # --- Contoh 4 (ujian): operasi skalar tak standar ---
    u4 = (F(1), F(2), F(3))
    one_u4 = nonstandard_mul(F(1), u4)
    assert one_u4 == (F(1), F(0), F(3)) and one_u4 != u4  # aksioma 10 gagal
    # Aksioma skalar lain tetap berlaku pada sampel (penjumlahan standar):
    v4 = (F(4), F(-1), F(2))
    k, l = F(5), F(2)
    assert nonstandard_mul(k, add(u4, v4)) == add(nonstandard_mul(k, u4), nonstandard_mul(k, v4))
    assert nonstandard_mul(k + l, u4) == add(nonstandard_mul(k, u4), nonstandard_mul(l, u4))
    assert nonstandard_mul(k, nonstandard_mul(l, u4)) == nonstandard_mul(k * l, u4)
    assert nonstandard_mul(F(1, 2), u4) == (F(1, 2), F(0), F(3, 2))
    details["ex-al-06-01-004"] = {"1*u": one_u4, "5*u": nonstandard_mul(F(5), u4),
                                  "(1/2)*u": nonstandard_mul(F(1, 2), u4)}

    # Penyangkal lain dari sumber
    assert F(1, 3) * F(2) == F(2, 3) and F(2, 3).denominator != 1  # (1/3)*2 bukan bilangan bulat
    assert F(1) + F(1) == F(2) and not (F(0) <= F(2) <= F(1))  # [0,1] tidak tertutup tambah
    details["penyangkal"] = {"(1/3)*2": F(2, 3), "1+1 di [0,1]": F(2)}

    # --- Soal hitungan ---
    # al-06-01-003: 2u+3v untuk u=(4,-2), v=(-1,5) -> komponen kedua
    s003 = add(mul(F(2), (F(4), F(-2))), mul(F(3), (F(-1), F(5))))
    assert s003 == (F(5), F(11))
    # al-06-01-004: entri (2,2) dari [[3,1],[2,2]] + [[1,4],[0,2]]
    s004 = add((F(3), F(1), F(2), F(2)), (F(1), F(4), F(0), F(2)))
    assert s004 == (F(4), F(5), F(2), F(4))
    # al-06-01-005: komponen ketiga 4*(1,5,2) operasi tak standar
    s005 = nonstandard_mul(F(4), (F(1), F(5), F(2)))
    assert s005 == (F(4), F(0), F(8))
    details["soal"] = {"003": s003, "004": s004, "005": s005}

    results = {
        "ex-al-06-01-001": "5,3",
        "ex-al-06-01-002": "2,6",
        "ex-al-06-01-003": "4",
        "ex-al-06-01-004": "0",
        "al-06-01-003": "11",
        "al-06-01-004": "4",
        "al-06-01-005": "8",
    }

    if args.render_charts:
        render_charts()
    if args.details:
        print(json.dumps({k: str(v) for k, v in details.items()}, indent=2, ensure_ascii=False))
    print(json.dumps(results))


def render_charts():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    out_dir = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/aljabar-linier"
    out_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 11, "axes.titlesize": 12, "figure.dpi": 150})

    # Grafik 1: operasi vektor di R^2 (Contoh 1)
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.9))
    ax = axes[0]
    u = np.array([2, -1]); v = np.array([3, 4]); s = u + v
    for vec, color, label in [(u, "#1f77b4", "u = (2, -1)"), (v, "#d62728", "v = (3, 4)"),
                              (s, "#2ca02c", "u + v = (5, 3)")]:
        ax.annotate("", xy=vec, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        ax.plot(vec[0], vec[1], "o", color=color, ms=4)
        ax.text(vec[0] + 0.15, vec[1] + 0.15, label, color=color, fontsize=10)
    ax.plot([u[0], s[0]], [u[1], s[1]], "--", color="#d62728", lw=1)
    ax.plot([v[0], s[0]], [v[1], s[1]], "--", color="#1f77b4", lw=1)
    ax.set_xlim(-1, 7); ax.set_ylim(-2.5, 5.5); ax.grid(alpha=0.3); ax.set_aspect("equal")
    ax.set_title("Penjumlahan vektor di R^2 (aturan jajar genjang)")
    ax.set_xlabel("koordinat pertama"); ax.set_ylabel("koordinat kedua")

    ax = axes[1]
    for k, color in [(3, "#9467bd"), (1, "#1f77b4"), (-1, "#ff7f0e")]:
        vec = k * u
        ax.annotate("", xy=vec, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        ax.text(vec[0] + 0.15, vec[1] + 0.15, f"{k}u = ({vec[0]}, {vec[1]})",
                color=color, fontsize=10)
    ax.set_xlim(-3.5, 9.0); ax.set_ylim(-4, 2.5); ax.grid(alpha=0.3); ax.set_aspect("equal")
    ax.set_title("Perkalian skalar: 3u, 1u, dan -1u")
    ax.set_xlabel("koordinat pertama"); ax.set_ylabel("koordinat kedua")
    fig.tight_layout()
    fig.savefig(out_dir / "ruang-vektor-operasi-r2.png")
    plt.close(fig)

    # Grafik 2: himpunan bilangan dan penyangkal entri tetap 2
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.9))
    ax = axes[0]
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    boxes = [(0.5, 1.0, 9.0, 8.0, "R  ✓ ruang vektor atas R", "#2ca02c"),
             (1.2, 1.7, 7.6, 6.6, "Q  ✗ atas R: √2·1 ∉ Q (✓ atas Q)", "#d62728"),
             (1.9, 2.4, 6.2, 5.2, "Z  ✗ (1/3)·2 = 2/3 ∉ Z", "#d62728"),
             (2.6, 3.1, 4.8, 3.8, "N  ✗ tanpa unsur nol", "#d62728")]
    for x, y, w, h, label, color in boxes:
        ax.add_patch(plt.Rectangle((x, y), w, h, fill=False, edgecolor=color, lw=2))
        ax.text(x + 0.3, y + h - 0.55, label, color=color, fontsize=10, fontweight="bold")
    ax.text(5, 3.6, "[0,1] ✗  1 + 1 = 2 ∉ [0,1]", ha="center", fontsize=10, color="#d62728")
    ax.set_title("N ⊂ Z ⊂ Q ⊂ R: mana yang ruang vektor atas R?")

    ax = axes[1]
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.text(5, 9.3, "Matriks 2×2 berentri (2,2) tetap 2", ha="center", fontsize=12, fontweight="bold")
    ax.text(5, 7.6, "[[1, 0], [0, 2]]  +  [[0, 1], [1, 2]]", ha="center", fontsize=12)
    ax.text(5, 6.4, "=  [[1, 1], [1, 4]]", ha="center", fontsize=12)
    ax.text(5, 5.0, "entri (2,2) = 4 ≠ 2  →  hasil keluar himpunan", ha="center",
            fontsize=11, color="#d62728", fontweight="bold")
    ax.text(5, 3.8, "Aksioma 1 (tertutup penjumlahan) gagal.", ha="center", fontsize=11)
    ax.text(5, 2.6, "Matriks nol juga bukan anggota (aksioma 5 gagal),", ha="center", fontsize=10)
    ax.text(5, 1.8, "dan 3A berentri (2,2) = 6 (aksioma 2 gagal).", ha="center", fontsize=10)
    ax.text(5, 0.7, "Satu penyangkal cukup untuk menggugurkan.", ha="center",
            fontsize=11, style="italic")
    fig.tight_layout()
    fig.savefig(out_dir / "ruang-vektor-penyangkal.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
