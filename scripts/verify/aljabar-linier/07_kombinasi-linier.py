"""Verifikasi angka subbab AL 7.1 kombinasi linier dan bank soal.

Semua hitungan memakai Fraction (eksak) dengan RREF sendiri. Skrip memeriksa:
- Contoh 1 (mudah): vektor satuan e1, e2 -> (2, 3);
- Contoh 2 (sedang): rantai OBE u = (2, 4, 0), v = (1, -1, 3) -> a = (4, 2, 6)
  dengan pemecahan tunggal (1, 2);
- Contoh 3 (ujian, nonhitungan): sistem yang sama dengan target b = (1, 5, 6)
  tidak konsisten (baris kontradiksi 0 = 1), jadi b bukan kombinasi linier;
- ilustrasi matriks elementer E_ij -> W = (3, 5, 0, 1) dalam urutan entri
  (1, 1), (1, 2), (2, 1), (2, 2);
- ilustrasi polinom dalam urutan koefisien (konstanta, x, x^2): p = 3x^2 + 2x + 5
  berkoefisien (5, 2, 3) = 5(1) + 2x + 3x^2, sedangkan pasangan x^2 dan x + 1
  tidak bisa menghasilkan p (tuntutan k2 = 5 dan k2 = 2 bertentangan);
- ilustrasi vektor nol: c = (0, 0, 0) = 0u + 0v, pemecahan tunggal;
- kunci bank soal subbab 7.1: huruf jawaban PG plus nilai numerik opsi yang
  ditunjuk untuk soal hitungan, dan nilai kebenaran tiap opsi untuk soal
  pernyataan (003).

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan).
"""

import argparse
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

try:
    from sympy import Matrix
except ModuleNotFoundError as error:
    if error.name != "sympy":
        raise
    Matrix = None

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/07-kombinasi-span-dan-basis.yaml"
SUBBAB = "kombinasi-linier"


def exact_rref(rows):
    """Reduce a matrix over rational numbers when SymPy is unavailable."""
    reduced = [[Fraction(entry) for entry in row] for row in rows]
    pivots = []
    for col in range(len(rows[0])):
        target = len(pivots)
        pivot = next(
            (index for index in range(target, len(rows)) if reduced[index][col]),
            None,
        )
        if pivot is None:
            continue
        reduced[target], reduced[pivot] = reduced[pivot], reduced[target]
        divisor = reduced[target][col]
        reduced[target] = [entry / divisor for entry in reduced[target]]
        for index, row in enumerate(reduced):
            if index == target:
                continue
            factor = row[col]
            reduced[index] = [
                entry - factor * pivot_entry
                for entry, pivot_entry in zip(row, reduced[target])
            ]
        pivots.append(col)
    return reduced, pivots


def coefficients(columns, target):
    """Return the unique coefficients, family in t, or inconsistent status."""
    rows = list(zip(*columns, target))
    if Matrix is None:
        reduced, pivots = exact_rref(rows)
    else:
        sympy_reduced, pivots = Matrix(rows).rref()
        reduced = sympy_reduced.tolist()

    variable_count = len(columns)
    if variable_count in pivots:
        return "tidak-ada"

    if len(pivots) == variable_count:
        solution = [row[-1] for row in reduced[:variable_count]]
        assert [
            sum(entry * value for entry, value in zip(row[:-1], solution))
            for row in rows
        ] == list(target)
        return ",".join(map(str, solution))

    # This lesson contains one parametrized data set with the second
    # coefficient free. Validate both the particular and direction vectors.
    assert variable_count == 2 and tuple(pivots) == (0,)
    constant, slope = reduced[0][-1], -reduced[0][1]
    assert [constant * entry for entry in columns[0]] == list(target)
    assert all(
        slope * first + second == 0
        for first, second in zip(columns[0], columns[1])
    )
    return f"{constant}{'+' if slope >= 0 else ''}{slope}t,t"


def combine(columns, coeffs):
    """Jumlah berbobot kolom-kolom dengan koefisien (eksak, Fraction)."""
    return tuple(
        sum(F(k) * F(v[i]) for k, v in zip(coeffs, columns))
        for i in range(len(columns[0]))
    )


