"""Verifikasi angka subbab AL 2.1 determinan: permutasi, reduksi baris,
dan eselon.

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
SUBBAB = "determinan-dan-matriks-koefisien"


def det(rows):
    return F(Matrix(rows).det())


def diagonal(rows):
    """Determinan 3x3 dengan metode diagonal (diagonal turun - diagonal naik)."""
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


def _num(text):
    """Ubah teks opsi PG menjadi Fraction (toleran terhadap minus unicode)."""
    return F(str(text).strip().replace("\u2212", "-").replace("$", "").strip())


def inversions(perm):
    """Jumlah inversi sebuah permutasi."""
    return sum(
        1
        for i in range(len(perm))
        for j in range(i + 1, len(perm))
        if perm[i] > perm[j]
    )


def main():
    # --- Contoh 1 (mudah): segitiga atas 5x5, det = hasil kali diagonal ---
    ex1 = [
        [2, 7, -3, 8, 3],
        [0, -3, 7, 5, 1],
        [0, 0, 6, 7, 6],
        [0, 0, 0, 9, 8],
        [0, 0, 0, 0, 4],
    ]
    assert all(ex1[i][j] == 0 for i in range(5) for j in range(5) if i > j)
    diag_prod = 2 * (-3) * 6 * 9 * 4
    assert diag_prod == -1296
    assert det(ex1) == F(-1296)

    # --- Contoh 2 (sedang): metode diagonal 3x3, det = -2 ---
    ex2 = [[1, 2, 3], [0, 1, 4], [1, 2, 1]]
    # Diagonal turun: 1*1*1 = 1; 2*4*1 = 8; 3*0*2 = 0; jumlah 9.
    # Diagonal naik: 3*1*1 = 3; 1*4*2 = 8; 2*0*1 = 0; jumlah 11.
    assert 1 * 1 * 1 + 2 * 4 * 1 + 3 * 0 * 2 == 9
    assert 3 * 1 * 1 + 1 * 4 * 2 + 2 * 0 * 1 == 11
    assert diagonal(ex2) == F(-2)
    assert det(ex2) == F(-2)

    # --- Contoh 3 (ujian): reduksi ke EB, det = 165 (P2&3 §2.3) ---
    ex3 = [[0, 1, 5], [3, -6, 9], [2, 6, 1]]
    # Langkah 1: tukar b1 dan b2 -> tanda berbalik.
    s1 = [[3, -6, 9], [0, 1, 5], [2, 6, 1]]
    assert det(s1) == F(-165)
    # Langkah 2: keluarkan faktor 3 dari b1.
    s2 = [[1, -2, 3], [0, 1, 5], [2, 6, 1]]
    assert det(s2) == F(-55)
    # Langkah 3: -2b1 + b3 (b3 <- b3 - 2b1).
    b3_new = [2 - 2 * 1, 6 - 2 * (-2), 1 - 2 * 3]
    assert b3_new == [0, 10, -5]
    s3 = [[1, -2, 3], [0, 1, 5], [0, 10, -5]]
    assert det(s3) == F(-55)
    # Langkah 4: -10b2 + b3 (b3 <- b3 - 10b2).
    b3_new2 = [0 - 10 * 0, 10 - 10 * 1, -5 - 10 * 5]
    assert b3_new2 == [0, 0, -55]
    s4 = [[1, -2, 3], [0, 1, 5], [0, 0, -55]]
    assert det(s4) == F(-55)
    # Langkah 5: pembukuan faktor: tukar (-1) x keluar-3 x keluar-(-55) x 1.
    assert (-1) * 3 * (-55) * 1 == 165
    assert det(ex3) == F(165)
    # Cek dengan metode diagonal: turun 108, naik -57.
    assert diagonal(ex3) == F(165)

    # --- Matriks dari papan dosen (04112026 hlm. 4 dan 6) ---
    # hlm. 4: det [[1,0,1],[1,1,0],[0,1,1]] = 2 (turun 2, naik 0).
    assert diagonal([[1, 0, 1], [1, 1, 0], [0, 1, 1]]) == F(2)
    assert det([[1, 0, 1], [1, 1, 0], [0, 1, 1]]) == F(2)
    # hlm. 6: det [[1,-2,-1],[2,1,3],[3,0,0]] = -15 (turun -18, naik -3).
    assert diagonal([[1, -2, -1], [2, 1, 3], [3, 0, 0]]) == F(-15)
    assert det([[1, -2, -1], [2, 1, 3], [3, 0, 0]]) == F(-15)

    # --- Matriks koefisien Contoh 3.1 dosen, det = 48 ---
    # MK = [[3, 0, 0, 1], [6, -1, -8, 0], [3, -1, -12, -1], [-6, 0, -4, 2]]
    # Ekspansi baris pertama: 3 * det(minor 1,1) - det(minor 1,4).
    # Minor (1,1) = [[-1, -8, 0], [-1, -12, -1], [0, -4, 2]], det = 12.
    # Minor (1,4) = [[6, -1, -8], [3, -1, -12], [-6, 0, -4]], det = -12.
    minor11 = [[-1, -8, 0], [-1, -12, -1], [0, -4, 2]]
    minor14 = [[6, -1, -8], [3, -1, -12], [-6, 0, -4]]
    assert diagonal(minor11) == F(12)
    assert det(minor11) == F(12)
    assert diagonal(minor14) == F(-12)
    assert det(minor14) == F(-12)
    mk = [[3, 0, 0, 1], [6, -1, -8, 0], [3, -1, -12, -1], [-6, 0, -4, 2]]
    assert det(mk) == 3 * F(12) - F(-12) == F(48)
    # Entri a23 (audit): baris 2 kolom 3 = -8; -12 adalah a33.
    assert mk[1][2] == -8 and mk[2][2] == -12
    # Keempat matriks pembangun Contoh 3.1 tersusun sebagai kolom MK
    # (koordinat urutan a11, a12, a21, a22).
    assert [mk[i][0] for i in range(4)] == [3, 6, 3, -6]
    assert [mk[i][1] for i in range(4)] == [0, -1, -1, 0]
    assert [mk[i][2] for i in range(4)] == [0, -8, -12, -4]
    assert [mk[i][3] for i in range(4)] == [1, 0, -1, 2]

    # --- Determinan nol: baris bergantung / sebanding (P2&3 §2.3-2.4) ---
    # A 4x4: -2b1 + b2 menghasilkan baris nol -> det = 0 (Teorema 1).
    zero4 = [[1, 3, -2, 4], [2, 6, -4, 8], [3, 9, 1, 5], [2, 1, 4, 8]]
    assert [2 * zero4[0][j] for j in range(4)] == zero4[1]
    assert det(zero4) == F(0)
    # B: baris sebanding -> det = 0.
    assert det([[-1, 4], [-2, 8]]) == F(0)
    # E: kolom sebanding (kolom 2 = -2 x kolom 1) -> det = 0.
    assert det([[1, -2, 7], [-4, 8, 5], [2, -4, 3]]) == F(0)
    # Penutup: baris 3 = baris 1 + baris 2 -> det = 0.
    dep = [[1, 2, 3], [-2, 1, 0], [-1, 3, 3]]
    assert [dep[0][j] + dep[1][j] for j in range(3)] == dep[2]
    assert det(dep) == F(0)
    # Solusi tak trivial untuk matriks bergantung itu: (3, 6, -5).
    assert Matrix(dep) * Matrix([3, 6, -5]) == Matrix.zeros(3, 1)

    # --- Soal hitungan subbab ini ---
    # al-02-01-001: det [[4, 1], [3, 2]] = 8 - 3 = 5.
    # al-02-01-002: det [[1, 2], [3, 4]] = 4 - 6 = -2.
    # al-02-01-003: det [[2, 3, 1], [0, 1, 4], [1, 0, 2]] = 15 (diagonal).
    # al-02-01-004: det [[2, 0, 1], [0, 3, 0], [1, 0, 2]] = 9.
    # al-02-01-006: det matriks koefisien Contoh 3.1 = 48.
    # al-02-01-007: det [[1, 2, 1], [2, 1, 0], [0, 1, 2]] = -4 (diagonal).
    # al-02-01-008: inversi permutasi (6,1,3,4,5,2) = 8 (genap).
    assert det([[4, 1], [3, 2]]) == F(5)
    assert det([[1, 2], [3, 4]]) == F(-2)
    assert diagonal([[2, 3, 1], [0, 1, 4], [1, 0, 2]]) == F(15)
    assert det([[2, 3, 1], [0, 1, 4], [1, 0, 2]]) == F(15)
    assert det([[2, 0, 1], [0, 3, 0], [1, 0, 2]]) == F(9)
    assert diagonal([[1, 2, 1], [2, 1, 0], [0, 1, 2]]) == F(-4)
    assert det([[1, 2, 1], [2, 1, 0], [0, 1, 2]]) == F(-4)
    assert inversions((6, 1, 3, 4, 5, 2)) == 8
    assert inversions((1, 2, 3, 4)) == 0
    assert inversions((1, 3, 2)) == 1

    # --- Kebenaran pernyataan soal konseptual al-02-01-005 ---
    # A (salah): det = 0 -> SPL homogen hanya punya solusi trivial.
    #    Penyangkal: matriks bergantung di atas punya solusi tak trivial.
    assert det(dep) == F(0)
    assert Matrix(dep) * Matrix([3, 6, -5]) == Matrix.zeros(3, 1)
    # B (benar): det != 0 -> SPL homogen hanya punya solusi trivial.
    assert det([[4, 1], [3, 2]]) != 0
    assert Matrix([[4, 1], [3, 2]]).nullspace() == []
    # C (salah): det = 0 -> SPL tak homogen pasti tidak punya solusi.
    #    Penyangkal: Ax = 0 selalu punya solusi x = 0.
    assert Matrix(dep) * Matrix.zeros(3, 1) == Matrix.zeros(3, 1)
    # D (salah): det != 0 -> SPL tak homogen punya tak hingga banyak solusi.
    #    Penyangkal: det != 0 berarti tepat satu solusi (matriks punya invers).
    assert Matrix([[4, 1], [3, 2]]).inv() is not None

    # --- Cek bank soal bila sudah ada ---
    expected = {
        "al-02-01-001": "C",
        "al-02-01-002": "B",
        "al-02-01-003": "C",
        "al-02-01-004": "B",
        "al-02-01-005": "B",
        "al-02-01-006": "C",
        "al-02-01-007": "B",
        "al-02-01-008": "C",
    }
    numeric = {
        "al-02-01-001": "5",
        "al-02-01-002": "-2",
        "al-02-01-003": "15",
        "al-02-01-004": "9",
        "al-02-01-006": "48",
        "al-02-01-007": "-4",
        "al-02-01-008": "8",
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
        "ex-al-02-01-001": "-1296",
        "ex-al-02-01-002": "-2",
        "ex-al-02-01-003": "165",
        "al-02-01-001": "5",
        "al-02-01-002": "-2",
        "al-02-01-003": "15",
        "al-02-01-004": "9",
        "al-02-01-005": "B",
        "al-02-01-006": "48",
        "al-02-01-007": "-4",
        "al-02-01-008": "8",
    }))


if __name__ == "__main__":
    main()
