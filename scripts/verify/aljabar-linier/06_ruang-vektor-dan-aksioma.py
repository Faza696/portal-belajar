"""Verifikasi angka subbab AL 6.1 ruang vektor dan sepuluh aksioma.

Semua hitungan memakai sympy (eksak) dan Fraction. Skrip memeriksa:
- kesepuluh aksioma untuk M_2x2 dan P_2 secara SIMBOLIK dengan anggota
  umum (matriks berentri simbolik a_ij/b_ij/c_ij; polinom berkoefisien
  simbolik a_i/b_i/c_i) — bukan sekadar satu sampel angka. Kesamaan
  matriks diperiksa lewat selisih tiap entri yang diekspansi (meq),
  karena kesamaan struktural sympy tidak mengekspansi k*(a+b);
- kesepuluh aksioma R^2 pada contoh numerik (Contoh 2) plus cek silang
  matriks sympy untuk M_2x2;
- penyangkal sumber: Z (skalar 1/3), N (tanpa unsur nol), selang [0,1],
  matriks 2x2 berentri kanan bawah tetap 2, operasi skalar tak standar
  k(u1,u2,u3) = (k*u1, 0, k*u3) dari Kuis II A.2;
- koreksi audit: Q BUKAN ruang vektor atas R (sqrt(2)*1 = sqrt(2)
  irasional, bukan anggota Q), padahal Q adalah ruang vektor atas Q;
- teorema turunan 0*v = 0 dan (-1)*v = -v pada contoh;
- kunci bank soal subbab 6.1: huruf jawaban PG plus nilai numerik
  opsi yang ditunjuk untuk soal hitungan, dan nilai kebenaran tiap
  opsi untuk soal pernyataan (002, 006, 008).

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan).
"""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, Poly, Rational, expand, sqrt, symbols

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/06-ruang-vektor.yaml"
SUBBAB = "ruang-vektor-dan-aksioma"


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def mul(k, u):
    return tuple(k * a for a in u)


def neg(u):
    return tuple(-a for a in u)


def zero(n):
    return tuple(F(0) for _ in range(n))


def meq(X, Y):
    """Kesamaan dua matriks simbolik: selisih tiap entri diekspansi == 0."""
    return X.shape == Y.shape and all(expand(a - b) == 0 for a, b in zip(X, Y))


def check_standard_axioms(samples, scalars, dim):
    """Periksa 10 aksioma operasi standar pada sampel vektor (koordinat)."""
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


def check_axioms_m2x2_symbolic():
    """Kesepuluh aksioma M_2x2 dengan matriks umum bersimbol real.

    Ketertutupan di sini berarti hasil operasi tetap matriks 2x2
    berentri real (bentuk + domain entri diperiksa); uji ketertutupan
    yang substantif pada himpunan bagian sejati ada di penyangkal
    matriks berentri tetap 2 di bawah.
    """
    a11, a12, a21, a22, b11, b12, b21, b22, c11, c12, c21, c22, k, l = symbols(
        "a11 a12 a21 a22 b11 b12 b21 b22 c11 c12 c21 c22 k l", real=True
    )
    A = Matrix([[a11, a12], [a21, a22]])
    B = Matrix([[b11, b12], [b21, b22]])
    C = Matrix([[c11, c12], [c21, c22]])
    Z = Matrix.zeros(2, 2)
    s1, s2 = A + B, k * A
    checks = {
        "1 tertutup tambah": s1.shape == (2, 2) and all(e.is_real for e in s1),
        "2 tertutup skalar": s2.shape == (2, 2) and all(e.is_real for e in s2),
        "3 komutatif": meq(A + B, B + A),
        "4 asosiatif": meq((A + B) + C, A + (B + C)),
        "5 nol": meq(A + Z, A) and meq(Z + A, A),
        "6 invers": meq(A + (-A), Z),
        "7 distribusi skalar": meq(k * (A + B), k * A + k * B),
        "8 distribusi vektor": meq((k + l) * A, k * A + l * A),
        "9 asosiatif skalar": meq(k * (l * A), (k * l) * A),
        "10 identitas skalar": meq(1 * A, A),
    }
    return checks