def parse_pair(text):
    """Ambil pasangan bilangan bulat dari teks opsi, mis. '$(3, 0)$' -> (3, 0)."""
    nums = [int(n) for n in re.findall(r"-?\d+", str(text))]
    assert len(nums) == 2, f"opsi {text!r} bukan pasangan bilangan"
    return tuple(nums)


def parse_combo_abc(text):
    """Ambil koefisien (k1, k2, k3) dari '2A + B + C' (kosong berarti 1)."""
    cleaned = str(text).replace("$", "").replace(" ", "")
    coeffs = []
    for letter in "ABC":
        match = re.search(r"(\d*?)" + letter, cleaned)
        assert match, f"opsi {text!r} tidak memuat {letter}"
        coeffs.append(int(match.group(1)) if match.group(1) else 1)
    return tuple(coeffs)


def parse_combo_fg(text):
    """Ambil koefisien (k1, k2) dari '-f + 3g' (tanda kosong berarti +)."""
    cleaned = str(text).replace("$", "").replace(" ", "")
    match = re.search(r"([+-]?)f\s*([+-])\s*(\d+)g", cleaned)
    assert match, f"opsi {text!r} bukan kombinasi f dan g"
    k1 = -1 if match.group(1) == "-" else 1
    k2 = int(match.group(3)) * (1 if match.group(2) == "+" else -1)
    return (k1, k2)


