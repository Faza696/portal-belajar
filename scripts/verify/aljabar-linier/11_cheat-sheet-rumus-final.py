"""Verifikasi cheat sheet rumus final Aljabar Linier (subbab 11.2).

Skrip ini menghitung ulang contoh cheat sheet, representasi rumus kunci
Bab 1-11, dan kunci lima soal subbab cheat-sheet-rumus-final. Keluaran
baku adalah objek JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
import re
import sys
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/11-nilai-eigen-dan-diagonalisasi.yaml"
SUBBAB = "cheat-sheet-rumus-final"
lam = sp.symbols("lam")


def mat(rows):
    return sp.Matrix([[sp.sympify(entry) for entry in row] for row in rows])


def vec(*entries):
    return sp.Matrix([sp.sympify(entry) for entry in entries])


def dot(u, v):
    return sp.simplify((u.T * v)[0])


def parse_option_number(text):
    """Ubah opsi numerik LaTeX sederhana menjadi ekspresi SymPy eksak."""
    s = str(text).strip().strip("$")
    s = re.sub(r"\\sqrt\{([^{}]+)\}", r"sqrt(\1)", s)
    s = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", s)
    s = s.replace("^", "**")
    return sp.simplify(sp.sympify(s, rational=True))


def parse_hasil_number(value):
    return sp.simplify(sp.sympify(str(value).replace("^", "**"), rational=True))


def assert_equal(actual, expected, label):
    assert sp.simplify(actual - expected) == 0, f"{label}: {actual} != {expected}"


def check_bank(results):
    assert BANK.exists(), f"bank soal tidak ditemukan: {BANK}"
    import yaml

    bank = yaml.safe_load(BANK.read_text(encoding="utf-8")) or []
    soal_subbab = [s for s in bank if s.get("subbab") == SUBBAB]
    assert len(soal_subbab) == 5, f"subbab {SUBBAB} harus berisi 5 soal, ditemukan {len(soal_subbab)}"

    expected_letter = {
        "al-11-02-001": "A",
        "al-11-02-002": "B",
        "al-11-02-003": "B",
        "al-11-02-004": "A",
        "al-11-02-005": "C",
    }
    expected_numeric = {
        "al-11-02-001": sp.Integer(-1),
        "al-11-02-002": sp.Rational(13, 5),
        "al-11-02-003": sp.Integer(2),
        "al-11-02-004": 1 / sp.sqrt(6),
    }
    expected_tingkat = {
        "al-11-02-001": 1,
        "al-11-02-002": 2,
        "al-11-02-003": 2,
        "al-11-02-004": 3,
        "al-11-02-005": 3,
    }
    expected_gratis = {
        "al-11-02-001": True,
        "al-11-02-002": True,
        "al-11-02-003": False,
        "al-11-02-004": True,
        "al-11-02-005": False,
    }

    assert {s["id"] for s in soal_subbab} == set(expected_letter), "id soal cheat sheet tidak cocok"
    for soal in soal_subbab:
        sid = soal["id"]
        assert soal["tipe"] == "pg", f"{sid}: tipe harus pg"
        assert soal["tingkat"] == expected_tingkat[sid], f"{sid}: tingkat tidak cocok"
        assert soal["gratis"] is expected_gratis[sid], f"{sid}: gratis tidak cocok"
        assert len(soal["pilihan"]) == 4, f"{sid}: pilihan harus 4"
        assert len(set(soal["pilihan"])) == 4, f"{sid}: pilihan harus berbeda"
        assert soal["jawaban"] == expected_letter[sid], (
            f"jawaban {sid} di bank ({soal['jawaban']}) berbeda dari hitung ulang ({expected_letter[sid]})"
        )
        idx = ord(soal["jawaban"]) - ord("A")
        if sid in expected_numeric:
            assert soal.get("hitungan") is True, f"{sid}: hitungan harus true"
            assert_equal(parse_hasil_number(soal["hasil"]), expected_numeric[sid], f"{sid} hasil")
            assert_equal(parse_option_number(soal["pilihan"][idx]), expected_numeric[sid], f"{sid} opsi jawaban")
            assert results[sid] == str(soal["hasil"]), f"{sid}: hasil JSON tidak sama dengan bank"
        else:
            assert soal.get("hitungan") is False, f"{sid}: hitungan harus false"
            assert "hasil" not in soal, f"{sid}: soal konseptual tidak boleh punya hasil"
            assert "m_g(4) = 1 < m_a(4) = 2" in soal["pilihan"][idx], f"{sid}: opsi benar harus memuat perbandingan mg dan ma"


def main():
    results = {}

    # --- Contoh cheat sheet 1: tr(A) + det(A) = 11 ---
    A_ex1 = mat([[2, -1], [0, 3]])
    assert A_ex1.trace() == 5
    assert A_ex1.det() == 6
    assert A_ex1.trace() + A_ex1.det() == 11
    results["ex-al-11-02-001"] = "11"

    # --- Contoh cheat sheet 2: Cramer 2x + y = 5, x - y = 1 ---
    A_ex2 = mat([[2, 1], [1, -1]])
    b_ex2 = vec(5, 1)
    A1_ex2 = mat([[5, 1], [1, -1]])
    A2_ex2 = mat([[2, 5], [1, 1]])
    assert A_ex2.det() == -3
    assert A1_ex2.det() == -6
    assert A2_ex2.det() == -3
    sol_ex2 = vec(A1_ex2.det() / A_ex2.det(), A2_ex2.det() / A_ex2.det())
    assert sol_ex2 == vec(2, 1)
    assert A_ex2 * sol_ex2 == b_ex2
    results["ex-al-11-02-002"] = "2,1"

    # --- Contoh cheat sheet 3: nilai eigen 5 dan -1, mg = ma ---
    A_ex3 = mat([[1, 2], [4, 3]])
    assert sp.factor(A_ex3.charpoly(lam).as_expr()) == (lam - 5) * (lam + 1)
    assert A_ex3 * vec(1, 2) == 5 * vec(1, 2)
    assert A_ex3 * vec(1, -1) == -1 * vec(1, -1)
    assert len((A_ex3 - 5 * sp.eye(2)).nullspace()) == 1
    assert len((A_ex3 + sp.eye(2)).nullspace()) == 1
    assert A_ex3.trace() == 4 and A_ex3.det() == -5
    P_ex3 = sp.Matrix.hstack(vec(1, 2), vec(1, -1))
    D_ex3 = sp.diag(5, -1)
    assert A_ex3 * P_ex3 == P_ex3 * D_ex3
    results["ex-al-11-02-003"] = "5,-1"

    # --- Representasi 17 aturan hitung matriks a-q ---
    A = mat([[1, 2], [3, 4]])
    B = mat([[5, 6], [7, 8]])
    C = mat([[2, 1], [0, 3]])
    Z = sp.zeros(2)
    a, b = sp.Integer(2), sp.Integer(3)
    assert A + B == B + A
    assert A + (B + C) == (A + B) + C
    assert A * (B * C) == (A * B) * C
    assert A * (B + C) == A * B + A * C
    assert (B + C) * A == B * A + C * A
    assert A * (B - C) == A * B - A * C
    assert (B - C) * A == B * A - C * A
    assert a * (B + C) == a * B + a * C
    assert a * (B - C) == a * B - a * C
    assert (a + b) * C == a * C + b * C
    assert (a - b) * C == a * C - b * C
    assert (a * b) * C == a * (b * C)
    assert a * (B * C) == (a * B) * C == B * (a * C)
    assert A + Z == Z + A == A
    assert A - A == Z
    assert Z - A == -A
    assert A * Z == Z and Z * A == Z

    # --- Determinan: tukar baris membalik tanda; adjoin memberi invers ---
    D_swap = A.copy()
    D_swap.row_swap(0, 1)
    assert D_swap.det() == -A.det()
    A_adj = mat([[3, 2, -1], [1, 6, 3], [2, -4, 0]])
    assert A_adj.det() == 64
    assert A_adj * A_adj.adjugate() == A_adj.det() * sp.eye(3)
    assert A_adj * A_adj.inv() == sp.eye(3)

    # --- Vektor: norma, dot, proyeksi, silang, jarak ---
    u = vec(1, 2, 2)
    v = vec(2, -1, 0)
    w = vec(3, 4, 0)
    e1 = vec(1, 0, 0)
    assert sp.sqrt(dot(u, u)) == 3
    assert dot(u, v) == 0
    assert (dot(w, e1) / dot(e1, e1)) * e1 == vec(3, 0, 0)
    assert u.cross(v) == vec(2, 4, -5)
    assert sp.sqrt(dot(u.cross(v), u.cross(v))) == 3 * sp.sqrt(5)
    assert sp.sqrt(dot(vec(4, 6, 3) - vec(1, 2, 3), vec(4, 6, 3) - vec(1, 2, 3))) == 5

    # --- Rank-nullitas pada contoh 3x5 ---
    R = mat([[1, 0, 0, 2, 1], [0, 1, 0, 1, 1], [0, 0, 1, 0, 1]])
    assert R.rank() == 3
    assert len(R.nullspace()) == 2
    assert R.rank() + len(R.nullspace()) == R.cols

    # --- Gram-Schmidt: ortogonal dan norma satu ---
    a_vec = vec(1, 1, 1)
    b_vec = vec(1, 0, 1)
    v1 = a_vec
    coeff = dot(b_vec, v1) / dot(v1, v1)
    v2 = b_vec - coeff * v1
    e1_gs = v1 / sp.sqrt(dot(v1, v1))
    e2_gs = v2 / sp.sqrt(dot(v2, v2))
    assert coeff == sp.Rational(2, 3)
    assert v2 == vec(sp.Rational(1, 3), sp.Rational(-2, 3), sp.Rational(1, 3))
    assert dot(e1_gs, e2_gs) == 0
    assert sp.sqrt(dot(e1_gs, e1_gs)) == 1
    assert sp.sqrt(dot(e2_gs, e2_gs)) == 1
    assert_equal(e2_gs[0], 1 / sp.sqrt(6), "komponen pertama e2")

    # --- Hitung ulang lima soal cheat sheet ---
    A_s1 = mat([[3, 2], [0, -1]])
    assert A_s1.trace() + A_s1.det() == -1
    results["al-11-02-001"] = "-1"

    A_s2 = mat([[3, 2], [1, -1]])
    b_s2 = vec(7, 1)
    A1_s2 = mat([[7, 2], [1, -1]])
    A2_s2 = mat([[3, 7], [1, 1]])
    assert A_s2.det() == -5 and A1_s2.det() == -9 and A2_s2.det() == -4
    sol_s2 = vec(A1_s2.det() / A_s2.det(), A2_s2.det() / A_s2.det())
    assert sol_s2 == vec(sp.Rational(9, 5), sp.Rational(4, 5))
    assert A_s2 * sol_s2 == b_s2
    assert sol_s2[0] + sol_s2[1] == sp.Rational(13, 5)
    results["al-11-02-002"] = "13/5"

    results["al-11-02-003"] = "2"
    results["al-11-02-004"] = "1/sqrt(6)"

    A_s5 = mat([[4, 1], [0, 4]])
    assert sp.factor(A_s5.charpoly(lam).as_expr()) == (lam - 4) ** 2
    assert len((A_s5 - 4 * sp.eye(2)).nullspace()) == 1
    assert A_s5.det() == 16

    check_bank(results)
    print(json.dumps(results))


if __name__ == "__main__":
    main()