def check_axioms_p2_symbolic():
    """Kesepuluh aksioma P_2 dengan polinom umum bersimbol real.

    Ketertutupan berarti derajat hasil operasi tetap <= 2 (diperiksa
    lewat Poly.degree); aksioma lain diperiksa sebagai identitas
    polinom yang diekspansi.
    """
    x = symbols("x")
    a0, a1, a2, b0, b1, b2, c0, c1, c2, k, l = symbols(
        "a0 a1 a2 b0 b1 b2 c0 c1 c2 k l", real=True
    )
    p = a0 + a1 * x + a2 * x**2
    q = b0 + b1 * x + b2 * x**2
    r = c0 + c1 * x + c2 * x**2
    checks = {
        "1 tertutup tambah": Poly(expand(p + q), x).degree() <= 2,
        "2 tertutup skalar": Poly(expand(k * p), x).degree() <= 2,
        "3 komutatif": expand(p + q) == expand(q + p),
        "4 asosiatif": expand((p + q) + r) == expand(p + (q + r)),
        "5 nol": expand(p + 0) == expand(p),
        "6 invers": expand(p + (-p)) == 0,
        "7 distribusi skalar": expand(k * (p + q)) == expand(k * p + k * q),
        "8 distribusi vektor": expand((k + l) * p) == expand(k * p + l * p),
        "9 asosiatif skalar": expand(k * (l * p)) == expand((k * l) * p),
        "10 identitas skalar": expand(1 * p) == expand(p),
    }
    return checks


