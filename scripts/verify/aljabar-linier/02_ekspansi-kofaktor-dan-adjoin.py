"""Verifikasi angka subbab AL 2.2 ekspansi kofaktor dan adjoin.

Semua hitungan memakai Fraction (eksak) dan sympy untuk determinan.
Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/02-determinan.yaml"
SUBBAB = "ekspansi-kofaktor-dan-adjoin"


def det(rows):
    return F(Matrix(rows).det())


def minor_of(rows, i, j):
    """Determinan submatriks setelah baris i dan kolom j dicoret (0-based)."""
    sub = [
        [rows[r][c] for c in range(len(rows[0])) if c != j]
        for r in range(len(rows))
        if r != i
    ]
    return det(sub)


def cofactor_of(rows, i, j):
    """Kofaktor C_ij = (-1)^(i+j) * M_ij (indeks 0-based -> i+j genap = +)."""
    sign = 1 if (i + j) % 2 == 0 else -1
    return sign * minor_of(rows, i, j)


def cofactor_matrix(rows):
    n = len(rows)
    return [[cofactor_of(rows, i, j) for j in range(n)] for i in range(n)]


def adjugate(rows):
    cof = cofactor_matrix(rows)
    n = len(rows)
    return [[cof[j][i] for j in range(n)] for i in range(n)]


def fmt(value):
    value = F(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def _num(text):
    """Ubah teks opsi PG menjadi Fraction (toleran terhadap minus unicode)."""
    return F(str(text).strip().replace("\u2212", "-").replace("$", "").strip())


def main():
    # --- Contoh 1 (mudah): minor/kofaktor A P2&3 §2.5 Contoh 1 ---
    A1 = [[3, 1, -4], [2, 5, 6], [1, 4, 8]]
    assert minor_of(A1, 0, 0) == F(16)  # M11 = det[[5,6],[4,8]] = 40-24
    assert cofactor_of(A1, 0, 0) == F(16)  # C11 = (+1)*16
    assert minor_of(A1, 0, 1) == F(10)  # M12 = det[[2,6],[1,8]] = 16-6
    assert cofactor_of(A1, 0, 1) == F(-10)  # C12 = (-1)*10

    # --- Contoh 2 (sedang): det via ekspansi kolom pertama, P2&3 §2.5 ---
    A2 = [[3, 1, 0], [-2, -4, 3], [5, 4, -2]]
    # C11 = det[[-4,3],[4,-2]] = -4 -> 3*(-4) = -12.
    assert minor_of(A2, 0, 0) == F(-4) and cofactor_of(A2, 0, 0) == F(-4)
    # C21 = -det[[1,0],[4,-2]] = 2 -> (-2)*2 = -4.
    assert minor_of(A2, 1, 0) == F(-2) and cofactor_of(A2, 1, 0) == F(2)
    # C31 = det[[1,0],[-4,3]] = 3 -> 5*3 = 15.
    assert minor_of(A2, 2, 0) == F(3) and cofactor_of(A2, 2, 0) == F(3)
    assert 3 * F(-4) + (-2) * F(2) + 5 * F(3) == F(-1)
    assert det(A2) == F(-1)

    # --- Contoh 3 (ujian): matriks kofaktor + adjoin, P2&3 §2.6 ---
    A3 = [[3, 2, -1], [1, 6, 3], [2, -4, 0]]
    cof3 = cofactor_matrix(A3)
    assert cof3 == [
        [F(12), F(6), F(-16)],
        [F(4), F(2), F(16)],
        [F(12), F(-10), F(16)],
    ]
    adj3 = adjugate(A3)
    assert adj3 == [
        [F(12), F(4), F(12)],
        [F(6), F(2), F(-10)],
        [F(-16), F(16), F(16)],
    ]
    assert det(A3) == F(64)
    # Cek: A * adj(A) = 64I, entri per entri.
    prod = Matrix(A3) * Matrix(adj3)
    assert prod == 64 * Matrix.eye(3)
    assert prod[0, 0] == 64 and prod[0, 1] == 0 and prod[0, 2] == 0
    assert prod[1, 0] == 0 and prod[1, 1] == 64 and prod[1, 2] == 0
    assert prod[2, 0] == 0 and prod[2, 1] == 0 and prod[2, 2] == 64
    # det via ekspansi baris pertama sebagai silang: 3*12 + 2*6 + (-1)*(-16).
    assert 3 * F(12) + 2 * F(6) + (-1) * F(-16) == F(64)

    # --- Aktivitas 3 (P2&3): matriks kofaktor + adjoin F ---
    Fm = [[1, 6, -3], [-2, 7, 1], [3, -1, 4]]
    cofF = cofactor_matrix(Fm)
    assert cofF == [
        [F(29), F(11), F(-19)],
        [F(-21), F(13), F(19)],
        [F(27), F(5), F(19)],
    ]
    adjF = adjugate(Fm)
    assert adjF == [
        [F(29), F(-21), F(27)],
        [F(11), F(13), F(5)],
        [F(-19), F(19), F(19)],
    ]
    assert det(Fm) == F(152)
    assert Matrix(Fm) * Matrix(adjF) == 152 * Matrix.eye(3)

    # --- Aktivitas 2 (P2&3): det(B) = det(B^t) ---
    Bm = [[1, -3], [2, 5]]
    assert det(Bm) == F(11)
    assert det([[1, 2], [-3, 5]]) == F(11)  # det(B^t)

    # --- Soal hitungan subbab ini ---
    # al-02-02-001: M11 dari A §2.5 = 16.
    # al-02-02-002: C12 dari A §2.5 = -10.
    # al-02-02-003: det via ekspansi kolom pertama = -1.
    # al-02-02-004: C23 dari matriks adjoin = 16 (M23 = -16, tanda -).
    assert cofactor_of(A3, 1, 2) == F(16)
    assert minor_of(A3, 1, 2) == F(-16)
    # al-02-02-005: entri (1,2) adj(A) = C21 = 4.
    assert adj3[0][1] == F(4)
    # al-02-02-006: det(F) Aktivitas 3 = 152.
    # al-02-02-007: A*adj(A) = 64I (konseptual, huruf saja).
    assert det(A3) == F(64)

    # --- Cek bank soal bila sudah ada ---
    expected = {
        "al-02-02-001": "D",
        "al-02-02-002": "A",
        "al-02-02-003": "B",
        "al-02-02-004": "C",
        "al-02-02-005": "B",
        "al-02-02-006": "C",
        "al-02-02-007": "A",
    }
    numeric = {
        "al-02-02-001": "16",
        "al-02-02-002": "-10",
        "al-02-02-003": "-1",
        "al-02-02-004": "16",
        "al-02-02-005": "4",
        "al-02-02-006": "152",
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
            assert str(soal["jawaban"]) == expected[sid], (
                f"jawaban {sid} di bank ({soal['jawaban']}) "
                f"berbeda dari hitung ulang ({expected[sid]})"
            )
            if sid in numeric:
                assert str(soal.get("hasil")) == numeric[sid], (
                    f"hasil {sid} di bank ({soal.get('hasil')}) "
                    f"berbeda dari hitung ulang ({numeric[sid]})"
                )
                pilihan = soal.get("pilihan") or []
                idx = ord(str(soal["jawaban"])) - 65
                assert 0 <= idx < len(pilihan), f"jawaban {sid} di luar pilihan"
                assert _num(pilihan[idx]) == F(numeric[sid]), (
                    f"opsi jawaban {sid} ({pilihan[idx]}) "
                    f"bukan nilai hitung ulang ({numeric[sid]})"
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

    print(json.dumps({
        "ex-al-02-02-001": "16,16,10,-10",
        "ex-al-02-02-002": "-1",
        "ex-al-02-02-003": "12,4,12;6,2,-10;-16,16,16",
        "al-02-02-001": "16",
        "al-02-02-002": "-10",
        "al-02-02-003": "-1",
        "al-02-02-004": "16",
        "al-02-02-005": "4",
        "al-02-02-006": "152",
        "al-02-02-007": "A",
    }))


if __name__ == "__main__":
    main()
