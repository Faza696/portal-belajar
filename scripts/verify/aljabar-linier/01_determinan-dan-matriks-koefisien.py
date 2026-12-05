"""Verifikasi angka subbab AL 1.2 determinan dan matriks koefisien.

Semua hitungan memakai Fraction (eksak) dan sympy untuk determinan.
Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
from fractions import Fraction

from sympy import Matrix

F = Fraction


def det(rows):
    return F(Matrix(rows).det())


def sarrus(rows):
    """Determinan 3x3 dengan aturan Sarrus (diagonal turun - diagonal naik)."""
    assert len(rows) == 3 and all(len(row) == 3 for row in rows)
    a = rows
    down = (
        a[0][0] * a[1][1] * a[2][2]
        + a[0][1] * a[1][2] * a[2][0]
        + a[0][2] * a[1][0] * a[2][1]
    )
    up = (
        a[0][2] * a[1][1] * a[2][0]
        + a[0][0] * a[1][2] * a[2][1]
        + a[0][1] * a[1][0] * a[2][2]
    )
    return down - up


def fmt(value):
    value = F(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def main():
    # --- Contoh 1 (mudah): det [[3, 1], [1, 1]] = 3*1 - 1*1 = 2 ---
    ex1 = [[3, 1], [1, 1]]
    assert det(ex1) == F(2)

    # --- Contoh 2 (sedang): Sarrus 3x3, det = 1 ---
    ex2 = [[2, 1, 0], [1, 3, 2], [0, 1, 1]]
    # Diagonal turun: 2*3*1 = 6; 1*2*0 = 0; 0*1*1 = 0; jumlah 6.
    # Diagonal naik: 0*3*0 = 0; 1*2*2 = 4; 1*1*1 = 1; jumlah 5.
    assert sarrus(ex2) == F(1)
    assert det(ex2) == F(1)

    # --- Contoh 3 (ujian): matriks koefisien Contoh 3.1 dosen, det = 48 ---
    # MK = [[3, 0, 0, 1], [6, -1, -8, 0], [3, -1, -12, -1], [-6, 0, -4, 2]]
    # Ekspansi baris pertama: 3 * det(minor 1,1) - det(minor 1,4).
    # Minor (1,1) = [[-1, -8, 0], [-1, -12, -1], [0, -4, 2]], det = 12.
    # Minor (1,4) = [[6, -1, -8], [3, -1, -12], [-6, 0, -4]], det = -12.
    minor11 = [[-1, -8, 0], [-1, -12, -1], [0, -4, 2]]
    minor14 = [[6, -1, -8], [3, -1, -12], [-6, 0, -4]]
    assert sarrus(minor11) == F(12)
    assert det(minor11) == F(12)
    assert sarrus(minor14) == F(-12)
    assert det(minor14) == F(-12)
    ex3 = [[3, 0, 0, 1], [6, -1, -8, 0], [3, -1, -12, -1], [-6, 0, -4, 2]]
    assert det(ex3) == 3 * F(12) - F(-12) == F(48)

    # --- Soal hitungan subbab ini ---
    # al-01-02-001: det [[4, 1], [3, 2]] = 8 - 3 = 5.
    # al-01-02-002: det [[1, 2], [3, 4]] = 4 - 6 = -2.
    # al-01-02-003: det [[2, 3, 1], [0, 1, 4], [1, 0, 2]] = 15 (Sarrus).
    # al-01-02-004: det [[2, 0, 1], [0, 3, 0], [1, 0, 2]] = 9.
    # al-01-02-006: det matriks koefisien Contoh 3.1 = 48.
    # al-01-02-007: det [[1, 2, 1], [2, 1, 0], [0, 1, 2]] = -4 (Sarrus).
    assert det([[4, 1], [3, 2]]) == F(5)
    assert det([[1, 2], [3, 4]]) == F(-2)
    assert sarrus([[2, 3, 1], [0, 1, 4], [1, 0, 2]]) == F(15)
    assert det([[2, 3, 1], [0, 1, 4], [1, 0, 2]]) == F(15)
    assert det([[2, 0, 1], [0, 3, 0], [1, 0, 2]]) == F(9)
    assert sarrus([[1, 2, 1], [2, 1, 0], [0, 1, 2]]) == F(-4)
    assert det([[1, 2, 1], [2, 1, 0], [0, 1, 2]]) == F(-4)

    print(json.dumps({
        "ex-al-01-02-001": fmt(det(ex1)),
        "ex-al-01-02-002": fmt(det(ex2)),
        "ex-al-01-02-003": fmt(det(ex3)),
        "al-01-02-001": "5",
        "al-01-02-002": "-2",
        "al-01-02-003": "15",
        "al-01-02-004": "9",
        "al-01-02-006": "48",
        "al-01-02-007": "-4",
    }))


if __name__ == "__main__":
    main()