def parse_int_option(text):
    """Ambil bilangan bulat dari teks opsi PG (mis. '$11$' -> 11)."""
    cleaned = str(text).replace("$", "").replace("\\", "").strip()
    return int(cleaned)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()

    details = {}

    # --- Bukti simbolik penuh: M_2x2 dan P_2 ---
    checks_m = check_axioms_m2x2_symbolic()
    assert all(checks_m.values()), checks_m
    checks_p = check_axioms_p2_symbolic()
    assert all(checks_p.values()), checks_p
    details["bukti simbolik"] = {"M2x2": checks_m, "P2": checks_p}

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
    checks_m_num = check_standard_axioms(
        ((F(1), F(2), F(3), F(4)), (F(-1), F(0), F(2), F(1)), (F(5), F(-3), F(1), F(0))),
        (F(3), F(-1, 2)), 4)
    assert all(checks_m_num.values())
    # Ketertutupan M_2x2 dibuktikan silang dengan operasi matriks sympy:
    # penjumlahan dan perkalian skalar pada tupel koordinat harus sama
    # dengan operasi pada matriks 2x2 yang bersangkutan.
    _m1 = Matrix(2, 2, [1, 2, 3, 4])
    _m2 = Matrix(2, 2, [-1, 0, 2, 1])
    _flat = lambda m: tuple(F(int(x)) for row in m.tolist() for x in row)
    assert _flat(_m1 + _m2) == add((F(1), F(2), F(3), F(4)), (F(-1), F(0), F(2), F(1)))
    assert _flat(F(3) * _m1) == mul(F(3), (F(1), F(2), F(3), F(4)))
    checks_p_num = check_standard_axioms(
        ((F(3), F(2), F(5)), (F(1), F(-1), F(0)), (F(0), F(4), F(-2))), (F(-2), F(1, 3)), 3)
    assert all(checks_p_num.values())
    details["ruang baku"] = {"R3": checks3, "M2x2": checks_m_num, "P2": checks_p_num}

    # Teorema turunan pada contoh R^2
    u = (F(7), F(-4))
    assert mul(F(0), u) == zero(2)
    assert mul(F(-1), u) == neg(u)
    details["teorema turunan"] = {"0u": mul(F(0), u), "(-1)u": mul(F(-1), u)}

    # --- Penyangkal §5: matriks berentri kanan bawah tetap 2 ---
    # A = [[1,0],[0,2]], B = [[0,1],[1,2]] -> A+B entri (2,2) = 4 (keluar himpunan)
    a = (F(1), F(0), F(0), F(2))
    b = (F(0), F(1), F(1), F(2))
    s_fixed = add(a, b)
    assert s_fixed == (F(1), F(1), F(1), F(4)) and s_fixed[3] == F(4) != F(2)
    assert zero(4)[3] != F(2)  # matriks nol tidak anggota -> aksioma 5 gagal
    assert mul(F(3), a)[3] == F(6) != F(2)  # 3A entri (2,2) = 6 -> aksioma 2 gagal
    details["penyangkal entri tetap 2"] = {"A+B": s_fixed, "3A": mul(F(3), a)}

    # --- Contoh 3 (ujian): operasi skalar tak standar ---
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
    details["ex-al-06-01-003"] = {"1*u": one_u4, "5*u": nonstandard_mul(F(5), u4),
                                  "(1/2)*u": nonstandard_mul(F(1, 2), u4)}

    # --- Koreksi audit: Q bukan ruang vektor atas R ---
    # 1 in Q, tetapi sqrt(2) * 1 = sqrt(2) irasional, bukan anggota Q.
    assert sqrt(2).is_irrational is True
    assert sqrt(2).is_rational is False
    assert Rational(1, 1).is_rational is True  # 1 anggota Q
    # Q atas Q sendiri lolos pada contoh ini: (1/3)*2 = 2/3 tetap rasional.
    assert Rational(2, 3).is_rational is True
    details["koreksi Q"] = {"sqrt(2) irasional": True, "1 anggota Q": True}

    # --- Penyangkal lain dari sumber ---
    assert F(1, 3) * F(2) == F(2, 3) and F(2, 3).denominator != 1  # (1/3)*2 bukan bilangan bulat
    assert F(1) + F(1) == F(2) and not (F(0) <= F(2) <= F(1))  # [0,1] tidak tertutup tambah
    details["penyangkal"] = {"(1/3)*2": F(2, 3), "1+1 di [0,1]": F(2)}

    # --- Soal hitungan subbab ini ---
    # al-06-01-003: 2u+3v untuk u=(4,-2), v=(-1,5) -> komponen kedua
    s003 = add(mul(F(2), (F(4), F(-2))), mul(F(3), (F(-1), F(5))))
    assert s003 == (F(5), F(11))
    # al-06-01-004: entri (2,2) dari [[3,1],[2,2]] + [[1,4],[0,2]]
    s004 = add((F(3), F(1), F(2), F(2)), (F(1), F(4), F(0), F(2)))
    assert s004 == (F(4), F(5), F(2), F(4))
    # al-06-01-005: komponen ketiga 4*(1,5,2) operasi tak standar
    s005 = nonstandard_mul(F(4), (F(1), F(5), F(2)))
    assert s005 == (F(4), F(0), F(8))
    # al-06-01-007: entri (2,1) dari A+2B, A=[[1,2],[3,4]], B=[[0,-1],[2,1]]
    a007 = Matrix([[1, 2], [3, 4]])
    b007 = Matrix([[0, -1], [2, 1]])
    s007 = a007 + 2 * b007
    assert s007 == Matrix([[1, 0], [7, 6]])
    details["soal"] = {"003": s003, "004": s004, "005": s005, "007": s007}

    # --- Nilai kebenaran tiap opsi soal pernyataan ---
    # al-06-01-002 (Z atas R): B salah (alasan hanya jumlah bulat, lupa
    # skalar pecahan); A benar ((1/3)*2 = 2/3 bukan bulat); C salah
    # (0 dan lawan tidak menjamin ketertutupan skalar); D salah
    # (1+1 = 2 tetap anggota Z; penjumlahan Z tertutup).
    assert F(1, 3) * F(2) == F(2, 3) and F(2, 3).denominator != 1
    assert F(1) + F(1) == F(2)  # D salah: 1+1 tetap di Z
    # al-06-01-006 (sembilan aksioma): A salah (pengecualian aksioma 10
    # tidak ada); B benar (Contoh 3: aksioma 1-9 lolos, aksioma 10
    # gagal, bukan ruang vektor); C salah (1u = u tidak mengikuti dari
    # aksioma 7: ambil operasi tak standar, k=1 memberi (1,0,3) != u
    # padahal aksioma 7 berlaku); D salah (ketertutupan saja tidak
    # cukup: operasi tak standar lolos aksioma 1-2 tetapi gugur).
    assert one_u4 != u4  # B benar: tepat satu aksioma patah, tetap gugur
    assert nonstandard_mul(F(1), u4) == (F(1), F(0), F(3))  # C salah
    # al-06-01-008 (Q sebagai ruang vektor): A salah (Q subset R tidak
    # menjamin ketertutupan skalar real); B benar (Q ruang vektor atas
    # Q, bukan atas R karena sqrt(2)*1 bukan anggota Q); C salah
    # ((1/3)*2 = 2/3 tetap anggota Q); D salah (hasil kali skalar
    # real dengan anggota Q bisa keluar dari Q).
    assert sqrt(2).is_rational is False
    assert Rational(2, 3).is_rational is True
    details["opsi pernyataan"] = {"002": "A", "006": "B", "008": "B"}

    # --- Cek kunci bank soal subbab ini ---
    # huruf jawaban PG + nilai numerik opsi yang ditunjuk (soal hitungan)
    expected = {
        "al-06-01-009": ("B", None),
        "al-06-01-010": ("C", None),
        "al-06-01-001": ("C", None),
        "al-06-01-002": ("A", None),
        "al-06-01-003": ("D", "11"),
        "al-06-01-004": ("C", "4"),
        "al-06-01-005": ("B", "8"),
        "al-06-01-006": ("B", None),
        "al-06-01-007": ("C", "7"),
        "al-06-01-008": ("B", None),
    }
    if BANK.exists():
        import yaml

        bank = yaml.safe_load(BANK.read_text(encoding="utf-8")) or []
        checked = 0
        for soal in bank:
            if soal.get("subbab") != SUBBAB:
                continue
            sid = soal["id"]
            assert sid in expected, f"soal {sid} tidak dikenal verifier"
            letter, value = expected[sid]
            assert str(soal["jawaban"]) == letter, (
                f"jawaban {sid} di bank ({soal['jawaban']}) "
                f"berbeda dari hitung ulang ({letter})"
            )
            assert soal.get("tipe") == "pg", f"soal {sid} harus pg, bukan {soal.get('tipe')}"
            if value is not None:
                idx = ord(letter) - ord("A")
                opsi = soal["pilihan"][idx]
                assert str(parse_int_option(opsi)) == value, (
                    f"opsi {letter} soal {sid} ({opsi}) berbeda dari hitung ulang ({value})"
                )
                assert str(soal.get("hasil")) == value, (
                    f"hasil {sid} di bank ({soal.get('hasil')}) "
                    f"berbeda dari hitung ulang ({value})"
                )
            checked += 1
        assert checked == len(expected), (
            f"bank hanya memuat {checked} soal subbab ini, "
            f"diharapkan {len(expected)}"
        )
    else:
        print(
            f"PERINGATAN: bank soal {BANK} belum ada; "
            "cek jawaban bank dilewati.",
            file=sys.stderr,
        )

    results = {
        "ex-al-06-01-001": "5,3",
        "ex-al-06-01-002": "2,6",
        "ex-al-06-01-003": "0",
        "al-06-01-003": "11",
        "al-06-01-004": "4",
        "al-06-01-005": "8",
        "al-06-01-007": "7",
    }

    if args.details:
        print(json.dumps({k: str(v) for k, v in details.items()}, indent=2, ensure_ascii=False))
    print(json.dumps(results))


if __name__ == "__main__":
    main()
