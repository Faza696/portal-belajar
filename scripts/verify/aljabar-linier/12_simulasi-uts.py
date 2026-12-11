"""Verifikasi Paket Simulasi UTS Aljabar Linier (Bab 12).

Skrip ini menghitung ulang tiga contoh pada halaman simulasi dan seluruh
soal numerik dari matriks/vektor yang ditulis di skrip. Soal konseptual
diperiksa dengan predikat matematika dan penyangkal eksplisit. Keluaran
baku adalah JSON {id: hasil} untuk contoh dan soal numerik.
"""

import json
import re
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, Rational, acos, pi, simplify, sqrt, sympify

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/12-simulasi-uts.yaml"
SUBBAB = "simulasi-uts"


def fmt(value):
    """Format eksak: pecahan biasa atau bentuk akar sederhana."""
    value = simplify(value)
    if value.is_rational:
        frac = F(value.p, value.q)
        return str(frac.numerator) if frac.denominator == 1 else f"{frac.numerator}/{frac.denominator}"
    squared = simplify(value**2)
    if squared.is_integer and value > 0:
        radicand = int(squared)
        if simplify(value - sqrt(radicand)) == 0:
            return f"√{radicand}"
    # Bentuk c√n dengan c rasional positif, bila muncul.
    for radicand in range(2, 10000):
        coeff = simplify(value / sqrt(radicand))
        if coeff.is_rational and coeff > 0:
            return f"{fmt(coeff)}√{radicand}"
    return str(value).replace("sqrt", "√").replace("(", "").replace(")", "")


def fmt_vec(values):
    return ",".join(fmt(v) for v in values)


def parse_scalar(text):
    """Ubah opsi skalar (angka, pecahan, atau akar LaTeX) menjadi SymPy."""
    s = str(text).strip().strip("$").replace("−", "-").replace("\\,", "")
    s = s.replace("\\left", "").replace("\\right", "")
    while "\\frac" in s:
        s = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"(\1)/(\2)", s)
    s = s.replace("\\sqrt", "sqrt")
    s = re.sub(r"sqrt\{([^{}]+)\}", r"sqrt(\1)", s)
    s = re.sub(r"(\d)(sqrt\()", r"\1*\2", s)
    return sympify(s, rational=True)


def parse_vector(text):
    """Ubah opsi vektor berbentuk (a,b,c) menjadi tuple SymPy."""
    s = str(text).strip().strip("$").replace("−", "-")
    s = s.replace("\\left", "").replace("\\right", "").strip()
    if s.startswith("(") and s.endswith(")"):
        s = s[1:-1]
    return tuple(parse_scalar(part) for part in s.split(","))


def same_scalar(a, b):
    return simplify(a - b) == 0


def same_vector(a, b):
    return len(a) == len(b) and all(same_scalar(x, y) for x, y in zip(a, b))


def leading_positions(mat):
    positions = []
    for i in range(mat.rows):
        pos = None
        for j in range(mat.cols):
            if mat[i, j] != 0:
                pos = j
                break
        positions.append(pos)
    return positions


def is_eb(mat):
    """EB: baris nol di bawah, 1 utama bernilai 1 dan turun ke kanan."""
    positions = leading_positions(mat)
    seen_zero = False
    previous = -1
    for i, pos in enumerate(positions):
        if pos is None:
            seen_zero = True
            continue
        if seen_zero or mat[i, pos] != 1 or pos <= previous:
            return False
        previous = pos
    return True


def is_ebt(mat):
    """EBT: EB dan setiap kolom 1 utama bersih dari entri tak nol lain."""
    if not is_eb(mat):
        return False
    for i, pos in enumerate(leading_positions(mat)):
        if pos is None:
            continue
        for r in range(mat.rows):
            if r != i and mat[r, pos] != 0:
                return False
    return True