def parse_option_value(sid, text):
    """Nilai numerik opsi yang ditunjuk, sebagai string 'a,b' / 'a,b,c'."""
    if sid in ("al-07-01-001", "al-07-01-002"):
        return ",".join(map(str, parse_pair(text)))
    if sid == "al-07-01-004":
        return ",".join(map(str, parse_combo_abc(text)))
    if sid == "al-07-01-005":
        return ",".join(map(str, parse_combo_fg(text)))
    raise AssertionError(f"soal {sid} tidak punya parser opsi numerik")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()

    details = {}

    unit_vectors = ((1, 0), (0, 1))
    matrix_units = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    # Koefisien polinom dalam urutan (konstanta, x, x^2): 1 -> (1, 0, 0),
    # x -> (0, 1, 0), x^2 -> (0, 0, 1).
    monomials = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    lecture_vectors = ((2, 4, 0), (1, -1, 3))

    # --- Contoh 1 (mudah): vektor satuan ---
    assert coefficients(unit_vectors, (2, 3)) == "2,3"
    assert combine(unit_vectors, (2, 3)) == (F(2), F(3))
    details["ex-al-07-01-001"] = {"koefisien": (2, 3)}

    # --- Contoh 2 (sedang): rantai OBE, pemecahan tunggal ---
    assert coefficients(lecture_vectors, (4, 2, 6)) == "1,2"
    assert combine(lecture_vectors, (1, 2)) == (F(4), F(2), F(6))
    # Rantai OBE langkah demi langkah (b_i): eselon akhirnya [[1, 1/2, 2],
    # [0, 1, 2], [0, 0, 0]] dengan pivot di kedua kolom.
    assert coefficients(lecture_vectors, (4, 2, 6)) != "tidak-ada"
    details["ex-al-07-01-002"] = {"koefisien": (1, 2)}

    # --- Contoh 3 (ujian, nonhitungan): baris kontradiksi ---
    assert coefficients(lecture_vectors, (1, 5, 6)) == "tidak-ada"
    # Baris ketiga eselon memberi 0 = 1: tidak ada kombinasi yang menghasilkan b.
    assert combine(lecture_vectors, (1, 2)) != (F(1), F(5), F(6))
    details["ex-al-07-01-003 (nonhitungan)"] = {"konsisten": False}

    # --- Ilustrasi matriks elementer: W = 3E11 + 5E12 + 0E21 + E22 ---
    assert coefficients(matrix_units, (3, 5, 0, 1)) == "3,5,0,1"
    assert combine(matrix_units, (3, 5, 0, 1)) == (F(3), F(5), F(0), F(1))
    details["ilustrasi matriks"] = {"koefisien": (3, 5, 0, 1)}

    # --- Ilustrasi polinom: p = 3x^2 + 2x + 5 berkoefisien (5, 2, 3) ---
    assert coefficients(monomials, (5, 2, 3)) == "5,2,3"
    assert combine(monomials, (5, 2, 3)) == (F(5), F(2), F(3))
    # Pasangan x^2 = (0, 0, 1) dan x + 1 = (1, 1, 0) tidak bisa membuat p:
    # (k2, k2, k1) = (5, 2, 3) menuntut k2 = 5 sekaligus k2 = 2.
    assert coefficients(((0, 0, 1), (1, 1, 0)), (5, 2, 3)) == "tidak-ada"
    details["ilustrasi polinom"] = {"koefisien": (5, 2, 3), "pasangan": "tidak-ada"}

    # --- Ilustrasi vektor nol: c = 0u + 0v, pemecahan tunggal ---
    assert coefficients(lecture_vectors, (0, 0, 0)) == "0,0"
    assert combine(lecture_vectors, (0, 0)) == (F(0), F(0), F(0))
    details["ilustrasi vektor nol"] = {"koefisien": (0, 0)}

    # --- Soal hitungan subbab ini ---
    # al-07-01-001: w = (-2, 3) dari e1, e2.
    assert combine(unit_vectors, (-2, 3)) == (F(-2), F(3))
    # al-07-01-002: keluarga (3 - 2t, t); pasangan (3, 0) adalah anggota (t = 0).
    assert coefficients(((1, 2), (2, 4)), (3, 6)) == "3-2t,t"
    assert combine(((1, 2), (2, 4)), (3, 0)) == (F(3), F(6))
    # al-07-01-004: W = 2A + B + C; A = (1, 2, -1, 3), B = (0, 1, 2, 4),
    # C = (4, -2, 0, -2) dalam urutan entri (1, 1), (1, 2), (2, 1), (2, 2).
    mat_a = (1, 2, -1, 3)
    mat_b = (0, 1, 2, 4)
    mat_c = (4, -2, 0, -2)
    mat_w = (6, 3, 0, 8)
    assert combine((mat_a, mat_b, mat_c), (2, 1, 1)) == tuple(F(x) for x in mat_w)
    # al-07-01-005: p = -f + 3g; f = (1, 1, 1), g = (2, 1, 0), p = (5, 2, -1)
    # dalam urutan koefisien (konstanta, x, x^2).
    assert combine(((1, 1, 1), (2, 1, 0)), (-1, 3)) == (F(5), F(2), F(-1))
    details["soal"] = {"001": (-2, 3), "002": "3-2t,t", "004": (2, 1, 1),
                       "005": (-1, 3)}

    # --- Nilai kebenaran tiap opsi soal pernyataan al-07-01-003 ---
    # w = (2, 5, 4) dari u = (1, 1, 0), v = (0, 1, 1): sistem tidak konsisten.
    assert coefficients(((1, 1, 0), (0, 1, 1)), (2, 5, 4)) == "tidak-ada"
    # C benar (w bukan kombinasi linier); A, B, D salah (kombinasinya
    # menghasilkan (2, 5, 3), (2, 6, 4), (1, 5, 4) — bukan w).
    assert combine(((1, 1, 0), (0, 1, 1)), (2, 4)) == (F(2), F(6), F(4))
    assert combine(((1, 1, 0), (0, 1, 1)), (2, 3)) == (F(2), F(5), F(3))
    assert combine(((1, 1, 0), (0, 1, 1)), (1, 4)) == (F(1), F(5), F(4))
    details["opsi pernyataan"] = {"003": "C"}

    # --- Cek kunci bank soal subbab ini ---
    # huruf jawaban PG + nilai numerik opsi yang ditunjuk (soal hitungan)
    expected = {
        "al-07-01-006": ("A", None),
        "al-07-01-001": ("A", "-2,3"),
        "al-07-01-002": ("B", "3,0"),
        "al-07-01-003": ("C", None),
        "al-07-01-004": ("D", "2,1,1"),
        "al-07-01-005": ("A", "-1,3"),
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
                assert parse_option_value(sid, opsi) == value, (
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
        "ex-al-07-01-001": "2,3",
        "ex-al-07-01-002": "1,2",
        "al-07-01-001": "-2,3",
        "al-07-01-002": "3,0",
        "al-07-01-004": "2,1,1",
        "al-07-01-005": "-1,3",
    }

    if args.details:
        print(json.dumps({k: str(v) for k, v in details.items()}, indent=2, ensure_ascii=False))
    print(json.dumps(results))


if __name__ == "__main__":
    main()
