"""Verifikasi angka subbab AL 3.1 persamaan linear, SPL, eselon, dan OBE.

Semua hitungan memakai Fraction (eksak) dan sympy untuk RREF.
Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
from fractions import Fraction

from sympy import Matrix

F = Fraction


def rref(rows):
    """Kembalikan RREF eksak sebagai daftar baris Fraction."""
    reduced, _pivots = Matrix(rows).rref()
    return [[F(entry) for entry in row] for row in reduced.tolist()]


def solve_unique(rows):
    """Selesaikan SPL dengan solusi tunggal; kembalikan tuple solusinya."""
    reduced = rref(rows)
    n = len(rows[0]) - 1
    assert all(reduced[i][i] == 1 for i in range(n))
    assert all(reduced[i][j] == 0 for i in range(n) for j in range(n) if j != i)
    sol = tuple(reduced[i][n] for i in range(n))
    # Solusi yang dibaca dari RREF harus memenuhi sistem asal (substitusi
    # balik) — assert tautologis sebelumnya (x == x) tidak memeriksa apa pun.
    assert all(
        sum(rows[i][j] * sol[j] for j in range(n)) == rows[i][n]
        for i in range(len(rows))
    )
    return sol


def fmt(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def main():
    # --- Contoh 1 (mudah): x + y = 3, 2x - y = 3 ---
    ex1 = [[1, 1, 3], [2, -1, 3]]
    # R2 <- R2 - 2R1 memberi [0, -3, -3]; R2 <- (-1/3)R2 memberi [0, 1, 1];
    # R1 <- R1 - R2 memberi [1, 0, 2].
    assert rref(ex1) == [[F(1), F(0), F(2)], [F(0), F(1), F(1)]]
    sol1 = solve_unique(ex1)
    assert sol1 == (F(2), F(1))

    # --- Contoh 2 (sedang): 3x3 dengan solusi (1, 2, 3) ---
    # x + y + z = 6; 2x + y - z = 1; x - y + 2z = 5.
    ex2 = [[1, 1, 1, 6], [2, 1, -1, 1], [1, -1, 2, 5]]
    assert rref(ex2) == [
        [F(1), F(0), F(0), F(1)],
        [F(0), F(1), F(0), F(2)],
        [F(0), F(0), F(1), F(3)],
    ]
    sol2 = solve_unique(ex2)
    assert sol2 == (F(1), F(2), F(3))
    # Langkah tengah yang ditulis di materi:
    # R2 <- R2 - 2R1 = [0, -1, -3, -11]; R3 <- R3 - R1 = [0, -2, 1, -1];
    # R2 <- -R2 = [0, 1, 3, 11]; R3 <- R3 + 2R2 = [0, 0, 7, 21].
    assert [a - 2 * b for a, b in zip(ex2[1], ex2[0])] == [0, -1, -3, -11]
    assert [a - b for a, b in zip(ex2[2], ex2[0])] == [0, -2, 1, -1]

    # --- Contoh 3 (ujian): tak hingga banyak solusi ---
    # x + y + z = 4; 2x + y - z = 3; 3x + 2y = 7 (baris ketiga = jumlah
    # dua baris pertama, jadi bergantung).
    ex3 = [[1, 1, 1, 4], [2, 1, -1, 3], [3, 2, 0, 7]]
    assert rref(ex3) == [
        [F(1), F(0), F(-2), F(-1)],
        [F(0), F(1), F(3), F(5)],
        [F(0), F(0), F(0), F(0)],
    ]
    # RREF dibaca x - 2z = -1 dan y + 3z = 5; dengan z = t:
    # x = 2t - 1, y = 5 - 3t. Periksa satu anggota keluarga, t = 1:
    # (x, y, z) = (1, 2, 1) memenuhi ketiga persamaan.
    for row in ex3:
        assert row[0] * 1 + row[1] * 2 + row[2] * 1 == row[3]

    # --- Soal hitungan subbab ini ---
    # al-03-01-002: nilai x dari Contoh 1.
    # al-03-01-004: entri (2,2) setelah R2 <- R2 - 2R1 pada
    #   [[1, 2, 3], [2, 5, 7]]: 5 - 2*2 = 1.
    # al-03-01-005: nilai z dari Contoh 2.
    # al-03-01-007: banyak peubah bebas pada Contoh 3 (3 peubah - 2 pivot).
    assert 5 - 2 * 2 == 1
    assert len(ex3[0]) - 1 - 2 == 1

    print(json.dumps({
        "ex-al-03-01-001": ",".join(fmt(v) for v in sol1),
        "ex-al-03-01-002": ",".join(fmt(v) for v in sol2),
        "ex-al-03-01-003": "2t-1,5-3t,t",
        "al-03-01-002": fmt(sol1[0]),
        "al-03-01-004": "1",
        "al-03-01-005": fmt(sol2[2]),
        "al-03-01-007": "1",
    }))


if __name__ == "__main__":
    main()