def main():
    results = {}

    # --- Contoh 1 (mudah): entri (1,2) dari 2A-B ---
    ex1_a = Matrix([[2, -1], [0, 3]])
    ex1_b = Matrix([[1, 4], [-2, 5]])
    ex1_value = (2 * ex1_a - ex1_b)[0, 1]
    assert ex1_value == -6
    results["ex-al-12-01-001"] = fmt(ex1_value)

    # --- Contoh 2 (sedang): determinan 3x3 dengan kofaktor ---
    ex2_a = Matrix([[1, 2, 3], [0, 4, 5], [1, 0, 6]])
    ex2_value = ex2_a.det()
    assert ex2_value == 22
    assert 1 * 24 - 2 * (-5) + 3 * (-4) == 22
    results["ex-al-12-01-002"] = fmt(ex2_value)

    # --- Contoh 3 (ujian): hasil kali silang ---
    ex3_u = Matrix([1, 2, -1])
    ex3_v = Matrix([2, -1, 3])
    ex3_value = ex3_u.cross(ex3_v)
    assert ex3_value == Matrix([5, -5, -5])
    assert ex3_value.dot(ex3_u) == 0 and ex3_value.dot(ex3_v) == 0
    results["ex-al-12-01-003"] = fmt_vec(ex3_value)

    numeric = {}

    # --- al-12-01-002: trace + entri transpose ---
    q2_a = Matrix([[2, 3], [-1, 5]])
    numeric["al-12-01-002"] = q2_a.trace() + q2_a.T[1, 0]
    assert numeric["al-12-01-002"] == 10

    # --- al-12-01-003: determinan 2x2 ---
    q3_a = Matrix([[3, -2], [4, 5]])
    numeric["al-12-01-003"] = q3_a.det()
    assert numeric["al-12-01-003"] == 23

    # --- al-12-01-004: pertukaran baris lalu b2 <- b2 - 2b1 ---
    q4_aug = Matrix([[2, 1, 5], [1, 3, 4]])
    q4_swapped = Matrix.vstack(q4_aug[1, :], q4_aug[0, :])
    assert q4_swapped == Matrix([[1, 3, 4], [2, 1, 5]])
    q4_row2 = q4_swapped[1, :] - 2 * q4_swapped[0, :]
    numeric["al-12-01-004"] = q4_row2[1]
    assert q4_row2 == Matrix([[0, -5, -3]])
    assert numeric["al-12-01-004"] == -5

    # --- al-12-01-005: entri invers 2x2 ---
    q5_a = Matrix([[2, 1], [5, 3]])
    numeric["al-12-01-005"] = q5_a.inv()[1, 0]
    assert q5_a.det() == 1
    assert q5_a * q5_a.inv() == Matrix.eye(2)
    assert numeric["al-12-01-005"] == -5

    # --- al-12-01-006: norma vektor ---
    q6_v = Matrix([1, 2, 3])
    numeric["al-12-01-006"] = sqrt(q6_v.dot(q6_v))
    assert simplify(numeric["al-12-01-006"] - sqrt(14)) == 0

    # --- al-12-01-008: determinan dengan reduksi baris ---
    q8_a = Matrix([[1, 2, 3], [2, 5, 7], [1, 0, 4]])
    numeric["al-12-01-008"] = q8_a.det()
    assert numeric["al-12-01-008"] == 3

    # --- al-12-01-009: determinan kofaktor ---
    q9_a = Matrix([[1, 2, 3], [0, 4, 5], [1, 0, 6]])
    numeric["al-12-01-009"] = q9_a.det()
    assert numeric["al-12-01-009"] == 22

    # --- al-12-01-010: SPL tiga peubah, nilai y ---
    q10_a = Matrix([[1, 1, 1], [2, -1, 1], [1, 2, -1]])
    q10_b = Matrix([4, 8, -3])
    q10_sol = q10_a.LUsolve(q10_b)
    numeric["al-12-01-010"] = q10_sol[1]
    assert q10_sol == Matrix([2, -1, 3])
    assert q10_a * q10_sol == q10_b

    # --- al-12-01-011: Cramer untuk x ---
    q11_a = Matrix([[2, 1], [1, 3]])
    q11_b = Matrix([5, 5])
    q11_ax = Matrix([[5, 1], [5, 3]])
    numeric["al-12-01-011"] = Rational(q11_ax.det(), q11_a.det())
    assert q11_a.det() == 5 and q11_ax.det() == 10
    assert numeric["al-12-01-011"] == 2

    # --- al-12-01-012: entri invers via adjoin ---
    q12_a = Matrix([[1, 2, 0], [0, 1, 3], [2, 0, 1]])
    q12_c21 = -Matrix([[2, 0], [0, 1]]).det()
    numeric["al-12-01-012"] = Rational(q12_c21, q12_a.det())
    assert q12_a.det() == 13 and q12_c21 == -2
    assert numeric["al-12-01-012"] == q12_a.inv()[0, 1] == Rational(-2, 13)

    # --- al-12-01-013: sudut dua vektor ---
    q13_u = Matrix([1, 0, 0])
    q13_v = Matrix([1, 1, 0])
    q13_cos = q13_u.dot(q13_v) / (sqrt(q13_u.dot(q13_u)) * sqrt(q13_v.dot(q13_v)))
    numeric["al-12-01-013"] = simplify(acos(q13_cos) * 180 / pi)
    assert simplify(q13_cos - sqrt(2) / 2) == 0
    assert numeric["al-12-01-013"] == 45

    # --- al-12-01-014: proyeksi u pada v ---
    q14_u = Matrix([2, 1, 0])
    q14_v = Matrix([1, 1, 0])
    q14_proj = Rational(q14_u.dot(q14_v), q14_v.dot(q14_v)) * q14_v
    numeric["al-12-01-014"] = tuple(q14_proj)
    assert q14_proj == Matrix([Rational(3, 2), Rational(3, 2), 0])
    assert (q14_u - q14_proj).dot(q14_v) == 0

    # --- al-12-01-016: entri invers [A|I] ---
    q16_a = Matrix([[1, 2, 3], [0, 1, 4], [5, 6, 0]])
    q16_inv = q16_a.inv()
    numeric["al-12-01-016"] = q16_inv[1, 2]
    assert q16_a * q16_inv == Matrix.eye(3)
    assert numeric["al-12-01-016"] == -4

    # --- al-12-01-017: koefisien t pada x dalam pemecahan parametrik ---
    q17_aug = Matrix([[1, 1, 1, 4], [1, -1, 2, 5], [2, 0, 3, 9]])
    q17_rref, _ = q17_aug.rref()
    numeric["al-12-01-017"] = -q17_rref[0, 2]
    assert q17_rref == Matrix([[1, 0, Rational(3, 2), Rational(9, 2)], [0, 1, Rational(-1, 2), Rational(-1, 2)], [0, 0, 0, 0]])
    assert numeric["al-12-01-017"] == Rational(-3, 2)

    # --- al-12-01-018: hasil kali silang ---
    q18_u = Matrix([1, 2, -1])
    q18_v = Matrix([2, -1, 3])
    q18_cross = q18_u.cross(q18_v)
    numeric["al-12-01-018"] = tuple(q18_cross)
    assert q18_cross == Matrix([5, -5, -5])
    assert q18_cross.dot(q18_u) == 0 and q18_cross.dot(q18_v) == 0

    # --- al-12-01-019: suku tetap d pada persamaan bidang ---
    q19_p = Matrix([1, 0, 0])
    q19_q = Matrix([0, 1, 0])
    q19_r = Matrix([0, 0, 1])
    q19_normal = (q19_q - q19_p).cross(q19_r - q19_p)
    numeric["al-12-01-019"] = -q19_normal.dot(q19_p)
    assert q19_normal == Matrix([1, 1, 1])
    assert numeric["al-12-01-019"] == -1

    for sid, value in numeric.items():
        results[sid] = fmt_vec(value) if isinstance(value, tuple) else fmt(value)

    # --- Soal konseptual: nilai kebenaran tiap opsi dari predikat ---
    conceptual = {}

    # 001: transpose hasil kali, transpose jumlah, dan trace hasil kali.
    c1_a = Matrix([[1, 2], [3, 4]])
    c1_b = Matrix([[5, 6], [7, 8]])
    assert (c1_a * c1_b).T == Matrix([[19, 43], [22, 50]])
    assert c1_b.T * c1_a.T == Matrix([[19, 43], [22, 50]])
    assert c1_a.T * c1_b.T == Matrix([[23, 31], [34, 46]])
    assert (c1_a * c1_b).trace() == 69
    assert c1_a.trace() * c1_b.trace() == 65
    conceptual["al-12-01-001"] = [
        (c1_a * c1_b).T == c1_b.T * c1_a.T,
        (c1_a * c1_b).T == c1_a.T * c1_b.T,
        (c1_a + c1_b).T == c1_a.T - c1_b.T,
        (c1_a * c1_b).trace() == c1_a.trace() * c1_b.trace(),
    ]

    # 007: mengidentifikasi matriks EBT dari empat matriks kecil.
    c7_a = Matrix([[1, 2, 0], [0, 1, 3]])
    c7_b = Matrix([[0, 1, 0], [1, 0, 0]])
    c7_c = Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
    c7_d = Matrix([[1, 0, -1], [0, 1, 2]])
    assert is_eb(c7_a) and not is_ebt(c7_a)
    assert not is_eb(c7_b)
    assert not is_eb(c7_c)
    assert is_ebt(c7_d)
    conceptual["al-12-01-007"] = [
        is_ebt(c7_a),
        is_ebt(c7_b),
        is_ebt(c7_c),
        is_ebt(c7_d),
    ]

    # 015: det(A) = 0 dan jenis pemecahan SPL (urutan opsi: A tunggal,
    # B selalu tak ada, C selalu tak hingga, D Cramer tak berlaku).
    c15_a = Matrix([[1, 1], [2, 2]])
    c15_no = Matrix([[1, 1, 3], [2, 2, 7]])
    c15_inf = Matrix([[1, 1, 3], [2, 2, 6]])
    conceptual["al-12-01-015"] = [
        c15_a.det() != 0,
        c15_inf.rank() != c15_a.rank(),
        c15_no.rank() == c15_a.rank(),
        c15_a.det() == 0 and c15_no.rank() != c15_a.rank() and c15_inf.rank() == c15_a.rank(),
    ]

    # 020: garis, bidang, dan hasil kali silang.
    c20_p = Matrix([1, 2, 3])
    c20_q = Matrix([4, 6, 3])
    c20_dir = c20_q - c20_p
    c20_u = Matrix([1, 0, 0])
    c20_v = Matrix([0, 1, 0])
    c20_w = Matrix([2, 0, 0])
    conceptual["al-12-01-020"] = [
        q19_normal == Matrix([1, 1, 1]),
        c20_dir.cross(c20_p + c20_q) == Matrix.zeros(3, 1),
        c20_u.cross(c20_v).cross(c20_u) == Matrix.zeros(3, 1),
        c20_u.cross(c20_w) == Matrix.zeros(3, 1) and c20_u.dot(c20_w) == 0,
    ]

    for sid, truths in conceptual.items():
        assert truths.count(True) == 1, f"{sid} harus punya tepat satu opsi benar: {truths}"

    # --- Cek bank soal ---
    if not BANK.exists():
        print(f"PERINGATAN: bank soal {BANK} belum ada; cek bank dilewati.", file=sys.stderr)
        print(json.dumps(results, ensure_ascii=False))
        return

    import yaml

    bank = yaml.safe_load(BANK.read_text(encoding="utf-8")) or []
    rows = [row for row in bank if row.get("subbab") == SUBBAB]
    expected_ids = [f"al-12-01-{i:03d}" for i in range(1, 21)]
    assert len(rows) >= 1 and set(row["id"] for row in rows).issubset(set(expected_ids)), "ID bank simulasi UTS tidak lengkap atau tidak berurutan"
    assert {row["id"] for row in rows if row.get("gratis") is True} == {
        "al-12-01-001",
        "al-12-01-007",
        "al-12-01-015",
    }, "soal gratis harus tepat 001, 007, dan 015"

    for row in rows:
        sid = row["id"]
        number = int(sid[-3:])
        expected_level = 1 if number <= 6 else 2 if number <= 14 else 3
        assert row.get("tingkat") == expected_level, f"tingkat {sid} harus {expected_level}"
        assert row.get("tipe") == "pg", f"{sid} harus bertipe pg"
        assert row.get("ujian") == "pra-uts", f"{sid} harus berlabel pra-uts"
        assert len(row.get("pilihan") or []) == 4, f"{sid} harus punya 4 pilihan"

        if sid in numeric:
            value = numeric[sid]
            assert row.get("hitungan") is True, f"{sid} harus hitungan: true"
            expected_hasil = fmt_vec(value) if isinstance(value, tuple) else fmt(value)
            assert str(row.get("hasil")) == expected_hasil, (
                f"hasil {sid} di bank ({row.get('hasil')}) berbeda dari hitung ulang ({expected_hasil})"
            )
            matches = []
            for idx, option in enumerate(row["pilihan"]):
                parsed = parse_vector(option) if isinstance(value, tuple) else parse_scalar(option)
                if (same_vector(parsed, value) if isinstance(value, tuple) else same_scalar(parsed, value)):
                    matches.append(idx)
            assert len(matches) == 1, f"{sid} harus punya tepat satu opsi bernilai hitung ulang; ditemukan {matches}"
            expected_letter = chr(65 + matches[0])
            assert row.get("jawaban") == expected_letter, (
                f"jawaban {sid} di bank ({row.get('jawaban')}) berbeda dari hitung ulang ({expected_letter})"
            )
        else:
            assert sid in conceptual, f"soal {sid} tidak dikenal verifier"
            assert row.get("hitungan") is False, f"{sid} harus hitungan: false"
            assert row.get("hasil") is None, f"{sid} konseptual tidak boleh punya hasil"
            expected_letter = chr(65 + conceptual[sid].index(True))
            assert row.get("jawaban") == expected_letter, (
                f"jawaban {sid} di bank ({row.get('jawaban')}) berbeda dari hitung ulang ({expected_letter})"
            )

    print(json.dumps(results, ensure_ascii=False))


if __name__ == "__main__":
    main()
